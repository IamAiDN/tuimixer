# TUIMixer

A small terminal UI for switching and controlling Linux audio sinks (outputs) with `pactl`.

```
✓ Headphones
  ━━━━━━━━━━━━━━━━━━━━
  ['MUTED'] HDMI / DisplayPort
  ━━━━━━━━━━━━━━━━━━━━
  Built-in Audio Analog Stereo
  ━━━━━━━━━━━━━━━━━━━━
```

Pick the output you want with <kbd>↑</kbd>/<kbd>↓</kbd> and press <kbd>Enter</kbd> to make it the default sink. Volume, mute and reset work on whichever sink is highlighted, so you don't have to switch to it first.

## Status

This works for my setup and I still use it, but **it is not actively maintained**. There won't be tagged releases — if anything changes, it'll be a commit to this README or a small tweak to the script. Fork it, hack on it, or open an issue if you find something broken, but don't expect regular updates.

## Features

- Lists all sinks with a volume bar and a `✓` on the current default
- Shows muted sinks
- Set the default sink
- Volume up/down in 5% steps
- Mute toggle
- Reset volume to 50%

## Requirements

- Linux with **PipeWire** (via `pipewire-pulse`) or **PulseAudio**
- `pactl` (from `pulseaudio-utils`, or `libpulse` on some distros)
- Python 3.9 or newer
- [Textual](https://textual.textualize.io/)

### Installing `pactl`

| Distro | Command |
| --- | --- |
| Arch | `sudo pacman -S libpulse` |
| Debian / Ubuntu | `sudo apt install pulseaudio-utils` |
| Fedora | `sudo dnf install pulseaudio-utils` |
| openSUSE | `sudo zypper install pulseaudio-utils` |

You can check it's available with:

```sh
pactl info
```

## Installation

```sh
git clone https://github.com/IamAiDN/tuimixer.git
cd tuimixer

python3 -m venv .venv
source .venv/bin/activate
pip install textual
```

## Running

```sh
python3 tuimixer.py
```

## Keybindings

| Key | Action |
| --- | --- |
| <kbd>↑</kbd> / <kbd>↓</kbd> | Move between sinks |
| <kbd>Enter</kbd> | Set highlighted sink as default |
| <kbd>→</kbd> | Volume up 5% |
| <kbd>←</kbd> | Volume down 5% |
| <kbd>m</kbd> | Mute / unmute |
| <kbd>r</kbd> | Reset volume to 50% |
| <kbd>q</kbd> | Quit |

## Notes

- The sink list is read once at startup. If you plug in a new device while the app is open, restart it to see it.
- If `pactl` isn't on your `PATH`, the app will fail on launch.

## License

No license file yet — treat it as "use it however you like".
