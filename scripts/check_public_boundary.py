"""Check the explicit public-file allowlist and common accidental disclosures.

This is a publication safeguard, not a semantic classifier or release approval.
"""
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_PARTS = {'private', 'local', 'research', 'data', 'drafts', 'manuscript', 'legacy', 'agent_artifacts', 'runs'}
FORBIDDEN_SUFFIXES = {'.pdf', '.docx', '.pptx', '.ipynb', '.png', '.jpg', '.jpeg', '.svg', '.zip', '.bundle', '.csv', '.log'}


def path_errors(name, mode='100644'):
    p = PurePosixPath(name)
    errors = []
    if p.is_absolute() or '..' in p.parts or '\\' in name or str(p) != name:
        errors.append('unsafe path')
    if set(p.parts) & FORBIDDEN_PARTS or p.suffix.lower() in FORBIDDEN_SUFFIXES:
        errors.append('private or unsupported artifact path')
    if mode not in {'100644', '100755'}:
        errors.append('symlink/submodule or unsupported file mode')
    return errors


def content_errors(name, payload):
    errors = []
    if len(payload) > 200_000:
        errors.append('oversized public file')
    try:
        text = payload.decode('utf-8')
    except UnicodeDecodeError:
        return errors + ['binary or non-UTF8 payload']
    if '\x00' in text:
        errors.append('binary payload')
    # Names and headings are tripwires, not exhaustive content understanding.
    patterns = [r'/home/[A-Za-z0-9_.-]+/', r'(?im)^#{1,3}\s+Abstract\s*$',
                r'(?i)\bnab' + r'ta\b', r'-----BEGIN [A-Z ]*PRIVATE KEY-----']
    if any(re.search(pattern, text) for pattern in patterns):
        errors.append('possible private content marker')
    return errors


def check(root=ROOT, staged=False):
    def git(*args):
        return subprocess.check_output(['git', '-C', str(root), *args])
    entries = {}
    for row in git('ls-files', '--stage', '-z').split(b'\x00'):
        if not row:
            continue
        info, name = row.decode().split('\t', 1)
        mode, oid, stage = info.split()
        if stage != '0':
            return ['unresolved index conflict: ' + name]
        entries[name] = mode
    def read(name):
        return git('show', ':' + name) if staged else (root / name).read_bytes()
    try:
        spec = json.loads(read('public-files.json'))
        allowed = spec['files']
        if not isinstance(allowed, list) or any(not isinstance(x, str) for x in allowed) or len(set(allowed)) != len(allowed):
            return ['invalid public allowlist']
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError):
        return ['cannot read public allowlist']
    errors = ['unlisted tracked path: ' + n for n in sorted(set(entries) - set(allowed))]
    errors += ['allowlisted path absent from index: ' + n for n in sorted(set(allowed) - set(entries))]
    for name, mode in entries.items():
        errors += [name + ': ' + e for e in path_errors(name, mode)]
        try:
            payload = read(name)
        except (OSError, subprocess.CalledProcessError):
            errors.append(name + ': unavailable file'); continue
        errors += [name + ': ' + e for e in content_errors(name, payload)]
        if name.endswith('.md'):
            text = re.sub(r'```.*?```', '', payload.decode('utf-8', errors='replace'), flags=re.S)
            for target in re.findall(r'\]\(([^\n)]+)\)', text):
                target = target.strip('<>').split('#', 1)[0]
                if not target or '://' in target or target.startswith('mailto:'):
                    continue
                import posixpath
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))
                if resolved not in entries:
                    errors.append(name + ': nonpublic or missing link: ' + target)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--staged', action='store_true')
    args = parser.parse_args()
    errors = check(staged=args.staged)
    print(json.dumps({'passed': not errors, 'errors': errors}, indent=2))
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
