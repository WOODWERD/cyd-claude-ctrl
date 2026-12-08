#!/usr/bin/env bash
# Package the PlatformIO builds for a release. Usage, from the repo root: bash tools/merge.sh [outdir]
#   claude-ctrl-<ver>-pc.bin / -mac.bin                  full image at 0x0: a new board. Clears the pairing.
#   claude-ctrl-<ver>-pc-update.bin / -mac-update.bin    the app alone, at 0x10000: updates, keeps the pairing.
# Set PYTHON to a python3 that can run esptool if the default one cannot.
set -e
OUT=${1:-release}; mkdir -p "$OUT"; PY=${PYTHON:-python3}
VER=$(sed -n 's/.*CL_VERSION "\(.*\)"/\1/p' include/version.h)
APP0=$(find ~/.platformio/packages/framework-arduinoespressif32 -name boot_app0.bin | head -1)
ESPT=$(find ~/.platformio/packages/tool-esptoolpy -name esptool.py | head -1)
for h in win:pc mac:mac; do
  B=.pio/build/cyd2usb-${h%%:*}; n=${h##*:}
  "$PY" "$ESPT" --chip esp32 merge_bin -o "$OUT/claude-ctrl-$VER-$n.bin" --flash_mode dio --flash_freq 40m --flash_size 4MB \
    0x1000 $B/bootloader.bin 0x8000 $B/partitions.bin 0xe000 "$APP0" 0x10000 $B/firmware.bin
  cp $B/firmware.bin "$OUT/claude-ctrl-$VER-$n-update.bin"
done
ls -la "$OUT"
