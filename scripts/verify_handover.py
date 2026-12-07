"""Verify published navigation and unchanged historical artifacts without network calls."""
import argparse
import ast
import hashlib
import importlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--protected', action='store_true', help='Requires full local runtime bundle')
    args = parser.parse_args()
    files = {n.decode('utf8') for n in subprocess.check_output(
        ['git', 'ls-files', '-z'], cwd=ROOT).split(b'\0') if n}
    # Current navigation plus all top-level technical documents; history retains its original references.
    pages = [ROOT / 'README.md', *sorted((ROOT/'docs').glob('*.md')),
             *sorted((ROOT/'docs/handover').glob('*.md')),
             *sorted((ROOT/'results').rglob('*.md'))]
    broken, checked, fragments = [], 0, []
    for page in pages:
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', page.read_text(encoding='utf8')):
            if '://' in target:
                continue
            destination, _, fragment = unquote(target).partition('#')
            path = (page.parent / destination).resolve() if destination else page
            checked += 1
            try:
                name = path.relative_to(ROOT).as_posix()
            except ValueError:
                name = ''
            tracked = name in files or (path.is_dir() and any(n.startswith(name+'/') for n in files))
            if not path.exists() or not tracked:
                broken.append(dict(page=page.relative_to(ROOT).as_posix(), target=target))
            elif fragment and path.suffix == '.md':
                headings = re.findall(r'^#{1,6}\s+(.+?)\s*#*$', path.read_text(encoding='utf8'), re.M)
                anchors = {re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in headings}
                if fragment not in anchors:
                    fragments.append(dict(page=page.relative_to(ROOT).as_posix(), target=target))
    parsed = 0
    for name in sorted(files):
        if name.endswith('.py') and name.startswith(('src/', 'scripts/', 'tests/')):
            ast.parse((ROOT/name).read_text(encoding='utf-8-sig'), filename=name)
            parsed += 1
    for name in ['api_client', 'dataset', 'calibration.factory', 'research_run',
                 'research_exports', 'general_quality_run', 'results_export']:
        importlib.import_module('canadianness_eval.'+name)
    missing_dependencies = []
    for manifest_path in (ROOT/'outputs/reports').glob('*/report_manifest.json'):
        manifest = json.loads(manifest_path.read_text(encoding='utf8'))
        dependencies = [r['path'] for r in manifest['source_artifacts']]
        dependencies += [(manifest_path.parent / name).relative_to(ROOT).as_posix()
                         for name in manifest.get('output_sha256', manifest.get('outputs'))]
        missing_dependencies += [name for name in dependencies if name not in files]
    changed, protected = [], 0
    if args.protected:
        manifest = json.loads((ROOT/'docs/repository_organization/protected_files_sha256.json').read_text())
        for name, expected in manifest.items():
            path = ROOT / name.replace('\\', '/')
            protected += 1
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                changed.append(name)
    result = dict(checked_links=checked, broken_or_unpublished_links=broken, missing_fragments=fragments,
                  python_files_parsed=parsed, core_modules_imported=7,
                  protected_files_checked=protected, changed_protected_files=changed,
                  unpublished_report_dependencies=sorted(set(missing_dependencies)), judge_calls=0)
    Path(args.output).write_text(json.dumps(result, indent=2)+'\n', encoding='utf8')
    print(json.dumps(result))
    if broken or changed or fragments or missing_dependencies:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
