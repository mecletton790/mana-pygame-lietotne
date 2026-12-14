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