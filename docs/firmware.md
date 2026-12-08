# Firmware & code

## Build it

The project is [PlatformIO](https://platformio.org/) with the Arduino framework.

```bash
pio run -e cyd2usb-mac
```

```bash
pio run -e cyd2usb-win
```

The first builds the Mac firmware and the second the Windows PC one. Add `-t upload` to write it to a
board over USB. `bash tools/merge.sh` packages both builds into the files a release carries.

## The simulator

`bash tools/sim/run.sh` renders every screen on a desktop, with no board, into
`tools/sim/.build/claude/`. `HOST=win bash tools/sim/run.sh` does the same for the PC build. It needs
gcc, g++ and git, and fetches LVGL the first time.

## Code map

| Path | What |
|---|---|
| `src/main.cpp` | The firmware: the keys, the screens, the touch handling. |
| `src/ble_kbd.cpp`, `src/ble_kbd.h` | The Bluetooth keyboard, on NimBLE. |
| `include/version.h` | The version shown on the splash, the About page and the serial boot line. |
| `src/assets/` | Fonts and the WOODWERD badge, as LVGL C files, with the font licences. |
| `tools/make_fonts.py` | Makes the font files from Inter and JetBrains Mono. |
| `tools/sim/` | The desktop simulator. |

## Change a key

The keys are defined near the top of `src/main.cpp`, one set for the Mac and one for the PC
(`HOST_WIN`). The terminal talk key can also be set from the build flags with `TERM_TALK_MODS`,
`TERM_TALK_KEY`, `TERM_TALK_SHORT` and `TERM_TALK_LONG`.
