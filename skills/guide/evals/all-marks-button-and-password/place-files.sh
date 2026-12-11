#!/usr/bin/env bash
set -eu
# The signup app is shared by every guide eval: ../../eval-files/signup-app
cp -R "$(dirname "$0")/../../eval-files/signup-app" .
