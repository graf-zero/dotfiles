#!/usr/bin/env python3
"""Read-only check of the reviewed publication set (not a general secret scanner)."""
from pathlib import Path
import hashlib
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = frozenset(['.gitignore', 'LICENSES/Aetheria-MIT.txt', 'LICENSES/GPL-2.0-or-later.txt', 'LICENSES/GPL-3.0-or-later.txt', 'LICENSES/Hyprland-BSD-3-Clause.txt', 'LICENSES/LGPL-2.0-or-later.txt', 'MANIFEST.sha256', 'PRIVACY.md', 'PUBLISHING.md', 'README.md', 'SOURCES.md', 'config/bash/prompt.bash', 'config/ghostty/active-tab.css', 'config/ghostty/config.ghostty', 'config/ghostty/themes/ArchAetheria', 'config/hypr/hyprland.lua', 'config/hypr/themes/aetheria.lua', 'config/kitty/kitty.conf', 'config/niri/config.kdl', 'config/noctalia/99-aetheria.toml', 'config/noctalia/palettes/Aetheria.json', 'plasma/color-schemes/Aetheria.colors', 'scripts/check-public.py', 'system/sddm.conf.d/90-silent.conf'])

def main():
    errors = []
    actual = set()
    for p in ROOT.rglob('*'):
        rel = p.relative_to(ROOT)
        if rel.parts[0] == '.git':
            continue
        if p.is_symlink():
            errors.append(f'Symlink: {rel}')
        elif p.is_file():
            actual.add(rel.as_posix())
    for name in sorted(actual ^ ALLOWED):
        errors.append(f'Unexpected or missing file: {name}')
    checks = [
        ('absolute home path', r'/(?:home|Users)/[A-Za-z0-9_.-]+'),
        ('private-key marker', r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
        ('GitHub token', r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b'),
        ('UUID', r'\b[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}\b'),
        ('IPv4 address', r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'),
        ('credential assignment', r'(?im)^\s*(?:password|passwd|access_token|api_key|client_secret)\s*[=:]\s*\S+'),
    ]
    for name in sorted(actual & ALLOWED):
        if name.startswith('LICENSES/') or name == 'scripts/check-public.py':
            continue
        content = (ROOT / name).read_text()
        for label, pattern in checks:
            if re.search(pattern, content):
                errors.append(f'{label}: {name} (value withheld)')
    manifest = ROOT / 'MANIFEST.sha256'
    if manifest.exists():
        recorded = {}
        for line in manifest.read_text().splitlines():
            digest, name = line.split('  ', 1)
            recorded[name] = digest
        if set(recorded) != ALLOWED - {'MANIFEST.sha256'}:
            errors.append('Manifest file list differs from reviewed list')
        for name, digest in recorded.items():
            if name not in ALLOWED or not (ROOT/name).is_file():
                errors.append(f'Manifest missing/unreviewed path: {name}')
            elif hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
                errors.append(f'Content changed since review: {name}')
    else:
        errors.append('Manifest missing')
    if (ROOT / '.git').is_dir():
        tracked = subprocess.run(['git','ls-files','-z'],cwd=ROOT,check=True,capture_output=True).stdout.decode().split('\0')
        for name in filter(None,tracked):
            if name not in ALLOWED:
                errors.append(f'Unreviewed path in Git index: {name}')
            elif name in actual:
                staged = subprocess.run(['git', 'show', ':' + name], cwd=ROOT, check=True, capture_output=True).stdout
                if staged != (ROOT / name).read_bytes():
                    errors.append(f'Staged version differs from reviewed working file: {name}')
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'OK: {len(ALLOWED)} reviewed files; manifest matches; no selected private-data patterns.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
