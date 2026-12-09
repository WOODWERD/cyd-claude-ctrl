# Claude Ctrl

**Beta x0.1.4.** A talk button for Claude on the ESP32 Cheap Yellow Display. The board pairs with your
computer as a Bluetooth keyboard named "Claude Ctrl" and sends Claude's own keys: tap or hold **Talk**
to dictate, then **Send**.

Unofficial. Not affiliated with, endorsed by or sponsored by Anthropic.

> **Beta, not yet run on a board.** Both builds compile and run in the simulator. Neither has been tried
> on hardware yet, so expect rough edges. The open points are listed in
> [Getting started](docs/GETTING_STARTED.md#known-open-points).

![Claude Ctrl in landscape: ready for the app, listening, and ready for the terminal](docs/screens.png)

## What it does

A switch on the face chooses which Claude the board drives. The choice is kept through power-off.

- **App** is the Claude desktop app. Tap **Talk** to start dictation and tap again to stop.
- **Terminal** is Claude Code in a terminal. Hold **Talk** while you speak and let go to finish.

| Button | PC build | Mac build |
|---|---|---|
| Talk, App | `Ctrl+D`, tap and tap again | `Cmd+D`, tap and tap again |
| Talk, Terminal | `Alt+K`, held | `Opt+K`, held |
| Stop | `Esc` | `Esc` |
| Send | `Enter` | `Return` |
| Send now | `Ctrl+Enter` | `Cmd+Return` in the app, `Ctrl+Return` in a terminal |

The board cannot see Claude. "Listening" on the screen is what the board believes. If the two fall
out of step, press and hold **Talk** while it says Listening: the board resets and sends no key.

## Get it

1. Download the file for your computer from the
   [latest beta on GitHub](https://github.com/WOODWERD/cyd-claude-ctrl/releases).
2. Load it onto the board with [ESP Ctrl](https://woodwerd.github.io/esp-ctrl/).
3. Pair **Claude Ctrl** in the computer's Bluetooth settings.

[Getting started](docs/GETTING_STARTED.md) has each step in full.

## What you need

- A **USB-C / 2-USB Cheap Yellow Display** (ESP32-2432S028R, ST7789 panel) and a USB data cable.
- A Mac or a Windows PC with Bluetooth, and Chrome or Edge to load the board.
- A case is optional: [Ctrl Case](https://woodwerd.github.io/cyd-case/) fits this board.

## Docs

- [Getting started](docs/GETTING_STARTED.md): get it, load it, pair it, the terminal key, open points
- [Firmware & code](docs/firmware.md): build it yourself, the simulator, the code map
- [Changelog](CHANGELOG.md)
- [Notices and licence](THIRD_PARTY_NOTICES.md)

## Licence

© 2026 WOODWERD LLC, [MIT licence](LICENSE). Claude is a trademark of Anthropic, PBC. See
[the notices](THIRD_PARTY_NOTICES.md) for everything this firmware is built on.
