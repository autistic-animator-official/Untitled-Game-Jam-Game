import pygame
import os
import sys
import random
from pathlib import Path
from random import choice
from pygame import mixer
import time

player_path = Path(__file__).parent / "assets/player_sprite1.png"

def run_level(window_surface):
    player = pygame.image.load(player_path).convert_alpha()
    player_rect = player.get_rect(topleft=(100, 100))
    has_gun = False
    clock = pygame.Clock()

    mixer.init()

    menu_theme = Path(__file__).parent / "assets/Menu Theme.mp3"
    calm_theme = Path(__file__).parent / "assets/CALM THEME.mp3"
    mixer.Sound(calm_theme)
    mixer.music.load(calm_theme)
    mixer.music.set_volume(0.8)
    mixer.music.play(loops=-1)

    font = pygame.font.SysFont(None, 120)

    text_surface = font.render("you're win", True, ('red'))

    text_rect = text_surface.get_rect(center=(400, 300))

    asset_paths = [
        Path(__file__).parent / "assets/gun_sprite.png",
        Path(__file__).parent / "assets/gun_sprite2.png",
        Path(__file__).parent / "assets/gun_sprite3.png",
        Path(__file__).parent / "assets/gun_sprite4.png",
    ]

    chosen_sprite = random.choice(asset_paths)
    random_sprite = pygame.image.load(chosen_sprite).convert_alpha()

    sprite_x = random.randint(0, 1280 - random_sprite.get_width())
    sprite_y = random.randint(0, 768 - random_sprite.get_height())
    sprite_rect = random_sprite.get_rect(topleft=(sprite_x, sprite_y))

    previous_dial_time = pygame.time.get_ticks()
    dial_intervael = 10000

    won_game = False
    win_time = None
    winning_time = 5000

    dials = [
        Path(__file__).parent / f"assets/dials/dial_{i}.png"
        for i in range(1, 12)
    ]
    font = pygame.font.SysFont(None, 120)

    text_surface = font.render("you're win", True, ('red'))

    text_rect = text_surface.get_rect(center=(400, 300))

    chosen_dial = random.choice(dials)
    dial = pygame.image.load(chosen_dial).convert_alpha()

    level_running = True
    while level_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                mixer.Sound(menu_theme)
                mixer.music.load(menu_theme)
                mixer.music.set_volume(0.7)
                mixer.music.play(loops=-1)
                return

        change_dial = pygame.time.get_ticks()
        if change_dial - previous_dial_time >= dial_intervael:
            chosen_dial = random.choice(dials)
            dial = pygame.image.load(chosen_dial).convert_alpha()
            previous_dial_time = change_dial
        if chosen_dial.name == "dial_11.png" and not won_game:
            won_game = True
            win_time = pygame.time.get_ticks()

        window_surface.fill("grey")

        keys = pygame.key.get_pressed()
        if keys[pygame.K_d]:
            player_rect.x += 5
        if keys[pygame.K_a]:
            player_rect.x -= 5
        if keys[pygame.K_s]:
            player_rect.y += 5
        if keys[pygame.K_w]:
            player_rect.y -= 5

        if random_sprite is not None and player_rect.colliderect(sprite_rect):
            has_gun = True

            if chosen_sprite.name == "gun_sprite.png":
                player = pygame.image.load(Path(__file__).parent / "assets/player_sprite2.png").convert_alpha()
            elif chosen_sprite.name == "gun_sprite2.png":
                player = pygame.image.load(Path(__file__).parent / "assets/player_sprite3.png").convert_alpha()
            elif chosen_sprite.name == "gun_sprite3.png":
                player = pygame.image.load(Path(__file__).parent / "assets/player_sprite4.png").convert_alpha()
            elif chosen_sprite.name == "gun_sprite4.png":
                player = pygame.image.load(Path(__file__).parent / "assets/player_sprite5.png").convert_alpha() 

            random_sprite = None   

        if random_sprite is not None:
            window_surface.blit(random_sprite, sprite_rect)

        if won_game:
            window_surface.blit(text_surface, text_rect)
            if pygame.time.get_ticks() - win_time >= winning_time:
                level_running = False

        window_surface.blit(dial, (640, 334))
        
        window_surface.blit(player, player_rect)

        pygame.display.update()
        clock.tick(60)

    pygame.quit()