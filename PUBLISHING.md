# Publishing to graf-zero/dotfiles

This repository has its own history, separate from private setup records.
Remote: `git@github.com:graf-zero/dotfiles.git`.
Check the remote history before the first push from a new local repository.
Never overwrite remote changes without reviewing them.

## Commit identity

Use `graf-zero` as the author name and the exact GitHub-provided noreply
address shown at https://github.com/settings/emails. Configure this identity
locally for this repository to avoid inheriting a personal email address.

```bash
git config user.name graf-zero
```

Set `git config user.email` to your noreply address, then check:

```bash
python scripts/check-public.py
git diff --cached --stat
git diff --cached
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
```

Review changed files and update their manifest hashes before committing.
There is no automatic publishing script.

## SSH

Keys in repository settings are deploy keys. An authentication key added
to the account at https://github.com/settings/keys can access repositories
available to that account. A separate key per repository is optional.
A deploy key with write access can instead be restricted to one repository.

Keep keys outside this repository. Upload only the public `.pub` key to
GitHub; keep the private key local. With multiple keys, use a local SSH
host alias or `core.sshCommand`. Local SSH settings are not published here.
An SSH agent can cache an unlocked key for a limited time.

Official documentation:
https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account
https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address
