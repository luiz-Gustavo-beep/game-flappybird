import pygame

def morte()Ç
if (bird_y < 0 or bird_y + 40 > ALTURA or
(bird_x + 40 > cano_x and bird_x < cano_x + cano_largura and
 (bird_y < cano_altura or bird_y + 40 > cano_altura + cano_espaco))):
    print("Game Over! Pontuação:", pontos)
        rodando = False
