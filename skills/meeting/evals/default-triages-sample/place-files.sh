#!/usr/bin/env bash
set -eu
# The run's folder is the project: the signup app the sample meeting talks about (shared with the last skill's evals), plus this case's own files.
cp -R "$(dirname "$0")/../../../last/eval-files/signup-app/." .
cp -R "$(dirname "$0")/files/." .
