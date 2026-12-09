# Getting started

Claude Ctrl is a beta that has not yet run on a board. These steps are how it is meant to go; say so
in [an issue](https://github.com/WOODWERD/cyd-claude-ctrl/issues) if one of them does not.

## Get the file

Download from the [beta releases on GitHub](https://github.com/WOODWERD/cyd-claude-ctrl/releases).

| File | For |
|---|---|
| `claude-ctrl-x0.1.4-pc.bin` | A Windows PC. A new board, or one running something else. |
| `claude-ctrl-x0.1.4-mac.bin` | A Mac. A new board, or one running something else. |
| `claude-ctrl-x0.1.4-pc-update.bin`, `-mac-update.bin` | A board already running Claude Ctrl. Keeps the pairing. |

The files are for the **USB-C / 2-USB** Cheap Yellow Display (ESP32-2432S028R, ST7789 panel).

## Load it

1. Open [ESP Ctrl](https://woodwerd.github.io/esp-ctrl/) in Chrome or Edge.
2. Plug the board in with a USB data cable and connect.
3. Drop the `.bin` file in and click **Write flash**. ESP Ctrl places it at the right address.
4. When it restarts, the Monitor shows a line such as `Claude Ctrl x0.1.4 (PC build)`.

!!! warning "This replaces what is on the board"
    A full file (`-pc.bin` or `-mac.bin`) replaces the board's firmware and clears its Bluetooth
    pairing. A board running Flow Ctrl or Media Ctrl stops being that until it is loaded again.

## Pair it

Open Bluetooth settings on the computer and add **Claude Ctrl**. The screen reads "Not paired" until
the link is up, then "Ready".

## Use it with the Claude app

Set the switch to **App**. Click into Claude's message box, then:

- **Talk**: tap to start dictation, tap again to stop.
- **Send**: sends the message.
- **Stop**: sends `Esc`. While the board is listening it reads **Cancel**, and cancels the dictation.

## Use it with Claude Code in a terminal

Claude Code's own talk key is Space, which types a space everywhere else. So the board sends a chord,
and you bind that chord once in Claude Code's keybindings file, `~/.claude/keybindings.json`:

```json
{ "bindings": [ { "context": "Chat", "bindings": { "meta+k": "voice:pushToTalk" } } ] }
```

Then set the switch to **Terminal** and hold **Talk** while you speak.

## The About page

Press and hold the status block, top left. It shows the version, both talk keys and the board's
Bluetooth address, and has **Portrait** / **Landscape**, **Flip**, and **Forget pairing**.

![Claude Ctrl in portrait: ready, listening, and the About page](screens-portrait.png)

## If the board and Claude fall out of step

The board cannot see Claude. If it says Listening and Claude is not, press and hold **Talk**: the
board goes back to Ready and sends no key.

## Known open points

- Neither build has run on a board yet.
- **PC:** `Ctrl+D` is assumed from the Mac's `Cmd+D`. Check "Toggle dictation" in the Windows app's
  shortcut list.
- **Terminal:** `Alt+K` / `Opt+K` is a stand-in and may change. On a Mac the terminal has to treat
  Option as Meta for it to arrive.
- **Send now** in the desktop app is unconfirmed.
