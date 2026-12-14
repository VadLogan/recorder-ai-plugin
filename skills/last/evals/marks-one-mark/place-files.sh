#!/usr/bin/env bash
set -eu
# Copy the signup app the sample recording points at (see ../../eval-files/README.md).
cp -R "$(dirname "$0")/../../eval-files/signup-app" .
