import pygame
import random

def tela_inicial(t, imgfundo, altt, largg, font, img_moeda, moedas_chuva):
    relogio = pygame.time.Clock()
    opacidade = 0
    aumentando = True

    fonte_titulo = pygame.font.SysFont("Arial Black", 64)

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                return t

        t.blit(imgfundo, (0, 0))  # Fundo primeiro

        # Nome do jogo com sombra
        texto_principal = fonte_titulo.render("Tiger Splash", True, (255, 215, 0))  # Texto dourado
        texto_sombra = fonte_titulo.render("Tiger Splash", True, (0, 0, 0))         # Sombra preta

        x_nome = largg // 2 - texto_principal.get_width() // 2
        y_nome = altt // 3  # Ajuste a altura se quiser mais alto/baixo

        t.blit(texto_sombra, (x_nome + 3, y_nome + 3))
        t.blit(texto_principal, (x_nome, y_nome))

        # Moedas caindo
        for moeda in moedas_chuva:
            moeda["y"] += moeda["vel"]
            t.blit(img_moeda, (moeda["x"], moeda["y"]))

            if moeda["y"] > altt:
                moeda["y"] = random.randint(-100, -10)
                moeda["x"] = random.randint(0, largg)
                moeda["vel"] = random.uniform(1, 3)

        # Texto "Pressione espaço"
        titulo = font.render('Pressione "ESPAÇO" para iniciar...', True, (255, 255, 255))
        titulo.set_alpha(opacidade)
        t.blit(titulo, (largg // 2 - titulo.get_width() // 2, altt // 2))

        pygame.display.flip()
        relogio.tick(30)

        opacidade += 7 if aumentando else -5
        if opacidade >= 255 or opacidade <= 0:
            aumentando = not aumentando