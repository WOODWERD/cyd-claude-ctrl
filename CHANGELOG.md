# Changelog

Claude Ctrl is a talk button for Claude on the Cheap Yellow Display. Unofficial. Not affiliated with Anthropic.
Versions are x-numbers until it is released.

## x0.1.4 — draft, 2026-12-09
Icons, as Flow Ctrl v1.1.0. Compiles and runs in the simulator; not on a board.

- Talk carries a microphone, Stop Claude's stop square, Send the return-key icon.
- Send now shows its chord as keys above the words: ⌘ ↵ in the app on a Mac, Ctrl ↵ in the terminal and on a PC.
  It changes with the switch.
- The switch shows a chat bubble for App and a prompt for Terminal. Portrait keeps the words beside them;
  in landscape the status line names the target.
- Portrait's Send is a square like Stop and Send now, icon over word.
- The icons are drawn by the new `tools/make_icons.py`. Return and Command are Flow Ctrl's own.

## x0.1.3 — 2026-12-08
Claude Ctrl moves to its own repository and site. Still a beta, and still not run on a board.

- The firmware is the same as x0.1.2 apart from the version number.
- The builds are now named `cyd2usb-mac` and `cyd2usb-win`.
- It was built beside Flow Ctrl, in that project's repository, up to x0.1.2. The entries below are from there.

## x0.1.2 — 2026-12-02
First public beta, with a PC build. Both builds compile and run in the simulator; neither has been tried on a board yet. Expect rough edges.

- New build `claude-cyd2usb-win` for a Windows PC. App talk key `Ctrl+D`, terminal talk key `Alt+K`,
  Send now `Ctrl+Enter`; the face and About page say Ctrl, Alt, Enter and PC.
- `Ctrl+D` is assumed from the Mac's `Cmd+D` and still has to be checked against the Windows app's
  own shortcut list.
- The Mac build is unchanged apart from the version number.

## x0.1.1 — 2026-12-01
Restyled. Compiles and runs in the simulator; not yet flashed to a board.

- Round corners, as Flow Ctrl: 12 px on buttons, a full pill for Talk, and the switch is a lozenge with a knob.
- Claude's orange (`#D97757`) is the accent: the mark beside the name, Talk's edge, a touch, and a solid
  orange Talk while Claude is listening. It replaces the gold mark and the cream fill.
- In landscape the long Talk hints take two lines so they clear the words.

## x0.1.0 — 2026-12-01
First build. Compiles and runs in the simulator; not yet flashed to a board.

- A switch on the face chooses which Claude the board drives: **App** (the Claude desktop app) or
  **Terminal** (Claude Code). The choice is remembered through power-off and updates.
- **Talk.** App: a tap sends `Cmd+D` (Toggle dictation), a second tap stops. Terminal: the talk chord is
  held while your finger is down. The chord is a stand-in, `Opt+K`, to be settled at the bench.
- **Stop** sends Esc and reads Cancel while the app is listening. **Send** sends Return.
  **Send now** sends `Cmd+Return` in the app (not confirmed yet) and `Ctrl+Return` in the terminal.
- While listening, the switch, Send and Send now are off. A long press on Talk resets the board's
  state without sending a key.
- Pairs as a Bluetooth keyboard named **Claude Ctrl**, so it can sit beside a Flow Ctrl.
- About (long-press the name): version, both talk keys, the Bluetooth address, Portrait, Flip, Forget pairing.
- The face follows WOODWERD Digital: Dark, square (changed in x0.1.1), 80 px rows, 64 px targets. Inter at weight 500 and
  JetBrains Mono, made by the new `tools/make_fonts.py`. `-DTHEME_LIGHT` builds the Light face.
- `tools/sim/run_claude.sh` renders every screen on the desktop, Dark and Light.
- Flow Ctrl is unchanged. Its build now leaves `claude_ctrl.cpp` out, and `ble_kbd.h` gains two key codes.
