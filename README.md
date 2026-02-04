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

- macOS (本教程针对 macOS 用户)
- 网络连接（用于下载依赖）

> Python 和 Pygame 会由 uv 自动安装，你不需要手动安装它们。

## Getting Started (macOS 超级小白教程)

按照以下步骤，即使你从未使用过终端，也能成功运行游戏。

### 第一步：打开终端 (Terminal)

1. 按下键盘上的 `Command (⌘) + 空格键`，会弹出 Spotlight 搜索框
2. 输入 `Terminal` 或 `终端`
3. 按回车键，终端窗口就会打开（一个黑色或白色的文字界面）

### 第二步：安装 uv（Python 包管理工具）

在终端里复制粘贴以下命令，然后按回车：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

等待安装完成后，**关闭终端窗口，然后重新打开一个新的终端**（这样 uv 命令才能生效）。

### 第三步：下载游戏代码

#### 方法 A：直接下载 ZIP（推荐小白使用）

1. 在 GitHub 页面点击绿色的 **Code** 按钮
2. 选择 **Download ZIP**
3. 下载完成后，双击 ZIP 文件解压
4. 记住解压后的文件夹位置（比如在"下载"文件夹里）

#### 方法 B：使用 Git 命令（如果你有 Git）

```bash
git clone <repository-url>
```

### 第四步：在终端里进入游戏文件夹

假设你把游戏解压到了"下载"文件夹，在终端输入：

```bash
cd ~/Downloads/2d_python_shooting_game-main
```

> **提示**：如果文件夹名字不同，请根据实际名字修改。你也可以输入 `cd ` （cd 后面有个空格），然后把文件夹直接拖进终端窗口，它会自动填入路径。

### 第五步：运行游戏

在终端输入以下命令并回车：

```bash
uv run python main.py
```

首次运行时，uv 会自动下载 Python 和 Pygame，可能需要等待几秒到几十秒。之后游戏窗口就会弹出。

### 常见问题

**Q: 提示 "uv: command not found"**

A: 你可能没有重新打开终端。关闭当前终端窗口，重新打开一个新的，再试一次。

**Q: 提示 "No such file or directory"**

A: 文件夹路径不对。确认你已经 `cd` 到了正确的游戏文件夹。可以用 `ls` 命令查看当前文件夹里有什么文件，应该能看到 `main.py`。

**Q: 游戏窗口没有弹出**

A: 检查终端里有没有报错信息。如果有红色文字，可能是网络问题导致依赖没下载完。
