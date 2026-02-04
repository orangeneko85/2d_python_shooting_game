import json
import os


SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save_data.json")


def load_save_data():
    """Load best records and settings from file."""
    try:
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
            return (
                data.get("best_score", 0),
                data.get("best_time", 0),
                data.get("enemy_bullets_enabled", False),
                data.get("player_shield_enabled", True),
                data.get("dark_mode", True),
            )
    except (FileNotFoundError, json.JSONDecodeError):
        return 0, 0, False, True, True


def save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, dark_mode=True):
    """Save best records and settings to file."""
    with open(SAVE_FILE, "w") as f:
        json.dump({
            "best_score": best_score,
            "best_time": best_time,
            "enemy_bullets_enabled": enemy_bullets_enabled,
            "player_shield_enabled": player_shield_enabled,
            "dark_mode": dark_mode,
        }, f)


def format_time(frames):
    """Convert frames to mm:ss string."""
    total_sec = frames // 60
    return f"{total_sec // 60:02d}:{total_sec % 60:02d}"
