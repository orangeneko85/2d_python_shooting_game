import pygame

# Initialize all Pygame modules (sound, display, fonts, etc.)
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Create an 800x600 window, returns a Surface object (you draw things on it)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Set the window title
pygame.display.set_caption("2D Shooting Game")

# Create a clock to control the game loop speed
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont(None, 36)
small_font = pygame.font.SysFont(None, 28)
game_over_font = pygame.font.SysFont(None, 72)
countdown_font = pygame.font.SysFont(None, 120)
title_font = pygame.font.SysFont(None, 64)
pause_title_font = pygame.font.SysFont(None, 72)

# Colors
SHIELD_COLOR = (135, 206, 250)  # Light blue
BUTTON_COLOR = (50, 150, 50)
BUTTON_HOVER_COLOR = (80, 200, 80)
QUIT_BUTTON_COLOR = (150, 50, 50)
QUIT_BUTTON_HOVER_COLOR = (200, 80, 80)
NEUTRAL_BUTTON_COLOR = (80, 80, 150)
NEUTRAL_BUTTON_HOVER_COLOR = (110, 110, 200)
TOGGLE_ON_COLOR = (50, 150, 50)
TOGGLE_ON_HOVER = (80, 200, 80)
TOGGLE_OFF_COLOR = (100, 100, 100)
TOGGLE_OFF_HOVER = (140, 140, 140)

# Player constants
PLAYER_SIZE = 40
PLAYER_SPEED_START = 4
PLAYER_SPEED_MAX = 10
HP_MAX = 3
SHIELD_MAX = 3

# Ammo constants
AMMO_MAX = 30

# Bullet constants
BULLET_WIDTH = 5
BULLET_HEIGHT = 10
BULLET_SPEED = 8

# Enemy constants
ENEMY_SIZE = 35
ENEMY_SPEED_START = 1.5
ENEMY_SPEED_MAX = 8
SPAWN_INTERVAL_START = 90
SPAWN_INTERVAL_MIN = 15
DIFFICULTY_RAMP = 0.002

# Enemy bullet constants
ENEMY_BULLET_RADIUS = ENEMY_SIZE // 3  # Radius = 1/3 enemy side (diameter = 2/3)
ENEMY_BULLET_SPEED_MULT = 2.0         # Enemy bullets are 2x enemy speed
ENEMY_BURST_MAX = 3            # Max burst count
ENEMY_BURST_DELAY = 6          # Frames between each bullet in a burst

# Ammo drop constants
DROP_CHANCE_START = 0.6
DROP_CHANCE_MAX = 0.8
DROP_RADIUS = 10

# Supply pack constants
SUPPLY_RADIUS = 14
SUPPLY_LIFETIME = 600         # 10 seconds at 60 FPS
SUPPLY_MAX_ON_SCREEN = 2
SUPPLY_CHANCE_START = 0.2
SUPPLY_CHANCE_MAX = 0.4

# Notification constants
NOTIFICATION_DURATION = 60

# --- Button layouts ---
BUTTON_WIDTH = 160
BUTTON_HEIGHT = 60
BUTTON_GAP = 30

# Menu buttons (three side by side)
MENU_BTN_WIDTH = 140
total_menu_w = MENU_BTN_WIDTH * 3 + BUTTON_GAP * 2
menu_start_x = SCREEN_WIDTH // 2 - total_menu_w // 2
MENU_BTN_Y = SCREEN_HEIGHT // 2 - BUTTON_HEIGHT // 2 + 40
start_button = pygame.Rect(
    menu_start_x, MENU_BTN_Y,
    MENU_BTN_WIDTH, BUTTON_HEIGHT,
)
settings_button = pygame.Rect(
    menu_start_x + MENU_BTN_WIDTH + BUTTON_GAP, MENU_BTN_Y,
    MENU_BTN_WIDTH, BUTTON_HEIGHT,
)
quit_button = pygame.Rect(
    menu_start_x + (MENU_BTN_WIDTH + BUTTON_GAP) * 2, MENU_BTN_Y,
    MENU_BTN_WIDTH, BUTTON_HEIGHT,
)

# Settings screen buttons (stacked vertically)
SETTINGS_BTN_WIDTH = 260
SETTINGS_BTN_HEIGHT = 50
SETTINGS_BTN_GAP = 20
settings_start_y = SCREEN_HEIGHT // 2 - 80
reset_score_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
reset_time_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
theme_toggle_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + (SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP) * 2,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
difficulty_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + (SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP) * 3,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
settings_back_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + (SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP) * 4,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)

# Difficulty screen buttons
DIFF_BTN_WIDTH = 300
DIFF_BTN_HEIGHT = 50
DIFF_BTN_GAP = 20
diff_start_y = SCREEN_HEIGHT // 2 - 40
enemy_bullets_toggle = pygame.Rect(
    SCREEN_WIDTH // 2 - DIFF_BTN_WIDTH // 2,
    diff_start_y,
    DIFF_BTN_WIDTH, DIFF_BTN_HEIGHT,
)
player_shield_toggle = pygame.Rect(
    SCREEN_WIDTH // 2 - DIFF_BTN_WIDTH // 2,
    diff_start_y + DIFF_BTN_HEIGHT + DIFF_BTN_GAP,
    DIFF_BTN_WIDTH, DIFF_BTN_HEIGHT,
)
diff_back_button = pygame.Rect(
    SCREEN_WIDTH // 2 - DIFF_BTN_WIDTH // 2,
    diff_start_y + (DIFF_BTN_HEIGHT + DIFF_BTN_GAP) * 2,
    DIFF_BTN_WIDTH, DIFF_BTN_HEIGHT,
)

# Game over buttons (two side by side)
GO_BUTTON_Y = SCREEN_HEIGHT // 2 + 210
go_menu_button = pygame.Rect(
    SCREEN_WIDTH // 2 - BUTTON_WIDTH - BUTTON_GAP // 2,
    GO_BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT,
)
go_quit_button = pygame.Rect(
    SCREEN_WIDTH // 2 + BUTTON_GAP // 2,
    GO_BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT,
)

# Pause buttons (three stacked vertically)
PAUSE_BTN_WIDTH = 200
PAUSE_BTN_HEIGHT = 50
PAUSE_BTN_GAP = 20
pause_center_y = SCREEN_HEIGHT // 2 + 20
pause_continue_button = pygame.Rect(
    SCREEN_WIDTH // 2 - PAUSE_BTN_WIDTH // 2,
    pause_center_y - PAUSE_BTN_HEIGHT - PAUSE_BTN_GAP,
    PAUSE_BTN_WIDTH, PAUSE_BTN_HEIGHT,
)
pause_restart_button = pygame.Rect(
    SCREEN_WIDTH // 2 - PAUSE_BTN_WIDTH // 2,
    pause_center_y,
    PAUSE_BTN_WIDTH, PAUSE_BTN_HEIGHT,
)
pause_menu_button = pygame.Rect(
    SCREEN_WIDTH // 2 - PAUSE_BTN_WIDTH // 2,
    pause_center_y + PAUSE_BTN_HEIGHT + PAUSE_BTN_GAP,
    PAUSE_BTN_WIDTH, PAUSE_BTN_HEIGHT,
)
