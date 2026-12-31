#!/bin/sh
set -eu
cd "$(dirname "$0")"
version=$(sed -n 's/^Version: *//p' packaging/questday.spec)
test "$version" = "$(sed -n 's/^Version: //p' package/DEBIAN/control)"
top=$(mktemp -d)
trap 'rm -rf "$top"' EXIT HUP INT TERM
mkdir -p "$top/SOURCES" "$top/stage/questday-$version" dist
cp -R package test.py "$top/stage/questday-$version/"
tar -C "$top/stage" -czf "$top/SOURCES/questday-$version.tar.gz" "questday-$version"
rpmbuild -bb --define "_topdir $top" "$@" packaging/questday.spec
cp "$top"/RPMS/noarch/questday-*.noarch.rpm dist/
