#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=../../build/violet-qt/styles
mkdir -p "$out"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for v in ${*:-5 6};do
    case "$v" in
      5) root=${QT5_ROOT:-/usr}; moc="$root/lib/qt5/bin/moc";;
      6) root=${QT6_ROOT:-/usr}; moc="$root/lib/qt6/libexec/moc";;
      *) exit 2;;
    esac
    qt=$root/include/$(gcc -dumpmachine)/qt$v
    "$moc" -I"$qt" -I"$qt/QtCore" -I"$qt/QtWidgets" violet.cpp -o "$tmp/violet.moc"
    g++ -std=c++17 -O2 -fPIC -shared -I"$tmp" -I"$qt" -I"$qt/QtGui" -I"$qt/QtCore" -I"$qt/QtWidgets" \
        violet.cpp -Wl,-z,defs -l:libQt${v}Widgets.so.$v -l:libQt${v}Gui.so.$v -l:libQt${v}Core.so.$v \
        -o "$tmp/violet.so"
    install -m755 "$tmp/violet.so" "$out/violet-qt$v.so"
done
