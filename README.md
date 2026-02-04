# 2D Shooting Game

A 2D top-down survival shooting game built entirely with [Claude Code](https://claude.ai/claude-code) and Python Pygame.

## About

This game was programmed through conversational collaboration with Claude Code (Anthropic's AI coding assistant). Every feature — from the basic game loop to the full menu system — was developed incrementally through natural language instructions.

## Gameplay

You control a green square at the center of the screen. Enemies (red squares) spawn from the top and move downward. Your goal is to survive as long as possible while scoring points by destroying enemies.

### Core Mechanics

- **HP System**: You start with 3 HP (shown as red hearts in the top-right corner). Lose all HP and the game is over.
- **Shield System**: You start with 1 shield (light blue circles below hearts). Shields absorb one hit before HP takes damage. You can hold up to 3 shields. When shielded, your player has a light blue border.
- **Ammo System**: You have 30 bullets max (shown in the top-left). Shoot to consume ammo. Pick up yellow circle drops from defeated enemies to replenish.
- **Melee Kill**: When you have no ammo, colliding with an enemy counts as a kill (grants 10 bullets and score), but you still take damage.
- **Supply Packs**: White circles with a green cross appear randomly on the field (max 2 at a time, last 10 seconds). Pick one up for a random reward:
  - 1/3 chance: +1 HP
  - 1/3 chance: +1 Shield
  - 1/3 chance: Full ammo refill

### Difficulty Scaling

The game gets harder over time:

- Enemy spawn rate increases
- Enemy movement speed increases
- Player movement speed increases (to compensate)
- Ammo drop chance increases (60% up to 80%)
- Supply pack drop chance increases (20% up to 40%)
- Enemy bullet burst count increases (1 to 3) if enemy bullets are enabled

### Difficulty Settings

Configurable options in **Settings > Difficulty**:

- **Enemy Bullets** (default: OFF) - Enemies fire orange circular bullets when they spawn. Burst count scales from single shot to triple shot as difficulty ramps up. You can shoot down enemy bullets to destroy them and recover 2 ammo.
- **Player Shield** (default: ON) - Toggle the shield system on or off. When off, supply packs give 50% chance HP / 50% chance ammo instead.

### Persistence

Best score and best survival time are saved to `save_data.json` and displayed on the main menu and game over screen. You can reset them in Settings.

## Controls

| Key | Action |
|-----|--------|
| Arrow Keys | Move player (up / down / left / right) |
| Space | Shoot bullet |
| ESC | Pause game (while playing) |

## Menus

- **Main Menu**: START, SETTINGS, QUIT
- **Pause Menu** (ESC during gameplay): CONTINUE (3s countdown), RESTART, MENU
- **Game Over**: Shows final score and survival time, MENU and QUIT buttons
- **Settings**: Reset best score, reset best time, theme toggle, difficulty options

### Theme

You can switch between **Dark Mode** and **Light Mode** in Settings:

- **Dark Mode** (default): Black background
- **Light Mode**: Light gray background

All UI text automatically adjusts for readability. Your theme preference is saved to `save_data.json`.

## Requirements

- Python >= 3.13
- Pygame >= 2.6.1
- [uv](https://docs.astral.sh/uv/) (recommended package/project manager)

## Getting Started

### 1. Install uv

If you don't have `uv` installed, follow the [official installation guide](https://docs.astral.sh/uv/getting-started/installation/):

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Clone the repository

```bash
git clone <repository-url>
cd 2d_python_shooting_game
```

### 3. Run the game

```bash
uv run python main.py
```

`uv` will automatically set up a Python 3.13+ virtual environment and install the required dependencies (Pygame) on the first run. No manual `pip install` needed.
