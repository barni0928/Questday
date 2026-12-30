#!/bin/sh
set -eu
cd "$(dirname "$0")"
version=$(sed -n 's/^Version: //p' package/DEBIAN/control)
chmod 755 package/usr/bin/questday
desktop-file-validate package/usr/share/applications/questday.desktop
/usr/bin/python3 -I test.py
mkdir -p dist
dpkg-deb --root-owner-group -b package "dist/questday_${version}_all.deb"
