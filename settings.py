# -*- coding: utf-8 -*-
"""
settings.py
Game Settings and Global Constants
Centralized configuration file for environmental and gameplay variables.
"""

# --- Environment Configurations ---
WIDTH, HEIGHT = 960, 720
FPS = 0  # 0 = uncapped

# --- Color Palette (RGB) ---
WHITE  = (255, 255, 255)
PINK   = (255, 150, 255)
GREEN  = (0, 150, 0)
BLACK  = (0, 0, 0)
RED    = (255, 0, 0)
YELLOW = (255, 220, 0)
BLUE   = (0, 0, 255)
PURPLE = (255, 0, 255)
RANDOM_COLORS = [PURPLE, PINK, GREEN, YELLOW, BLUE]

# Character Skin Tones
SKINS = [[141, 85, 36], [198, 134, 66], [224, 172, 105], [241, 194, 125], [255, 219, 172]]
SKIN_COLORS = [tuple(s) for s in SKINS]

# --- Gameplay Parameters ---
fontsize = 14
fontsize2= 18
size     = 25

# --- Enemy Configurations ---
starting_life    = 200
starting_zombies = 5

# --- System & Initialization Flags ---
angle = 0
angle_speed    = 270
game_over       = False
FULL_DISPLAY    = False
active_bullets  = []
enemies         = []
