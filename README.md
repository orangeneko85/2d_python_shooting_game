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

- macOS (this tutorial is for macOS users)
- Internet connection (to download dependencies)

> Python and Pygame will be automatically installed by uv. You don't need to install them manually.

## Getting Started (macOS Beginner Guide)

Follow these steps to run the game, even if you've never used the terminal before.

### Step 1: Open Terminal

1. Press `Command (⌘) + Space` on your keyboard to open Spotlight search
2. Type `Terminal`
3. Press Enter. A terminal window will open (a black or white text interface)

### Step 2: Install uv (Python Package Manager)

Copy and paste the following command into the terminal, then press Enter:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

After installation completes, **close the terminal window and open a new one** (this is required for the `uv` command to work).

### Step 3: Download the Game

#### Option A: Download ZIP (Recommended for Beginners)

1. On the GitHub page, click the green **Code** button
2. Select **Download ZIP**
3. Once downloaded, double-click the ZIP file to extract it
4. Remember where you extracted the folder (e.g., in your Downloads folder)

#### Option B: Use Git (If You Have Git Installed)

```bash
git clone <repository-url>
```

### Step 4: Navigate to the Game Folder in Terminal

If you extracted the game to your Downloads folder, type in the terminal:

```bash
cd ~/Downloads/2d_python_shooting_game-main
```

> **Tip**: If the folder name is different, adjust accordingly. You can also type `cd ` (with a space after cd), then drag and drop the folder into the terminal window — it will automatically fill in the path.

### Step 5: Run the Game

Type the following command in the terminal and press Enter:

```bash
uv run python main.py
```

On the first run, uv will automatically download Python and Pygame. This may take a few seconds to a minute. After that, the game window will appear.

### Troubleshooting

**Q: I see "uv: command not found"**

A: You probably didn't reopen the terminal. Close the current terminal window, open a new one, and try again.

**Q: I see "No such file or directory"**

A: The folder path is incorrect. Make sure you've `cd` into the correct game folder. You can use the `ls` command to see what files are in the current folder — you should see `main.py`.

**Q: The game window doesn't appear**

A: Check if there are any error messages in the terminal. If you see red text, it might be a network issue preventing dependencies from downloading.
