# -*- coding: utf-8 -*-
"""
entities.py
Houses standalone definitions for Character, Enemy, and Ammo game objects.
"""
import pygame
from settings import *
from utils import *


class Character:
    """Player entity — handles position, rendering and sight line."""
    def __init__(self, direction, size, position, TRIANGLE):
        self.position = position
        self.TRIANGLE = TRIANGLE
        surface = pygame.display.get_surface()
        self.face  = pygame.draw.circle(surface, SKIN_COLORS[2], self.position, radius=size)
        self.sight = pygame.draw.line(surface, BLACK, self.position, direction, width=2)
        surface.blit(player_sprite, (self.position[0] - size, self.position[1] - size))


class Enemy:
    """Hostile agent — tracks position, health and sprite."""
    def __init__(self, enemy_pos, size, player, life, sprite):
        self.life     = life
        self.sprite   = sprite
        self.position = enemy_pos
        self.size     = size
        self.color    = GREEN
        surface = pygame.display.get_surface()
        self.box = pygame.draw.circle(surface, self.color, self.position, radius=self.size)
        surface.blit(sprites_list[self.sprite], (self.position[0] - size, self.position[1] - size))


class Ammo:
    """Projectile — manages position, angle, velocity and rendering."""
    def __init__(self, position, angle):
        self.size     = 5
        self.damage   = 20
        self.position = position
        self.angle    = angle
        self.velocity = 3
        surface = pygame.display.get_surface()
        self.box = pygame.draw.circle(surface, YELLOW, self.position, radius=self.size)

    def draw(self, position):
        """Redraw the projectile at the given position."""
        surface = pygame.display.get_surface()
        self.box = pygame.draw.circle(surface, YELLOW, position, radius=self.size)
