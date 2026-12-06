import pygame
import os
import sys
import random
from pathlib import Path
from random import choice
from pygame import mixer
import button_working
import mainlevel

pygame.init()

# ranodm thingz under here

clock = pygame.time.Clock()

play_btn = Path(__file__).parent / "assets/play_button.png"
exitr_btn = Path(__file__).parent / "assets/exit_button.png"

window_surface = pygame.display.set_mode((1280, 768))

stbn = pygame.image.load(play_btn).convert_alpha()
ebtn = pygame.image.load(exitr_btn).convert_alpha()

# ranodm thingz above here

start_btn = button_working.Button(100, 300, stbn)
exit_btn = button_working.Button(100, 450, ebtn)

is_running = True

while is_running:

    for event in pygame.event.get():

            if event.type == pygame.QUIT:
                  is_running = False

    window_surface.fill('deepskyblue3')

    if start_btn.draw(window_surface):
         mainlevel.run_level(window_surface)
    if exit_btn.draw(window_surface):
         is_running = False

    pygame.display.update()

    clock.tick(60)

pygame.quit()