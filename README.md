<h1 align="center"><b>PyRebound 📦</b></h1>

<div align="center">
<img src="pyrebound/assets/logo.png" width="300">
</div>


# Brick-Breaker game package for Command-Line interface

## Getting bothered of typing code take a break !!

PyRebound package is a minimal Brick Breaker game that runs in your terminal, built with [Rich](https://github.com/Textualize/rich).

One ball, one paddle, and four rows of bricks that break in a single hit. Clear them all to win.

```text
╭──────────── BRICK BREAKER ────────────╮
│ ████████████████████████████████████ │
│ ████████████████████████████████████ │
│ ████████████████████████████████████ │
│ ████████████████████████████████████ │
│                                      │
│              ●                       │
│                                      │
│              ▀▀▀▀▀                   │
╰──────────── Score 0/80 ──────────────╯
```

## ✨ Features

- Runs entirely in the terminal, with no window or GUI.
- Smooth, flicker-free rendering using Rich's live display.
- Arrow keys or A / D controls.
- The ball steers depending on where it hits the paddle.
- Works on Windows, macOS and Linux.

## 📋 Requirements

- Python 3.10 or newer.
- A real terminal (Windows Terminal, PowerShell, macOS Terminal, iTerm2, GNOME Terminal, and so on).

> **Note:** The game won't run when input is piped or redirected.

## 📦 Installation

### With uv (recommended)

```bash
uv tool install pyrebound
```

### With pipx

```bash
pipx install pyrebound
```

### With pip

```bash
pip install pyrebound
```

### Directly from GitHub

```bash
uv tool install git+https://github.com/Nihithius/pyrebound
```

## 🚀 Usage

Start the game:

```bash
pyrebound --break
```

Other options:

```bash
pyrebound --help       # Show usage
pyrebound --version    # Show version
```

Running `pyrebound` with no flag prints the help text.

If the `pyrebound` command isn't available on your system, run it through Python instead:

```bash
python -m pyrebound --break
```

## 🎮 Controls

| Key | Action |
|:---:|---|
| ← / A | Move paddle left |
| → / D | Move paddle right |
| Q / Esc | Quit |
| Ctrl+C | Quit |

## 🕹️ How to Play

1. Keep the ball in play by bouncing it off your paddle.
2. Each brick you hit disappears and adds one point to your score.
3. Hitting the paddle near its left or right edge sends the ball in that direction.
4. You win when every brick is gone.
5. You lose if the ball gets past the paddle.

## 🛠️ Development

Clone the repository and set up the environment:

```bash
git clone https://github.com/Nihithius/pyrebound
cd pyrebound
uv sync
```

Run the game from source:

```bash
uv run python -m pyrebound --break
```

Or use the installed script inside the project environment:

```bash
uv run pyrebound --break
```

## 📁 Project Structure

```text
brick_breaker/
├── __init__.py
├── __main__.py       
├── cli.py             # Command-line interface
├── game.py            # Game class: state, physics, rendering, main loop
└── input_handler.py   

pyproject.toml
README.md
LICENSE
```



## 🐛 Troubleshooting

### Failed to spawn: brick-breaker ... An Application Control policy has blocked this file (Windows)

Windows security settings (Smart App Control, WDAC or AppLocker) may be blocking the generated `.exe` launcher.

Run the game through Python instead:

```bash
uv run python -m pyrebound --break
```

### RuntimeError: stdin is not a terminal (macOS / Linux)

Run the game directly in an interactive terminal, not through a pipe, a script runner or an IDE output panel.

### Terminal looks broken after a crash

Type `reset` and press Enter (macOS / Linux), or close and reopen the terminal.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE.md](LICENSE) file for details.


