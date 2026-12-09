**Beta, untested on hardware.** Claude Ctrl turns a Cheap Yellow Display (ESP32-2432S028R, USB-C board) into a talk button for Claude. It pairs as a Bluetooth keyboard named "Claude Ctrl" and sends Claude's own keys. Unofficial. Not affiliated with Anthropic.

## What's new in x0.1.4
Icons on every button, as Flow Ctrl v1.1.0.

- Talk carries a microphone, Stop Claude's stop square, and Send the return-key icon.
- Send now shows its chord as keys above the words: ⌘ ↵ in the app on a Mac, Ctrl ↵ in the terminal and on a PC. It changes with the switch.
- The switch shows a chat bubble for App and a prompt for Terminal. Portrait keeps the words beside them.

**Guide:** https://woodwerd.github.io/cyd-claude-ctrl/

## Load it
Use [ESP Ctrl](https://woodwerd.github.io/esp-ctrl/) in Chrome or Edge.

- A board already running Claude Ctrl: drop in `claude-ctrl-x0.1.4-pc-update.bin` (or `-mac-update.bin`), which keeps the pairing.
- A new board, or one running something else: drop in `claude-ctrl-x0.1.4-pc.bin` (or `-mac.bin`) and click Write flash. This clears its Bluetooth pairing.

## Known open points
- Neither build has run on a board yet. They compile and run in the simulator.
- PC: `Ctrl+D` is assumed from the Mac's `Cmd+D`. Check "Toggle dictation" in the Windows app's shortcut list.
- Terminal: the talk key is a stand-in and has to be bound to `voice:pushToTalk` in Claude Code's keybindings.
- Send now in the desktop app is unconfirmed.
