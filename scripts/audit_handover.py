"""Read-only offline delivery audit. Never contacts a model or prints secret values."""
import argparse
import hashlib
import io
import json
import math
import re
import subprocess
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = ['gpt-5.6-luna', 'claude-sonnet-5.5', 'gemini-4-carbon', 'grok-4.7']


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def records(path):
    return [json.loads(s) for s in path.read_text(encoding='utf-8-sig').splitlines() if s.strip()]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit_results():
    benchmark = records(ROOT / 'data/benchmarks/core_756/questions_and_references.jsonl')
    assert len(benchmark) == len({r['question_id'] for r in benchmark}) == 756
    languages = Counter(r['language'] for r in benchmark)
    primary = Counter(r['primary_metric'] for r in benchmark)
    applicable = Counter(m.strip() for r in benchmark for m in r['applicable_metrics'].split(','))
    assert languages == {'en': 404, 'fr': 352}
    assert sum(applicable.values()) == 1814
    source = records(ROOT / 'canadianness_756_four_models_judge_ready.jsonl')
    answers = {(r['model_id'], r['question_id']): r['model_response'] for r in source}
    assert len(answers) == len(source) == 3024
    output, means = [], {}
    for model in MODELS:
        for phase, expected in [('core', 1814), ('quality', 1512)]:
            folder = ROOT / 'outputs/evaluations' / f'{model}_{phase}_20261113_v2'
            rows = records(folder / 'all_results.jsonl')
            assert len(rows) == expected
            assert len({(r['question_id'], r['evaluation_metric']) for r in rows}) == expected
            assert all(r['status'] == 'SUCCESS' and r['judge_reason'].strip() for r in rows)
            assert all(math.isfinite(r['score']) and 0 <= r['score'] <= 1 for r in rows)
            assert all(r['model_answer'] == answers[model, r['question_id']] for r in rows)
            assert all(r['judge_configuration']['concurrency'] == 4 for r in rows)
            assert all(r['judge_configuration']['evaluator_template_sha256'] ==
                       'ecb714aa746f7bdce82d86fd9bcc288d4e26ffd15cfa210bbd19a356e095793f' for r in rows)
            counts = Counter(r['evaluation_metric'] for r in rows)
            assert counts == (applicable if phase == 'core' else {'correctness': 756, 'completeness': 756})
            grouped = defaultdict(list)
            for row in rows:
                grouped[row['evaluation_metric']].append(row['score'])
            means[model, phase] = {m: sum(v)/len(v) for m, v in grouped.items()}
            output.append(dict(model=model, phase=phase, judgments=len(rows), failed=0,
                               source_sha256=sha(folder / 'all_results.jsonl')))
    report_checks = []
    for name in ['three_models_nine_metrics_20261116', 'grok_nine_metrics_20261116']:
        folder = ROOT / 'outputs/reports' / name
        manifest = json.loads((folder / 'report_manifest.json').read_text(encoding='utf8'))
        hashes = manifest.get('output_sha256', manifest.get('outputs'))
        for path, digest in hashes.items():
            assert sha(folder / path) == digest, path
        for row in manifest['source_artifacts']:
            assert sha(ROOT / row['path']) == row['sha256'], row['path']
        report_checks.append(dict(report=name, output_hashes=len(hashes),
                                  source_hashes=len(manifest['source_artifacts'])))
    return dict(questions=len(benchmark), languages=dict(languages), primary=dict(primary),
                applicable=dict(applicable), runs=output, total_judgments=sum(r['judgments'] for r in output),
                reports=report_checks)


def audit_history():
    from dotenv import dotenv_values
    patterns = [re.compile(p) for p in [
        rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
        rb'\bsk-[A-Za-z0-9_-]{24,}\b', rb'\bhf_[A-Za-z0-9]{24,}\b',
        rb'\bgh[pousr]_[A-Za-z0-9]{30,}\b', rb'\bgithub_pat_[A-Za-z0-9_]{30,}\b',
        rb'\bAKIA[A-Z0-9]{16}\b']]
    secrets = [v.encode() for k,v in dotenv_values(ROOT / '.env').items()
               if v and len(v) >= 12 and any(x in k.upper() for x in ['KEY','TOKEN','PASSWORD','SECRET'])]
    objects = git('rev-list', '--objects', 'HEAD').splitlines()
    # Batch access avoids one Git subprocess per historical blob.
    proc = subprocess.Popen(['git', 'cat-file', '--batch'], cwd=ROOT,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    findings, large, count = [], [], 0
    try:
        for obj in objects:
            parts = obj.split(b' ', 1)
            if len(parts) != 2:
                continue
            oid, name = parts
            proc.stdin.write(oid + b'\n'); proc.stdin.flush()
            header = proc.stdout.readline().split()
            size = int(header[2]); data = proc.stdout.read(size); proc.stdout.read(1)
            if header[1] != b'blob':
                continue
            count += 1
            path = name.decode('utf8', errors='replace')
            payloads = [data]
            if data.startswith(b'PK'):
                try:
                    with zipfile.ZipFile(io.BytesIO(data)) as archive:
                        payloads += [archive.read(n) for n in archive.namelist()
                                     if n.endswith(('.xml','.rels','.json','.txt','.py','.md','.jsonl'))]
                except zipfile.BadZipFile:
                    findings.append(dict(path=path, reason='invalid_archive'))
            if any(any(s in p for s in secrets) or any(x.search(p) for x in patterns) for p in payloads):
                findings.append(dict(path=path, blob=oid.decode(), reason='suspected_secret'))
            if size >= 50 * 1024 * 1024:
                large.append(dict(path=path, bytes=size))
    finally:
        proc.stdin.close(); proc.stdout.close(); proc.wait()
    return dict(reachable_blobs=count, findings=findings, blobs_over_50_mib=large,
                limitation='Pattern and known-local-secret screening cannot certify absence of all confidential material.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--history', action='store_true')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = dict(results=audit_results(), judge_calls=0)
    if args.history:
        result['history'] = audit_history()
    Path(args.output).write_text(json.dumps(result, indent=2) + '\n', encoding='utf8')
    print(json.dumps(result))
    if result.get('history', {}).get('findings'):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
