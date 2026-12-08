# Third-party notices

Claude Ctrl itself is © 2026 WOODWERD LLC, MIT-licensed (see `LICENSE`). It is built on, and distributes, the following.

## Compiled into the firmware (the release `.bin` files and the PlatformIO build)

| Component | License | Notes |
|---|---|---|
| [LVGL](https://github.com/lvgl/lvgl) 9.5 | MIT | UI toolkit. `include/lv_conf.h` is derived from LVGL's template. |
| [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI) | FreeBSD (BSD-2) + portions BSD from Adafruit_GFX | Display driver |
| [XPT2046_Touchscreen](https://github.com/PaulStoffregen/XPT2046_Touchscreen) | MIT | Touch controller |
| [NimBLE-Arduino](https://github.com/h2zero/NimBLE-Arduino) 2.x | Apache-2.0 (Apache NimBLE) | Bluetooth LE HID |
| [arduino-esp32](https://github.com/espressif/arduino-esp32) core | LGPL-2.1 | Arduino core for ESP32. Full source of this project is provided, satisfying relinking requirements. |
| [ESP-IDF](https://github.com/espressif/esp-idf) components (bundled by the platform) | Apache-2.0 | |
| [platform-espressif32](https://github.com/platformio/platform-espressif32) | Apache-2.0 | Build platform only; not distributed |

The BLE HID report map in `src/ble_kbd.cpp` follows the USB HID boot-keyboard layout published in the
USB HID Usage Tables (a public specification). The PnP ID values are the community-conventional ones
used by ESP32 BLE keyboard projects and do not claim a registered vendor ID.

## Fonts (`src/assets/*.c`, converted with `tools/make_fonts.py`)

| Font | License | File |
|---|---|---|
| [Inter](https://github.com/rsms/inter) Medium 10/16/26 px | SIL Open Font License 1.1 | `src/assets/LICENSE-Inter-OFL.txt` |
| [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) Medium 10/16 px | SIL Open Font License 1.1 | `src/assets/LICENSE-JetBrainsMono-OFL.txt` |

The `.c` files are bitmap conversions of subsets of these fonts, embedded in the firmware. Under the
OFL they are Modified Versions: they remain under the OFL, are not sold on their own, and the file
names use the original names only to identify their origin.

## Hardware and CAD references

- The printed case lives in its own repository, [WOODWERD/cyd-case](https://github.com/WOODWERD/cyd-case), with its own notices.
- Board pin assignments come from [witnessmenow/ESP32-Cheap-Yellow-Display](https://github.com/witnessmenow/ESP32-Cheap-Yellow-Display) (`PINS.md`, MIT).
- "Cheap Yellow Display" / CYD is a community nickname for the Sunton ESP32-2432S028 board; no Sunton
  documentation is redistributed.

## Trademarks

**Claude** is a trademark of Anthropic, PBC. This project is an independent, unofficial accessory
that emulates a Bluetooth keyboard and sends ordinary keyboard shortcuts to Claude's apps. It is not
affiliated with, endorsed by or sponsored by Anthropic. No Anthropic artwork, logos or code are used.
"Claude Ctrl" is used descriptively (a control for Claude) and is not claimed as a brand.

The **WOODWERD** name and badge logo (`tools/logo/`, `src/assets/logo_woodwerd.c`, shown on the boot
splash) are trademarks of WOODWERD LLC and are **not** covered by the MIT licence. You may build and
use this firmware as published; if you fork it for your own product, replace the logo with your own
(`tools/make_logo.py` takes any SVG).
