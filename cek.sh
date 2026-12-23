#!/bin/sh
# Cek kelengkapan laptop. Jalankan: sh cek.sh
cd "$(dirname "$0")" || exit 1
kurang=0
ok() { echo "OK      $1"; }
no() { echo "KURANG  $1"; kurang=1; }
[ "$(uname)" = Darwin ] && ok macOS || no "macOS (Windows belum didukung)"
xcode-select -p >/dev/null 2>&1 && ok "Command Line Tools" || no "Command Line Tools: xcode-select --install"
command -v python3 >/dev/null && ok python3 || no "python3 (ikut Command Line Tools)"
command -v ffmpeg >/dev/null && ok ffmpeg || no "ffmpeg: brew install ffmpeg"
[ -x /Applications/FigCraft.app/Contents/MacOS/figcraft-cli ] && ok FigCraft || no "FigCraft di folder Applications"
for f in Figtree Poppins; do
  ls ~/Library/Fonts /Library/Fonts 2>/dev/null | grep -qi "$f.*italic" && ok "font $f (+italic)" || no "font $f termasuk italic (fonts.google.com)"
done
mkdir -p ~/Documents/ArtCraft/Agents/FigCraft && ok "folder aset FigCraft"
for f in "Mebiso Carousel Feed" "DESIGN BEON"; do
  [ -f "figcraft/$f.figcraft" ] || [ -f "figcraft/$f.fig" ] && ok "file $f" || echo "NANTI   taruh $f di folder figcraft/ sebelum mendesain"
done
if [ $kurang = 0 ]; then
  for s in mb ng; do python3 -B .claude/skills/$s-carousel-feed/scripts/$s.py uji >/dev/null && ok "uji skill $s" || no "uji skill $s"; done
fi
[ $kurang = 0 ] && echo "SIAP DIPAKAI" || { echo "Lengkapi yang KURANG, lalu jalankan lagi."; exit 1; }
