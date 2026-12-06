import pygame
import os
import sys
import random
from pathlib import Path
from random import choice
from pygame import mixer

player_path = Path(__file__).parent / "assets/player_sprite1.png"
dt = 0

def run_level(window_surface):
    player = pygame.image.load(player_path).convert_alpha()
    player_rect = player.get_rect(topleft=(100, 100))
    clock = pygame.Clock()

    level_running = True
    while level_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return

        window_surface.fill("red")

        keys = pygame.key.get_pressed()
        if keys[pygame.K_d]:
            player_rect.x += 5
        if keys[pygame.K_a]:
            player_rect.x -= 5
        if keys[pygame.K_s]:
            player_rect.y += 5
        if keys[pygame.K_w]:
            player_rect.y -= 5

        window_surface.blit(player, player_rect)

        pygame.display.update()
        clock.tick(60)

    pygame.quit()