# Jinn Blackboard

**Turn your screen into an infinite chalkboard.** Draw with your finger, a pen or the mouse.
Pinch to zoom, pan with three fingers, and keep writing. The board never runs out.

![Jinn Blackboard](docs/screenshot.png)

Made for Linux laptops and tablets with touch screens, and it works just as well with a mouse.
It is one small Python file (GTK 3 + cairo), with no other dependencies.

## Features

- **Infinite canvas.** No edges. Zoom from 10 % to 300 %. Chalk keeps its on-screen size, so you zoom out to get more room and zoom in for detail.
- **Real chalk look.** Grainy strokes with a little dust, on a slate texture. The sponge leaves a faint smudge, like a real board.
- **Touch-first.** Multi-touch, pinch to zoom and three-finger pan with momentum. Zoom and pan are smoothed and synced to the display.
- **Pen support.** Pressing harder draws a thicker line, and the eraser end erases.
- **Fast.** Drawing is stored in tiles with smaller copies for zooming out, so every zoom level redraws in a few milliseconds.
- **Remembers your board.** The drawing and the view are saved when you close it and come back when you open it.
- 6 chalk colours, 3 sizes, undo (80 steps), an animated wipe that can be undone, saving a picture to `~/Pictures`, a mini-map and zoom to fit your drawing.

## Install

### Fedora, RHEL, Rocky, AlmaLinux (with updates)

From the [COPR repository](https://copr.fedorainfracloud.org/coprs/th3n00bc0d3r/jinn-blackboard/) (Fedora 43+, EL 9 and 10 with EPEL; x86_64 and aarch64):

```sh
sudo dnf copr enable th3n00bc0d3r/jinn-blackboard
sudo dnf install jinn-blackboard
```

Updates then come with your normal `sudo dnf upgrade`.

### Debian, Ubuntu, Mint, Pop!_OS (with updates)

From the project's own apt repository:

```sh
sudo wget -qO /usr/share/keyrings/jinn-blackboard.gpg https://th3n00bc0d3r.github.io/jinn-blackboard/apt/jinn-blackboard.gpg
echo "deb [signed-by=/usr/share/keyrings/jinn-blackboard.gpg] https://th3n00bc0d3r.github.io/jinn-blackboard/apt stable main" | sudo tee /etc/apt/sources.list.d/jinn-blackboard.list
sudo apt update && sudo apt install jinn-blackboard
```

Updates then come with your normal `sudo apt upgrade`. The signing key's fingerprint is
`D6F6 7D2D 15E3 1731 D7BC  97FC 6BCB 5891 D7FA F4A0`. The repository is built with
[`packaging/apt/build-repo.sh`](packaging/apt/build-repo.sh).

### Packages

For other distros, or to install without adding a repository, download the package from the [latest release](https://github.com/th3n00bc0d3r/jinn-blackboard/releases/latest) and install it. The package manager pulls in the dependencies:

| Distro | Command (in the folder you downloaded to) |
|---|---|
| Fedora | `sudo dnf install ./jinn-blackboard-1.0.1-1.fc45.noarch.rpm` |
| Debian / Ubuntu | `sudo apt install ./jinn-blackboard_1.0.1_all.deb` |
| Arch | `sudo pacman -U jinn-blackboard-1.0.1-1-any.pkg.tar.zst` |

Packaging sources are in [`packaging/rpm`](packaging/rpm), [`debian/`](debian) and [`packaging/arch`](packaging/arch).

### From source

You need Python 3 with PyGObject (GTK 3) and pycairo. Most desktops already have them:

| Distro | Command |
|---|---|
| Fedora | `sudo dnf install python3-gobject gtk3 python3-cairo` |
| Debian / Ubuntu | `sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-3.0 python3-cairo` |
| Arch | `sudo pacman -S python-gobject gtk3 python-cairo` |

Then:

```sh
git clone https://github.com/th3n00bc0d3r/jinn-blackboard.git
cd jinn-blackboard
make install            # installs for your user into ~/.local, no root needed
```

Start **Jinn Blackboard** from your app menu, or run `jinn-blackboard`. Run it again, or press Esc, to close it.
A dock or panel launcher pointing at `jinn-blackboard` works as an on/off button.

To install for all users, run `sudo make install PREFIX=/usr/local`. To remove it, run `make uninstall` with the same `PREFIX`.
You can also run it straight from the folder with `./jinn-blackboard`.

## How to use

### Touch

| Multi-touch **off** (default) | Multi-touch **on** |
|---|---|
| One finger draws | Every finger draws |
| Two fingers pinch to zoom | |
| Three fingers pan (and coast when you let go) | Three fingers put down together pan |

Tap the fingertips button in the toolbar to switch modes. It starts as off every time.
When multi-touch is off and a second finger lands just after the first, the line the first finger started is removed, because it was the start of a pinch.

### Pen and mouse

- **Pen:** draws, and pressing harder draws a thicker line. The eraser end erases.
- **Mouse:** the left button draws, the right button erases, and the wheel zooms around the pointer.

### Toolbar

Chalk colours · sizes · sponge · multi-touch on/off · **zoom** (tap: 100 % ↔ fit everything you drew) · undo · wipe board · save picture · close

### Keys

| Key | Action |
|---|---|
| Esc | Close (the board is saved) |
| Ctrl+Z | Undo |
| Delete | Wipe the board |
| Ctrl+S | Save a picture of the view to `~/Pictures` |
| Ctrl+0 | Zoom to 100 % |
| Ctrl+− | Fit everything you drew |

## Where your board is kept

`~/.local/share/jinn-blackboard/` (or `$XDG_DATA_HOME/jinn-blackboard/`) holds one PNG per 512 px tile you drew on, plus `view.json`.
Delete that folder to start with a clean board.

## Tuning

The settings are constants at the top of `jinn-blackboard`:

| Setting | Default | What it does |
|---|---|---|
| `SIZES` | `[4, 8, 16]` | chalk widths in screen pixels |
| `SPONGE` | `46` | sponge width |
| `GHOST` | `0.88` | how much the sponge removes (the rest stays as a smudge) |
| `ZOOM_MIN` / `ZOOM_MAX` | `0.1` / `3.0` | zoom range |
| `TAU_GESTURE` / `TAU_ANIM` | `0.055` / `0.11` s | how quickly the view follows your fingers / the wheel and buttons |
| `FLING_DECAY` | `0.32` s | how far a three-finger swipe coasts |
| `HISTORY` | `80` | undo steps |

## Notes

- Tested on Fedora with Xfce (X11) on a Microsoft Surface Laptop 3. It uses only GTK 3, so it should also run on GNOME, KDE and Wayland. Reports are welcome.
- Touch has to work in your system first. On Surface devices, that means the [linux-surface](https://github.com/linux-surface/linux-surface) IPTS driver and `iptsd`.
- Without a compositor the board still works, but it opens and closes without the fade.

## Development

```sh
make check                      # syntax + GTK/pycairo available
python3 tools/smoke_test.py     # headless test: draw, undo, sponge, wipe, save, reload (needs a display, or xvfb-run)
python3 tools/make_screenshot.py   # re-render docs/screenshot.png
```

Issues and pull requests are welcome. Please keep it to a single file with no dependencies beyond GTK 3 and pycairo.

## License

[MIT](LICENSE)
