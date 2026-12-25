#!/usr/bin/env bash

set -u

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/.." && pwd)"

output="$(cd "$repo_root" && bash checks.sh)"
status=$?

if [[ $status -ne 0 ]]; then
  printf 'FAIL: checks.sh exited with status %d\n' "$status" >&2
  exit 1
fi

if [[ "$output" != "OK" ]]; then
  printf 'FAIL: expected checks.sh output to be "OK", got %q\n' "$output" >&2
  exit 1
fi

printf 'PASS\n'
