# -*- coding: utf-8 -*-
"""
settings.py
Game Settings and Global Constants
Centralized configuration file for environmental and gameplay variables.
"""
import pygame
pygame.init()

# --- Environment Configurations ---
WIDTH, HEIGHT = 720, 720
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
fontsize = 20
angle    = 0
angle2   = 0
size     = 25
movement = 300

# --- Enemy Configurations ---
starting_life    = 200
starting_zombies = 5

# --- Weapon Attributes ---
rifle_fire_rate        = 5
rifle_accuracy         = 2
rifle_timer            = 0

shotgun_accuracy       = 6
shotgun_fired          = False
shotgun_timer          = 0
shotgun_fire_rate      = 10
shotgun_bullets_per_shot = 5
seeking_bullets        = True

# --- System & Initialization Flags ---
bullet_speed    = 80 / 100
angle_offset    = 270
game_over       = False
movement_speed  = 60
movement_timer  = 0
general_timer   = 0
FULL_DISPLAY    = False
bullets_fired   = []
enemies         = []
