#!/bin/sh
# Smoke test, run by scripts/install-test.sh after a clean install from the
# repository. DEPOT_VERSION is the version from package.env.
set -eu
out=$(radicle-httpd --version)
echo "radicle-httpd --version: $out"
printf '%s\n' "$out" | grep -q "^radicle-httpd $DEPOT_VERSION ("
radicle-httpd --help >/dev/null
command -v git >/dev/null
