# Contributing (Work In Progress)

This file is currently being drafted.

## Getting Started

Clone the repository. There is nothing to install: the repo does not have a
package manifest, lockfile, or runtime version file.

Requirements: bash only.

## Local Verification

The repository provides a single check script at the root, [checks.sh](checks.sh).
Run it from the repository root:

```bash
bash checks.sh
```

Expected output:

```
OK
```

## Checks Before Submission

`bash checks.sh` is the only configured check. This repository does not contain
tests, linter configuration, formatting configuration, a type checker, or a
build command.

## Submitting a Change

This repository does not currently include a contributor guide other than this
file, nor issue/PR templates or CI configuration. See [README.md](README.md) and
[LICENSE](LICENSE).
