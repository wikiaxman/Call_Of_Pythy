# -*- coding: utf-8 -*-
"""
Call_Of_Pythy.py
Main game loop — assembles environment, input handling and entity updates.
Compatible with Spyder and PyInstaller one-file builds.
"""
import pygame
import random
import sys

sys.dont_write_bytecode = True
pygame.init()

from settings import *
from utils import *
from entities import Character, Enemy, Ammo

# --- Display ---
clock = pygame.time.Clock()
flags = pygame.RESIZABLE | pygame.HWACCEL | pygame.HWSURFACE
WIN   = pygame.display.set_mode((WIDTH, HEIGHT), flags)
pygame.display.set_caption("Call of Pythy")
pygame.display.set_icon(zombie_sprite)

# --- Initial geometry ---
enemy_pos = (WIDTH * 3 / 4, HEIGHT * 3 / 4)
position  = (WIDTH // 2, HEIGHT // 2)
TRIANGLE  = [position,
             (position[0] + size, position[1] - 3 * size),
             (position[0] - size, position[1] - 3 * size)]

sight = rotate(position, angle, size * 2)

# --- Initial entities ---
player = Character(sight, size, position, TRIANGLE)
enemies.append(Enemy(enemy_pos, size, player, starting_life, random_sprite()))
enemies.append(Enemy((random.randint(0, WIDTH), random.randint(0, HEIGHT)),
                     size, player, starting_life, random_sprite()))

# --- Audio ---
BGM_music.set_volume(0.4)
BGM_music.play(loops=-1)

last_position = player.position
font = pygame.font.SysFont('comicsans', fontsize)
Gun.convert_alpha()

# =============================================================================
# Main loop
# =============================================================================
while not game_over:
    HEIGHT = WIN.get_height()
    WIDTH  = WIN.get_width()
    frame  = clock.tick_busy_loop(FPS)

    general_timer += frame
    shotgun_timer += frame
    rifle_timer   += frame

    WIN.fill(RED)
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

    if keys[pygame.K_q]:
        game_over = True

    # --- Fullscreen toggle (F12) ---
    if keys[pygame.K_F12] and general_timer >= 1000:
        general_timer = 0
        if not FULL_DISPLAY:
            FULL_DISPLAY = True
            prev_w, prev_h = WIDTH, HEIGHT
            WIDTH, HEIGHT = 1920, 1080
            flags = pygame.RESIZABLE | pygame.HWACCEL | pygame.HWSURFACE | pygame.FULLSCREEN
            WIN = pygame.display.set_mode((WIDTH, HEIGHT), flags)
            player.position = (player.position[0] * WIDTH / prev_w,
                               player.position[1] * HEIGHT / prev_h)
            for z in enemies:
                z.position = (z.position[0] * WIDTH / prev_w,
                              z.position[1] * HEIGHT / prev_h)
        else:
            FULL_DISPLAY = False
            prev_w, prev_h = WIDTH, HEIGHT
            WIDTH, HEIGHT = 720, 720
            flags = pygame.RESIZABLE | pygame.HWACCEL | pygame.HWSURFACE
            WIN = pygame.display.set_mode((WIDTH, HEIGHT), flags)
            player.position = (player.position[0] * WIDTH / prev_w,
                               player.position[1] * HEIGHT / prev_h)
            for z in enemies:
                z.position = (z.position[0] * WIDTH / prev_w,
                              z.position[1] * HEIGHT / prev_h)

    Gun_copy = pygame.transform.rotate(Gun, -angle)

    # --- Rotation & Movement ---
    if keys[pygame.K_LEFT] and not keys[pygame.K_RIGHT]:
        angle -= angle_offset * (frame / 1000)
        angle  = angle % 360
        TRIANGLE[1:3] = [rotate_point(position, v, -angle_offset * (frame / 1000))
                         for v in TRIANGLE[1:3]]

    if keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT]:
        angle += angle_offset * (frame / 1000)
        angle  = angle % 360
        TRIANGLE[1:3] = [rotate_point(position, v, angle_offset * (frame / 1000))
                         for v in TRIANGLE[1:3]]

    if keys[pygame.K_UP]:
        position = move(position, movement * (frame / 1000), angle)
        TRIANGLE = [move(v, movement * (frame / 1000), angle) for v in TRIANGLE]

    if keys[pygame.K_DOWN]:
        position = move(position, -movement * (frame / 1000), angle)
        TRIANGLE = [move(v, -movement * (frame / 1000), angle) for v in TRIANGLE]

    if keys[pygame.K_a] and general_timer >= 1000:
        seeking_bullets = not seeking_bullets

    # --- Rifle ---
    if keys[pygame.K_f] and rifle_timer >= (1000 / rifle_fire_rate):
        bullets_fired.append(
            Ammo(sight, angle + random.randint(-3 * rifle_accuracy, 3 * rifle_accuracy))
        )
        auto_fire_playing   = True
        single_shot_playing = True
        if keys[pygame.K_PLUS]  and not keys[pygame.K_MINUS] and rifle_fire_rate >= 1:
            rifle_fire_rate += 1
        if keys[pygame.K_MINUS] and not keys[pygame.K_PLUS]  and rifle_fire_rate >= 2:
            rifle_fire_rate -= 1

    if auto_fire_playing and (1000 / rifle_fire_rate) < 200 and general_timer > 50:
        general_timer = 0
        auto_fire.play(loops=0, maxtime=100)
        auto_fire_playing = False

    if single_shot_playing and (1000 / rifle_fire_rate) >= 200:
        single_shot.play(loops=0)
        single_shot_playing = False

    # --- Shotgun ---
    if keys[pygame.K_s] and not keys[pygame.K_f] and not shotgun_fired:
        shotgun_fired = True
        shotgun_timer = 0
        for _ in range(shotgun_bullets_per_shot):
            bullets_fired.append(
                Ammo(sight, angle + random.randint(-3 * shotgun_accuracy, 3 * shotgun_accuracy))
            )
        if 10000 / shotgun_fire_rate >= 1000:
            shotgun.play(loops=0)
        else:
            shotgun.play(loops=0, maxtime=int(10000 // shotgun_fire_rate))
        if keys[pygame.K_PLUS]  and not keys[pygame.K_MINUS] and shotgun_fire_rate >= 1:
            shotgun_fire_rate += 1
        if keys[pygame.K_MINUS] and not keys[pygame.K_PLUS]  and shotgun_fire_rate >= 2:
            shotgun_fire_rate -= 1

    # --- Reset ---
    if keys[pygame.K_r]:
        bullets_fired.clear()
        angle    = 0
        position = (WIDTH / 2, HEIGHT / 2)
        TRIANGLE = [position,
                    (WIDTH / 2 + size, HEIGHT / 2 - 3 * size),
                    (WIDTH / 2 - size, HEIGHT / 2 - 3 * size)]
        enemies.clear()
        enemies.append(Enemy((WIDTH * 3 / 4, HEIGHT * 3 / 4),
                             size, player, starting_life, random_sprite()))
        enemies.append(Enemy((random.randint(0, WIDTH), random.randint(0, HEIGHT)),
                             size, player, starting_life, random_sprite()))

    # --- Update sight & render player ---
    sight       = rotate(position, angle, size * 2)
    laser_sight = rotate(position, angle, size * 100)
    player      = Character(laser_sight, size, position, TRIANGLE)
    WIN.blit(Gun_copy, (sight[0] - Gun_copy.get_width() / 2,
                        sight[1] - Gun_copy.get_height() / 2))

    # --- Render enemies ---
    for zombie in enemies:
        zombie = Enemy(zombie.position, size, player, zombie.life, zombie.sprite)
        label  = font.render(str(zombie.life), True, YELLOW)
        WIN.blit(label, (zombie.position[0] - label.get_width() // 2,
                         zombie.position[1] + label.get_height() * 0.25))

    # --- Ballistics ---
    if bullets_fired:
        original   = two_points_distance((800, 800), (0, 0))
        adjustment = two_points_distance((WIDTH, HEIGHT), (0, 0))

        for bullet in list(bullets_fired):
            bullet.velocity = bullet_speed * frame * (adjustment / original)

            nearest_idx  = 0
            nearest_dist = float('inf')
            for idx, zombie in enumerate(enemies):
                d = two_points_distance(zombie.position, bullet.position)
                if d < nearest_dist:
                    nearest_dist = d
                    nearest_idx  = idx

            if not seeking_bullets:
                bullet.position = move(bullet.position, bullet.velocity, bullet.angle)
                bullet.draw(bullet.position)
                if enemies:
                    if distance_trigger(enemies[nearest_idx].position, bullet.position, size):
                        enemies[nearest_idx].life -= bullet.damage
                        if bullet in bullets_fired:
                            bullets_fired.remove(bullet)
                    if enemies[nearest_idx].life <= 0:
                        enemies.pop(nearest_idx)
                        zombie_death.play()
                    if not enemies:
                        starting_zombies *= 2
                        for _ in range(starting_zombies):
                            enemies.append(Enemy(
                                (random.randint(0, WIDTH), random.randint(0, HEIGHT)),
                                size, player, starting_life, random_sprite()
                            ))
            else:
                bullet.draw(bullet.position)
                if enemies:
                    if nearest_dist < 200:
                        bullet.position = chase(enemies[nearest_idx].position,
                                                bullet.position, bullet.velocity)
                        if two_points_distance(bullet.position,
                                               enemies[nearest_idx].position) < enemies[nearest_idx].size:
                            enemies[nearest_idx].life -= bullet.damage
                            if bullet in bullets_fired:
                                bullets_fired.remove(bullet)
                            if enemies[nearest_idx].life <= 0:
                                enemies.pop(nearest_idx)
                                zombie_death.play()
                            if not enemies:
                                starting_zombies *= 2
                                for _ in range(starting_zombies):
                                    enemies.append(Enemy(
                                        (random.randint(0, WIDTH), random.randint(0, HEIGHT)),
                                        size, player, starting_life, random_sprite()
                                    ))
                    else:
                        bullet.position = move(bullet.position, bullet.velocity, bullet.angle)

            # Cull out-of-bounds bullets
            if (bullet.position[0] < 0 or bullet.position[0] > WIDTH or
                    bullet.position[1] < 0 or bullet.position[1] > HEIGHT):
                if bullet in bullets_fired:
                    bullets_fired.remove(bullet)

    # --- HUD ---
    if enemies:
        chase_trigger(enemies, player, frame, WIDTH, HEIGHT)
        closest = min(two_points_distance(z.position, player.position) for z in enemies)
        txt1 = font.render(
            f"Stay away!, distance to closest zombie is: {round(closest, 3)}", True, YELLOW)
        txt2 = font.render(
            f"Last frame took {frame} miliseconds, there are {len(bullets_fired)} on the screen",
            True, YELLOW)
        WIN.blit(txt1, (WIDTH // 2 - txt1.get_width() // 2,
                        HEIGHT // 2 - txt1.get_height() // 2))
        WIN.blit(txt2, (WIDTH // 2 - txt2.get_width() // 2,
                        HEIGHT // 2 + txt1.get_height()))

    # --- Timer resets ---
    if general_timer >= 1000:
        general_timer = 0
        last_position = player.position

    if rifle_timer >= round(1000 / rifle_fire_rate, 3):
        rifle_timer = 0

    if shotgun_timer >= round(10000 / shotgun_fire_rate, 3):
        if shotgun_fired:
            shotgun_fired = False
        else:
            shotgun_timer = round(10000 / shotgun_fire_rate, 3)

    pygame.display.flip()

pygame.quit()
