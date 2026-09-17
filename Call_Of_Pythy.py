# -*- coding: utf-8 -*-
"""
Call_Of_Pythy.py
Main game loop — assembles environment, input handling and entity updates.
Compatible with Spyder and PyInstaller one-file builds.
"""
import pygame
import random
import sys
import time

sys.dont_write_bytecode = True
pygame.init()

from settings import *
from utils import *
from entities import * #Character, Enemy, Ammo, SFX

# --- Display ---
clock = pygame.time.Clock()
flags = pygame.RESIZABLE | pygame.HWACCEL | pygame.HWSURFACE
WIN   = pygame.display.set_mode((WIDTH, HEIGHT), flags)
pygame.display.set_caption("Call of Pythy")
pygame.display.set_icon(zombie_sprite)

# --- Initial geometry ---
enemy_pos = (WIDTH * 3 / 4, HEIGHT * 3 / 4)
center  = [WIDTH // 2, HEIGHT // 2]

# --- Sound effecs ---
death = SFX(zombie_death, 1, 250)
r_shot = SFX(auto_fire, 2, 10)
s_shot = SFX(shotgun, 3, 50)
p_shot = SFX(single_shot, 4, 0)
channels = {"rifle":r_shot,
            "shotgun":s_shot,
            "pistol":p_shot}
firing = {"rifle":False,
          "shotgun":False,
          "pistol":False}
# --- Initial entities ---
player = Character(center)
enemies.append(Enemy(enemy_pos, size, starting_life, random_sprite()))
enemies.append(Enemy((random.randint(0, WIDTH), random.randint(0, HEIGHT)),
                     size, starting_life, random_sprite()))

# --- Audio ---
BGM_music.set_volume(0.7)
BGM_music.play(loops=-1)

font     = pygame.font.SysFont('lucidaconsole', fontsize2)
hud_font = pygame.font.SysFont('lucidaconsole', fontsize)
Gun.convert_alpha()

# --- timestamps ---
start = time.perf_counter_ns()
end = time.perf_counter_ns()
frame = 0
# =============================================================================
# Main loop
# =============================================================================
while not game_over:
    clock.tick(FPS)
    start = time.perf_counter_ns()
    HEIGHT = WIN.get_height()
    WIDTH  = WIN.get_width()
    #print(f"Last frame took {frame} miliseconds")
    WIN.fill(RED)
    
    # --- Input handling ---
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
    if keys[pygame.K_q]:
        game_over = True
    if keys[pygame.K_r]:
        player = Character(center)
        enemies.clear()
        for n in range(starting_zombies):
            enemies.append(Enemy(enemy_pos, size, starting_life, random_sprite()))
            active_bullets.clear()
    if keys[pygame.K_PLUS] and not (keys[pygame.K_f] or keys[pygame.K_s]):
        for n in range(10):
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            enemies.append(Enemy([x,y], size, 
                                 starting_life, random_sprite()))
    
    # --- Sound Handling ---
    for weapon in firing.keys():
        firing[weapon] = False
    player.handle_input(keys, angle, 
                        angle_speed, frame, 
                        event, firing, active_bullets,
                        )
    if player.r_fire_rate >= 11:
        channels["rifle"].delay = 50
    if player.r_fire_rate <= 10:
        channels["rifle"].delay = 10
    if player.s_fire_rate >= 5:
        channels["shotgun"].delay = 50
    if player.s_fire_rate < 5:
        channels["shotgun"].delay = 0
    for weapon in firing.keys():
        channels[weapon].update(frame)
        if firing[weapon]:
            channels[weapon].play(channels[weapon].soundtrack)
        if weapon == "rifle":
            channels[weapon].stop(100)
        if weapon == "shotgun":
            max_time = 200
            if player.s_fire_rate >= 5:
                max_time = 200
            if player.s_fire_rate <= 4.9:
                max_time = 1e3 / player.s_fire_rate
            channels[weapon].stop(max_time)
    player.update(frame)

    # --- Rendering ---
    player.draw(WIN, WIDTH, HEIGHT)
    Gun_copy = pygame.transform.rotate(Gun, -player.angle)
    WIN.blit(Gun_copy, (player.sight[0] - Gun_copy.get_width() / 2,
                    player.sight[1] - Gun_copy.get_height() / 2))
    
    if enemies:
        for zombie in enemies:
            label  = font.render(str(zombie.life), True, YELLOW)
            zombie.draw(label)
            speed = zombie.speed * (frame / 1e3)
            if distance_trigger(player.position, 
                                zombie.position, 
                                200):
                zombie.position = chase(player.position, 
                                        zombie.position, 
                                        speed)
    zombie_killed = False
    if active_bullets:
        for bullet in active_bullets:
            bullet.draw()
            present = bullet in active_bullets
            if out_of_range(bullet.position, WIDTH, HEIGHT) and present:
                active_bullets.remove(bullet)
                continue
            if not enemies:
                bullet.position = move(bullet.position, 
                                       bullet.speed * (frame / 1e3), 
                                       bullet.angle)
            elif enemies:
                # find the closest zombie
                distances = [two_points_distance(z.position, bullet.position) for z in enemies]
                closest = min(distances)
                closest_index = distances.index(closest)
                closest_zombie = enemies[closest_index]
                if bullet.seeking and distance_trigger(closest_zombie.position, 
                                                           bullet.position, 
                                                           6*size):
                    speed = bullet.speed * (frame / 1e3)
                    bullet.position = chase(closest_zombie.position, 
                                                bullet.position, 
                                                speed)
                    if distance_trigger(bullet.position, 
                                            closest_zombie.position, 
                                            (closest_zombie.size + bullet.size)):
                            closest_zombie.life -= bullet.damage
                            present = bullet in active_bullets
                            if out_of_range(bullet.position, 
                                            WIDTH, HEIGHT) or present:
                                active_bullets.remove(bullet)
                            if closest_zombie.life <= 0 and closest_zombie in enemies:
                                enemies.remove(closest_zombie)
                                zombie_killed = True
                else:
                    speed = bullet.speed * (frame / 1e3)
                    bullet.position = move(bullet.position, 
                                    speed, 
                                    bullet.angle)
                    if out_of_range(bullet.position, WIDTH, HEIGHT) and present:
                        active_bullets.remove(bullet)
                    present = bullet in active_bullets
                    if distance_trigger(bullet.position, closest_zombie.position, (bullet.size + closest_zombie.size)):
                        closest_zombie.life -= bullet.damage
                        if present:
                            active_bullets.remove(bullet)
                        if closest_zombie.life <= 0 and closest_zombie in enemies:
                            enemies.remove(closest_zombie)
                            zombie_killed = True
    if zombie_killed:
        death.play(zombie_death)
        death.stop(death.length)
    txt2 = font.render(
        f"Last frame took {frame} miliseconds, there are {len(active_bullets)} on the screen",
        True, YELLOW)
    WIN.blit(txt2, (WIDTH // 2 - txt2.get_width() // 2,
                    HEIGHT // 2 + txt2.get_height()))
    if enemies:
        closest = math.hypot(WIDTH, HEIGHT)
        for z in enemies:
            distance = two_points_distance(z.position, player.position)
            if distance < closest:
                closest = distance
        txt1 = font.render(
            f"Stay away!, distance to closest zombie is: {round(closest, 3)}", True, YELLOW)
        WIN.blit(txt1, (WIDTH // 2 - txt1.get_width() // 2,
                        HEIGHT // 2 - txt1.get_height() // 2))
    # --- HUD ---
    hud_surface = pygame.Surface((320, 150), pygame.SRCALPHA)
    hud_surface.fill((0, 0, 0, 150))
    WIN.blit(hud_surface, (0, 0))


    hud_lines = [
        f"FPS: {round(clock.get_fps())}",
        f"Enemies: {len(enemies)}",
        f"Fire Rates - Rifle: {player.r_fire_rate} | Shotgun: {round(player.s_fire_rate, 1)}",
        f"Seeking (A): {'ON' if player.seeking else 'OFF'}",
        f"Frame: {frame} miliseconds" ,
        f"There are {len(active_bullets)} bullets on the screen",
    ]
    
    for i, line in enumerate(hud_lines):
        surf = hud_font.render(line, True, WHITE)
        WIN.blit(surf, (10, 5 + i * 25))
    
    # --- Timer resets ---
    pygame.display.flip()
    
    # --- Timer updates ---
    end = time.perf_counter_ns()
    frame = (end - start)/1e6
    death.update(frame)
active_bullets.clear()
print(f"The run time was: {1e3/frame} frames per second")
print(f"There were {len(enemies)} enemies in the screen before closing")
for item in player.__dict__.items():
    print(item)
for weapon in firing.items():
    print(weapon)
enemies.clear()
pygame.quit()
