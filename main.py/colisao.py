import pygame

def tela_inicial(TELA, imagem_fundo, fonte, LARGURA, ALTURA):
    relogio = pygame.time.Clock()
    opacidade = 0
    aumentando = True
    while True:
        TELA.blit(imagem_fundo, (0, 0))
        titulo = fonte.render('Aperte "ESPAÇO" para iniciar...', True, (255, 255, 255))
        titulo.set_alpha(opacidade)
        TELA.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, ALTURA // 2))
        pygame.display.flip()
        relogio.tick(30)
        opacidade += 5 if aumentando else -5
        if opacidade >= 255 or opacidade <= 0:
            aumentando = not aumentando
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                return