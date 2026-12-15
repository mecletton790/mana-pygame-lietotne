print("Sveika, Pasaule! Drīz te būs mana pygame spēle.")

import pygame
import random
import sys

pygame.init()

PLATUMS, AUGSTUMS = 800, 600
FPS = 60
kaartas_sekundes = 30

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Matemātikas spēle")
pulkstenis = pygame.time.Clock()

virsraksta_fonts = pygame.font.SysFont(None, 64)
uzdevuma_fonts = pygame.font.SysFont(None, 52)
info_fonts = pygame.font.SysFont(None, 32)

FONA_KRASA = (30, 30, 30)
TEKSTA_KRASA = (255, 255, 255)
AKCENTA_KRASA = (100, 200, 100)
PAREIZA_KRASA = (0, 255, 0)
NEPAREIZA_KRASA = (255, 0, 0)

punkti = 0
serija = 0
lietotaja_ievade = ""
atsauksme = ""
atsauksmes_krasa = TEKSTA_KRASA
sakuma_tiksi = pygame.time.get_ticks()

maks_skaitlis = min(12 + punkti, 50)
darbiba = random.choice(["+", "-", "*"])
if darbiba == "*":
    a = random.randint(2, min(12, maks_skaitlis))
    b = random.randint(2, 12)
    jautajuma_teksts = f"{a} x {b}"
    atbilde = a * b
else:
    a = random.randint(1, maks_skaitlis)
    b = random.randint(1, maks_skaitlis)
    if darbiba == "-" and b > a:
        a, b = b, a
    jautajuma_teksts = f"{a} - {b}" if darbiba == "-" else f"{a} + {b}"
atbilde = a - b if darbiba == "-" else a + b

while True:
    pagajusais_laiks = (pygame.time.get_ticks() - sakuma_tiksi) / 1000
    atlikusais_laiks = max(0.0, kaartas_sekundes - pagajusais_laiks)
    spele_beigusies = atlikusais_laiks <= 0

    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

            if notikums.type == pygame.KEYDOWN:
                if spele_beigusies and notikums.key == pygame.K_r:
                    punkti = 0
                    serija = 0
                    lietotaja_ievade = ""
                    atsauksme = ""
                    sakuma_tiksi = pygame.time.get_ticks()
                    maks_skaitlis = min(12 + punkti, 50)
                darbība = random.choice(["+", "-", "*"])
                if darbība == "*":
                    a = random.randint(2, min(12, maks_skaitlis))
                    b = random.randint(2, 12)
                    jautajuma_teksts = f"{a} x {b}"
                    atbilde = a * b
                else:
                    a = random.randint(1, maks_skaitlis)
                    b = random.randint(1, maks_skaitlis)
                    if darbība == "-" and b > a:
                        a, b = b, a
                    jautajuma_teksts = f"{a} - {b}" if darbība == "-" else f"{a} + {b}"
                    atbilde = a - b if darbība == "-" else a + b

            elif not spele_beigusies:
                if notikums.key == pygame.K_BACKSPACE:
                    lietotaja_ievade = lietotaja_ievade[:-1]
                elif notikums.key == pygame.K_MINUS and lietotaja_ievade == "":
                    lietotaja_ievade = "-"
                elif notikums.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    if lietotaja_ievade not in ("", "-"):
                        if int(lietotaja_ievade) == atbilde:
                            serija += 1
                            punkti += 1 + (serija // 3)
                            atsauksme = "Pareizi!"
                            atsauksmes_krasa = PAREIZA_KRASA
                        else:
                            serija = 0
                            atsauksme = f"Nav pareizi — {jautajuma_teksts} = {atbilde}"
                            atsauksmes_krasa = NEPAREIZA_KRASA

                        lietotaja_ievade = ""
                        maks_skaitlis = min(12 + punkti, 50)
                        darbība = random.choice(["+", "-", "*"])
                        if darbība == "*":
                            a = random.randint(2, min(12, maks_skaitlis))
                            b = random.randint(2, 12)
                            jautajuma_teksts = f"{a} x {b}"
                            atbilde = a * b
                        else:
                            a = random.randint(1, maks_skaitlis)
                            b = random.randint(1, maks_skaitlis)
                            if darbība == "-" and b > a:
                                a, b = b, a
                            jautajuma_teksts = f"{a} - {b}" if darbība == "-" else f"{a} + {b}"
                            atbilde = a - b if darbība == "-" else a + b

                elif notikums.unicode.isdigit() and len(lietotaja_ievade) < 7:
                    lietotaja_ievade += notikums.unicode

    ekrans.fill(FONA_KRASA)

    info_virsma = info_fonts.render(
        f"Punkti: {punkti}   Sērija: {serija}   Laiks: {atlikusais_laiks:4.1f}s",
        True,
        TEKSTA_KRASA,
    )
    ekrans.blit(info_virsma, (28, 24))

    if not spele_beigusies:
        j_virsma = uzdevuma_fonts.render(f"Aprēķini:  {jautajuma_teksts} = ?", True, TEKSTA_KRASA)
        ekrans.blit(j_virsma, (28, 125))

        atbildes_attels = lietotaja_ievade if lietotaja_ievade else "_"
        a_virsma = virsraksta_fonts.render(atbildes_attels, True, AKCENTA_KRASA)
        ekrans.blit(a_virsma, (28, 195))

        if atsauksme:
            f_virsma = info_fonts.render(atsauksme, True, atsauksmes_krasa)
            ekrans.blit(f_virsma, (28, 285))

        padoma_virsma = info_fonts.render(
            "Ieraksti atbildi un spied Enter (Backspace, lai dzēstu)",
            True,
            (155, 165, 180),
        )
        ekrans.blit(padoma_virsma, (28, 395))
    else:
        beigu_virsma = virsraksta_fonts.render(f"Laiks beidzies! Punkti: {punkti}", True, AKCENTA_KRASA)
        ekrans.blit(beigu_virsma, (28, 140))
        restarta_virsma = info_fonts.render("Spied R, lai spēlētu vēlreiz", True, TEKSTA_KRASA)
        ekrans.blit(restarta_virsma, (28, 220))

    pygame.display.flip()
    pulkstenis.tick(FPS)