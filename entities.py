# -*- coding: utf-8 -*-
"""
entities.py
Houses standalone definitions for Character, Enemy, and Ammo game objects.
"""
import pygame
import math
import random
from settings import *
from utils import *


class Character:
    """Player entity — handles position, rendering and sight line."""
    def __init__(self, position):
        # --- Player Base Stats ---
        self.position = position
        self.angle = 0
        self.sight = rotate(self.position, self.angle, size * 2)
        self.speed = 300
        # --- Weapon Base Stats ---
        
        # --- Rifle Base Stats
        self.r_fire_rate = 10 # shoots / second
        self.rifle_timer = 1e3 # miliseconds
        self.rifle_delay = 1e3 / self.r_fire_rate
        self.rifle_accuracy = 2 # drift degrees
        
        # --- Shotgun Base stats
        self.s_fire_rate = 0.5 # shoots / second
        self.shotgun_timer = 2e3 # miliseconds
        self.shotgun_delay = 1e3 / self.s_fire_rate # miliseconds
        self.shotgun_accuracy = 6 # drift degrees
        self.g_timer = 0
        self.seeking = False
        
    def update(self, frametime):
        if self.rifle_timer <= self.rifle_delay:
            self.rifle_timer += frametime
        if self.shotgun_timer <= self.shotgun_delay:
            self.shotgun_timer += frametime
        if self.g_timer <= 1e3:
            self.g_timer += frametime
    def draw(self, surface, WIDTH, HEIGHT):
        direction = rotate(self.position, self.angle, math.hypot((WIDTH),(HEIGHT)))
        surface = pygame.display.get_surface()
        pygame.draw.circle(surface, SKIN_COLORS[2], self.position, radius=size)
        pygame.draw.line(surface, BLACK, self.position, direction, width=2)
        surface.blit(player_sprite, (self.position[0] - size, self.position[1] - size))    
    def handle_input(self, pressed, angle, angle_speed, frame, event):
        # --- Rotation & Movement ---
        if pressed[pygame.K_LEFT] and not pressed[pygame.K_RIGHT]:
            self.angle -= angle_speed * (frame / 1_000)
            self.angle  = self.angle % 360
            self.sight = rotate(self.position, self.angle, size * 2)
        if pressed[pygame.K_RIGHT] and not pressed[pygame.K_LEFT]:
            self.angle += angle_speed * (frame / 1_000)
            self.angle  = self.angle % 360
            self.sight = rotate(self.position, self.angle, size * 2)
        if pressed[pygame.K_UP]:
            self.position = move(self.position, self.speed * (frame / 1e3), self.angle)
            self.sight = move(self.sight, self.speed * (frame / 1e3), self.angle)        
        if pressed[pygame.K_DOWN]:
            self.position = move(self.position, -self.speed * (frame / 1e3), self.angle)
            self.sight = move(self.sight, -self.speed * (frame / 1e3), self.angle)
        
        # --- Weapon controls ---

        # --- Shooting ---
        if pressed[pygame.K_a] and event.type == pygame.KEYUP:
            self.seeking = not self.seeking
        if pressed[pygame.K_f] and self.rifle_timer >= self.rifle_delay:
            if self.rifle_delay < 200:
                if self.g_timer > 50:
                    auto_fire.play(loops=0, maxtime=100)
                    self.g_timer = 0
            else:
                single_shot.play(loops=0)

            drift_rifle = self.angle + random.randint(-3*self.rifle_accuracy, 3*self.rifle_accuracy)
            globals()["active_bullets"].append(Ammo(self.sight, drift_rifle, self.seeking, 
                                                    len(globals()["active_bullets"])))
            self.rifle_timer = 0

        if pressed[pygame.K_s] and self.shotgun_timer >= self.shotgun_delay:
            if self.shotgun_delay < 250:
                if self.g_timer >= 50:
                    shotgun.play(loops=0, maxtime=200)
                    self.g_timer = 0
            else:
                shotgun.play(loops=0, maxtime=int(self.shotgun_delay))

            for n in range(5):
                drift_shotgun = self.angle + random.randint(-3*self.shotgun_accuracy, 3*self.shotgun_accuracy)
                globals()["active_bullets"].append(Ammo(self.sight, drift_shotgun, self.seeking, 
                                                        len(globals()["active_bullets"])))
            self.shotgun_timer = 0
        
        # --- Fire rate control ---
        if pressed[pygame.K_f] and pressed[pygame.K_PLUS]:
            self.r_fire_rate += 1
            self.rifle_delay = 1e3 / self.r_fire_rate
        if pressed[pygame.K_f] and pressed[pygame.K_MINUS] and self.r_fire_rate > 1:
            self.r_fire_rate -= 1
            self.rifle_delay = 1e3 / self.r_fire_rate
        if pressed[pygame.K_s] and pressed[pygame.K_PLUS]:
            self.s_fire_rate += 0.1
            self.shotgun_delay = 1e3 / self.s_fire_rate
        if pressed[pygame.K_s] and pressed[pygame.K_MINUS] and self.s_fire_rate > 0.1:
            self.s_fire_rate -= 0.1
            self.shotgun_delay = 1e3 / self.s_fire_rate
            
        # --- Debug out of range positinos ---
        if self.position[0] > WIDTH:
            self.position[0] = WIDTH
        if self.position[0] < 0:
            self.position[0] = 0
        if self.position[1] > HEIGHT:
            self.position[1] = HEIGHT
        if self.position[1] < 0:
            self.position[1] = 0
class Enemy:
    """Hostile agent — tracks position, health and sprite."""
    def __init__(self, enemy_pos, size, life, sprite):
        self.life     = life
        self.sprite   = sprite
        self.position = enemy_pos
        self.size     = size
        self.color    = GREEN
        self.speed = 150
    def draw(self, label):
        # font = pygame.font.SysFont('comicsans', fontsize)
        # label  = font.render(str(self.life), True, YELLOW)
        WIN = pygame.display.get_surface()
        #self.box = pygame.draw.circle(surface, self.color, self.position, radius=self.size)
        WIN.blit(sprites_list[self.sprite], (self.position[0] - size, self.position[1] - size))
        WIN.blit(label, (self.position[0] - label.get_width() // 2,
                         self.position[1] + label.get_height() * 0.25))
class Ammo:
    """Projectile — manages position, angle, velocity and rendering."""
    def __init__(self, position, angle, seeking, n):
        self.size     = 5
        self.damage   = 70
        self.index = n
        self.position = position
        self.angle    = angle
        self.speed = 700
        self.seeking = seeking
        surface = pygame.display.get_surface()
        self.box = pygame.draw.circle(surface, YELLOW, self.position, radius=self.size)

    def draw(self):
        """Redraw the projectile at the given position."""
        WIN = pygame.display.get_surface()
        surface = pygame.display.get_surface()
        pygame.draw.circle(WIN, YELLOW, self.position, radius=self.size)
