# Privacy review scope

This collection was assembled from an explicit file list. Configuration
contents, startup commands, and key bindings were reviewed. Personal paths
were replaced with relative paths. Only color sections were exported from
KDE settings. License notices retain public upstream author information.

The collection excludes SSH/GPG keys, tokens, passwords, LUKS headers,
disk UUIDs and serial numbers, bootloader configuration, network addresses,
shell history, recent files, browser profiles, session data, application
databases, account settings, caches, logs, backups, and the private setup journal.

Public dotfiles disclose selected applications, key bindings, keyboard
layout, fonts, and visual preferences. Association with the public GitHub
account remains visible. This review does not guarantee anonymity or detect
every possible secret in future changes.

`python scripts/check-public.py` checks the explicit file list, rejects
symlinks, scans selected private-data patterns, and verifies the SHA-256
manifest. It also compares staged files with the reviewed working files.
Adding files requires review and deliberate updates to the allowlist
and manifest. Before each commit, inspect `git diff --cached` and the commit
identity. Never publish the parent directory containing private setup records.
