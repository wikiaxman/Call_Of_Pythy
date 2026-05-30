# -*- coding: utf-8 -*-
"""
utils.py
Utility Vector Operations and Asset Pipeline.
Carga los assets desde la carpeta 'assets' hacia RAM al inicio.
Compatible con Spyder y ejecutables de PyInstaller (one-file).
"""
import pygame
import math
import random
import io
import sys
import os


# ---------------------------------------------------------------------------
# Ruta base: funciona tanto en Spyder como en ejecutable PyInstaller one-file
# ---------------------------------------------------------------------------

if getattr(sys, 'frozen', False):
    # Ejecutable PyInstaller: busca 'assets' junto al .exe
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # Spyder / script normal: busca 'assets' junto a este archivo
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSETS_DIR = os.path.join(BASE_DIR, 'assets')


# ---------------------------------------------------------------------------
# Geometría / Vectores
# ---------------------------------------------------------------------------

def rotate(center, angle, hypotenuse):
    rad = math.radians(angle)
    x = center[0] + math.sin(rad) * hypotenuse
    y = center[1] - math.cos(rad) * hypotenuse
    return (x, y)


def move(point, movement, angle):
    rad = math.radians(angle)
    x = point[0] + movement * math.sin(rad)
    y = point[1] - movement * math.cos(rad)
    return (x, y)


def chase(target_pos, entity_pos, movement):
    dx = target_pos[0] - entity_pos[0]
    dy = target_pos[1] - entity_pos[1]
    dist = math.hypot(dx, dy)
    if dist == 0:
        return entity_pos
    return (entity_pos[0] + (dx / dist) * movement,
            entity_pos[1] + (dy / dist) * movement)


def two_points_distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])


def distance_trigger(target_pos, entity_pos, trigger_distance):
    return two_points_distance(target_pos, entity_pos) < trigger_distance


def angle_changed(entity, target):
    dist = two_points_distance(entity, target)
    if dist == 0:
        return 0
    return math.degrees((target[0] - entity[0]) / dist)


def rotate_point(center, point, angle):
    rad = math.radians(angle)
    ox, oy = center
    px, py = point
    qx = ox + math.cos(rad) * (px - ox) - math.sin(rad) * (py - oy)
    qy = oy + math.sin(rad) * (px - ox) + math.cos(rad) * (py - oy)
    return (qx, qy)


# ---------------------------------------------------------------------------
# Carga de assets desde disco hacia RAM
# ---------------------------------------------------------------------------

def cargar_sonido(nombre_archivo):
    """Lee el archivo de audio desde disco y lo carga en RAM como Sound."""
    ruta = os.path.join(ASSETS_DIR, nombre_archivo)
    with open(ruta, 'rb') as f:
        data = f.read()
    return pygame.mixer.Sound(io.BytesIO(data))


def cargar_imagen(nombre_archivo):
    """Lee el archivo de imagen desde disco y lo carga en RAM como Surface."""
    ruta = os.path.join(ASSETS_DIR, nombre_archivo)
    with open(ruta, 'rb') as f:
        data = f.read()
    return pygame.image.load(io.BytesIO(data))


# ---------------------------------------------------------------------------
# Assets cargados en RAM al importar este módulo
# ---------------------------------------------------------------------------

auto_fire         = cargar_sonido('Game_machine_gun.ogg')
auto_fire_playing = False
auto_fire.set_volume(0.6)

single_shot         = cargar_sonido('Gun_shot.ogg')
single_shot_playing = False
single_shot.set_volume(0.5)

shotgun = cargar_sonido('shotgun_echo.ogg')
shotgun.set_volume(0.6)

BGM_music    = cargar_sonido('Graveyard_Shift.ogg')
zombie_death = cargar_sonido('Zombie_Killed.ogg')
zombie_death.set_volume(0.7)

zombie_sprite  = cargar_imagen('zombie_face_male.png')
zombie_sprite2 = cargar_imagen('zombie_face_female.png')
sprites_list   = [zombie_sprite, zombie_sprite2]

player_sprite = cargar_imagen('player.png')
Gun           = cargar_imagen('Gun.png')


# ---------------------------------------------------------------------------
# Funciones de gameplay que dependen de assets
# ---------------------------------------------------------------------------

def chase_trigger(enemies, player, frame, WIDTH, HEIGHT):
    original   = two_points_distance((800, 800), (0, 0))
    adjustment = two_points_distance((WIDTH, HEIGHT), (0, 0))
    for zombie in enemies:
        if distance_trigger(player.position, zombie.position, 200):
            zombie.position = chase(
                player.position, zombie.position,
                150 * (frame / 1000) * (original / adjustment)
            )


def random_sprite():
    return random.randint(0, len(sprites_list) - 1)