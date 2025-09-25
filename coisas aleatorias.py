import pygame

pygame.init()

LARGURA, ALTURA = 800, 600
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Tela Final com Ranking")

font_titulo = pygame.font.SysFont(None, 60)
font_cabecalho = pygame.font.SysFont(None, 40, bold=True)
font_texto = pygame.font.SysFont(None, 36)

# Exemplo de dados: lista de (nome, pontuação)
ranking = [
    ("Ana", 250),
    ("Bruno", 200),
    ("Carla", 180),
    ("Diego", 160),
    ("Eva", 150),
]

def desenhar_tela_final():
    TELA.fill((30, 30, 30))  # fundo escuro

    # Título
    titulo = font_titulo.render("Placar Final", True, (255, 215, 0))  # dourado
    titulo_rect = titulo.get_rect(center=(LARGURA // 2, 80))
    TELA.blit(titulo, titulo_rect)

    # Caixa para o ranking
    box_pos = (LARGURA // 2 - 250, 150)
    box_size = (500, 300)
    box_cor = (50, 50, 50)
    borda_cor = (255, 215, 0)
    borda_largura = 4

    pygame.draw.rect(TELA, box_cor, (*box_pos, *box_size))
    pygame.draw.rect(TELA, borda_cor, (*box_pos, *box_size), borda_largura)

    # Cabeçalho da tabela
    nome_label = font_cabecalho.render("Nome", True, (255, 255, 255))
    pontos_label = font_cabecalho.render("Pontuação", True, (255, 255, 255))

    TELA.blit(nome_label, (box_pos[0] + 50, box_pos[1] + 20))
    TELA.blit(pontos_label, (box_pos[0] + 350, box_pos[1] + 20))

    # Linha separadora (opcional)
    pygame.draw.line(TELA, borda_cor,
                     (box_pos[0] + 20, box_pos[1] + 60),
                     (box_pos[0] + box_size[0] - 20, box_pos[1] + 60), 2)

    # Listar os nomes e pontuações
    y_offset = 70
    linha_altura = 40
    for i, (nome, pontos) in enumerate(ranking):
        nome_texto = font_texto.render(nome, True, (255, 255, 255))
        pontos_texto = font_texto.render(str(pontos), True, (255, 255, 255))

        TELA.blit(nome_texto, (box_pos[0] + 50, box_pos[1] + y_offset + i * linha_altura))
        TELA.blit(pontos_texto, (box_pos[0] + 350, box_pos[1] + y_offset + i * linha_altura))

    pygame.display.flip()


# Loop principal da tela final
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    desenhar_tela_final()
    pygame.time.Clock().tick(30)

pygame.quit()