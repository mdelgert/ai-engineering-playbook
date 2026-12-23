#!/bin/sh
# Install one immutable release and point "current" at it. Does not start the server.
# Usage: ./deploy.sh PREFIX VERSION      Rollback: ./deploy.sh PREFIX OLD_VERSION --rollback
set -eu
[ "$#" -eq 2 ] || { [ "$#" -eq 3 ] && [ "$3" = "--rollback" ]; } || { echo "usage: $0 PREFIX VERSION [--rollback]" >&2; exit 2; }
prefix=$1 version=$2 here=$(dirname "$0")
case $version in '' | *[!A-Za-z0-9._-]* | .*) echo "bad version" >&2; exit 2 ;; esac
release=$prefix/releases/$version
if [ "${3:-}" = "--rollback" ]; then
  [ -d "$release" ] || { echo "no such release: $version" >&2; exit 1; }
else
  [ ! -e "$release" ] || { echo "release $version exists; releases are immutable" >&2; exit 1; }
  mkdir -p "$release" "$prefix/data"
  cp "$here/app.py" "$here/smoke.py" "$here/backup.py" "$release/"
  printf '%s\n' "$version" > "$release/VERSION"
fi
ln -sfn "releases/$version" "$prefix/current"
echo "current -> $version (restart the server)"
