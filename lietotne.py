print("Sveika, Pasaule! Drīz te būs mana pygame spēle.")

import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
ROUND_TIME = 30

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Matemātikas spēle")
pulkstenis = pygame.time.Clock()

titula_fonts = pygame.font.SysFont("Arial", 48, bold=True)
teksta_fonts = pygame.font.SysFont("Arial", 32)
hud_fonts = pygame.font.SysFont("Arial", 24)

fona_krasa = (30, 30, 30)
teksta_krasa = (255, 255, 255)
akcenta_krasa = (100, 200, 100)
laba_krasa = (0, 255, 0)
slikta_krasa = (255, 0, 0)
