# Contributing

## What this repository is

`disposable1` is a small disposable test repository. It contains a placeholder
[README.md](README.md), an [MIT LICENSE](LICENSE), and a single shell script,
[checks.sh](checks.sh). It has no application code, package manifest, or
dependency graph.

## Prerequisites

- A bash-capable shell (`checks.sh` uses `#!/usr/bin/env bash`) in a
  Unix-like environment.

The repository does not declare any specific runtime versions, package
manager, or external services.

## Local check

From the repository root:

```bash
./checks.sh
```

Success is the output `OK` with exit status `0`.

The repository declares no build, lint, format, type-check, or test suite, and
there is no continuous integration configuration. `checks.sh` is the only
check available today.

## Submitting a change

Changes are accepted through the GitHub repository at
https://github.com/gil-kilo/disposable1 via its issues and pull requests.

The repository documents no branch naming rules, commit conventions,
sign-off requirements, or review policy. Describe the change in your pull
request, and raise questions in an issue.

## Reporting security issues

The repository contains no security policy file. There is no documented
security contact or disclosure process.
