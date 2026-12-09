print("Sveika, Pasaule! Drīz te būs mana pygame spēle.")

import pygame
import random
import sys

x = random.randint(1, 100)
y = random.randint(1, 100)
print("Cik ir ", x, "+", y, "?")
a = int(x + y)

b = int(input("Ievadi pareizo atbildi: "))

if b == a:
    print("Pareizi!")
if b != a:
    print("Nepareizi! Pareizā atbilde ir: ", a)

#Pogu izveide

pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Pygame matemātikas spēle")
font = pygame.font.SysFont(None, 36)

class Button:
    def __init__(self, x, y, width, height, text, base_color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.base_color = base_color
        self.hover_color = hover_color
        self.current_color = base_color

    def draw(self, surface):
        # Mainīt pogas krāsu, ja pele ir virs tās
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            self.current_color = self.hover_color
        else:
            self.current_color = self.base_color

        # Zīmēt pogu ar noapaļotiem stūriem
        pygame.draw.rect(surface, self.current_color, self.rect, border_radius=8)

        # Rakstīt pogas tekstu centrā
        text_surf = font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False

# Izveidot pogu
start_button = Button(200, 160, 200, 60, "Sākt spēli.", (70, 130, 180), (100, 160, 210))

# Galvenais spēles cikls
while True:
    screen.fill((30, 30, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Check for button click
        if start_button.is_clicked(event):
            print("Poga nospiesta!")

    start_button.draw(screen)
    pygame.display.flip()