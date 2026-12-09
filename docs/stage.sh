#!/bin/sh
set -eu

cd "$(dirname "$0")/.."
mkdir -p docs/_source/img
cp README.md HOWTOINSTALL.md HOWTORUN.md DOCUMENTATION.md CHANGELOG.md docs/_source/
cp img/logo-RVEtool.svg img/BSC-white.svg docs/_source/img/
