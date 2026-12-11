import pygame
import os
import sys
import random
from pathlib import Path
from random import choice
from pygame import mixer

player_path = Path(__file__).parent / "assets/player_sprite1.png"

def run_level(window_surface):
    player = pygame.image.load(player_path).convert_alpha()
    player_rect = player.get_rect(topleft=(100, 100))
    has_gun = False
    clock = pygame.Clock()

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

    level_running = True
    while level_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                mixer.music.play(loops=-1)
                return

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
        
        window_surface.blit(player, player_rect)

        pygame.display.update()
        clock.tick(60)

    pygame.quit()