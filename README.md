# Flappy Bird 

A clean Python implementation of the classic Flappy Bird game built with **Pygame**.

## Controls

| Key | Action |
|-----|--------|
| `SPACE` or `↑` | Flap / Start / Restart |
| `ESC` | Quit |

## Project Structure

```text
flappy_bird/
├── assets/
│   └── sprites/          # All game images
├── src/                  # Source code for the game
│   ├── entities/
│   │   ├── bird.py       # Bird properties & physics
│   │   └── pipe.py       # Pipe spawning & logic
│   ├── constants.py      # Game settings (FPS, sizes, colors)
│   ├── game.py           # Main game loop and rendering
│   └── utils.py          # Helper functions for UI and drawing
├── main.py               # Game entry point
├── requirements.txt      # Python dependencies
├── .gitignore
└── README.md
```

## Setup & Run

```bash
# 1. Create a virtual environment
python -m venv .venv

# 2. Activate it
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the game
python main.py
```

## Requirements

- Python 3.9+
- Pygame 2.x
