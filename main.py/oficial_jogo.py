import pygame
import random
import sys
import teste  # Seu módulo para a tela inicial personalizada

pygame.init()

# Fonts para textos na tela
font_cabecalho_pequeno = pygame.font.SysFont(None, 35, bold=True)
font_texto_pequeno = pygame.font.SysFont(None, 25)
fonte = pygame.font.SysFont("Arial Black", 24)

# nome tela inicial
fonte_titul0 = pygame.font.SysFont("Arial Black", 64)
texto_titulo = fonte_titul0.render("Tiger Splash", True, (255, 215, 0))

#nicializa mixer de som e carrega música e efeitos
pygame.mixer.init()
pygame.mixer.music.load("song.main.mp3")         # Música de fundo
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)                      # Loop infinito da música

som_morte = pygame.mixer.Sound("musica.morte.mp3")  # Som da morte
som_morte.set_volume(1.0)

som_moeda = pygame.mixer.Sound("som.moeda.mp3")     # Som ao pegar moeda
som_moeda.set_volume(1.0)

# Configurações da tela e cores
LARGURA = 1200
ALTURA = 700
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("TIGER SPLASH")

VERDE = (255, 215, 0)
PRETO = (0, 0, 0)

clock = pygame.time.Clock()
FPS = 60  # Frames por segundo para controlar velocidade do jogo

# Configurações do cano (obstáculos)
cano_largura = 100
cano_espaco = 150  # Espaço vertical entre canos (passagem)

# Carregando textura dos canos, escalando e girando para cano de cima
cano_textura = pygame.image.load("image.cano.png").convert_alpha()
cano_textura = pygame.transform.scale(cano_textura, (cano_largura, 400))
cano_textura_cima = pygame.transform.flip(cano_textura, False, True)

# Imagens do personagem e moedas, com ajuste de tamanho e transparência
tigrinho_grades_img = pygame.image.load("tigrinho.preso.jpg").convert()
tigrinho_grades_img.set_colorkey((255, 255, 255))
tigrinho_grades_img = pygame.transform.scale(tigrinho_grades_img, (300, 300))
tigrinho_chuva_img = pygame.transform.scale(tigrinho_grades_img, (45, 45))

imagem_fundo = pygame.image.load("tela-fundo.jpeg").convert()
imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA, ALTURA))

personagem_img = pygame.image.load("pesonage.principal.jpeg")
personagem_img.set_colorkey((255, 255, 255))
personagem_img = pygame.transform.scale(personagem_img, (60, 60))

moeda_img = pygame.image.load("moeda.jpeg").convert()
moeda_img.set_colorkey((255, 255, 255))
moeda_img = pygame.transform.scale(moeda_img, (40, 40))
moeda_img_chuva = pygame.transform.scale(moeda_img, (45, 45))
moeda_placar_img = pygame.transform.scale(moeda_img, (25, 20))

tela_final = pygame.transform.scale(imagem_fundo, (LARGURA, ALTURA))

# Configuração da chuva de moedas e "tigrinhos" (para efeito visual)
num_moedas = 30
moedas_chuva = [{"x": random.randint(0, LARGURA), "y": random.randint(-ALTURA, 0), "vel": random.uniform(1, 3)} for _ in
                range(num_moedas)]
tigrinho_chuva = [{"x": random.randint(0, LARGURA), "y": random.randint(-ALTURA, 0), "vel": random.uniform(0.2, 0.4)}
                  for _ in range(20)]

# Posição e física do personagem
bird_x = 50  # o eixo X cresce da esquerda para a direita.
bird_y = 300 # e o eixo Y cresce de cima para baixo.
velocidade = 0
gravity = 0.4
pulo = -7  # Força do pulo do personagem

# Variáveis para dificuldade dinâmica (aumenta com o tempo)
cano_velocidade = 5
gravity_inicial = gravity
cano_velocidade_inicial = cano_velocidade
difficulty_timer = 0
gravity_timer = 5000  # A cada 5 segundos, aumenta dificuldade

quantidade_cano = 5
espaco_entre_canos = 375
cano_movel_vel_vertical = 3  # Velocidade vertical do cano móvel

def criar_canos_iniciais():
    # Cria lista de canos iniciais com posições e alturas aleatórias
    return [{
        'x': LARGURA + i * espaco_entre_canos,
        'altura': random.randint(100, 400),
        'movel': False,     # Se cano é móvel verticalmente
        'pos_y': 0,
        'direcao': 1       # Direção do movimento vertical
    } for i in range(quantidade_cano)]

contador_canos = 0
pontos = 0
moedas = []
tempo_gerar_moeda = 0

def salvar_score(nome, score):
    # Salva nome e pontuação no arquivo placar.txt
    with open("placar.txt", "a") as f:
        f.write(f"{nome}:{score}\n")

def carregar_placar():
    # Lê e retorna os 5 melhores scores do arquivo, ordenados
    try:
        with open("placar.txt", "r") as f:
            linhas = f.readlines()
    except FileNotFoundError:
        return []

    placar_dict = {}
    for linha in linhas:
        try:
            nome, score = linha.strip().split(":")
            score = int(score)

            # Mantém só a maior pontuação de cada nome
            if nome in placar_dict:
                if score > placar_dict[nome]:
                    placar_dict[nome] = score
            else:
                placar_dict[nome] = score

        except (ValueError, IndexError):
            # Ignora linhas inválidas
            continue

    placar = list(placar_dict.items())
    placar.sort(key=lambda x: x[1], reverse=True)
    return placar[:5]

def desenhar_placar(tela, pos, tamanho, placar, fonte_titulo, fonte_texto):
    # Desenha o placar na tela na posição e tamanho indicados
    x, y = pos
    largura, altura = tamanho

    fundo = pygame.Surface((largura, altura))
    fundo.set_alpha(180)           # Transparência do fundo
    fundo.fill((50, 50, 50))       # Cor do fundo
    tela.blit(fundo, (x, y))

    titulo = fonte_titulo.render("Placar do jogo", True, (240, 240, 240))
    tela.blit(titulo, (x + 10, y + 10))

    espacamento = 25
    for i, (nome, ponto) in enumerate(placar):
        linha_y = y + 40 + i * espacamento
        if linha_y > y + altura - 10:
            break

        texto = fonte_texto.render(f"{i + 1}. {nome} - {ponto}", True, (255, 255, 255))
        tela.blit(texto, (x + 10, linha_y))

        # Desenha ícone de moeda ao lado do nome
        moeda_pos_x = x + 10 + texto.get_width() + 5
        moeda_pos_y = linha_y
        tela.blit(moeda_placar_img, (moeda_pos_x, moeda_pos_y))

def tela_game_over(ponto):
    # Tela para digitar nome, mostrar placar e botão reiniciar após morte
    input_ativo = True
    nome = ""
    botao_texto = font_texto_pequeno.render("REINICIAR", True, (255, 255, 255))
    botao_rect = botao_texto.get_rect()
    botao_rect.topleft = (LARGURA - botao_rect.width - 50, ALTURA - 100)
    placar = carregar_placar()

    while input_ativo:
        for eventos in pygame.event.get():
            if eventos.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if eventos.type == pygame.KEYDOWN:
                if eventos.key == pygame.K_RETURN and nome.strip() != "":
                    input_ativo = False   # Confirma nome ao apertar ENTER
                elif eventos.key == pygame.K_BACKSPACE:
                    nome = nome[:-1]      # Apaga último caractere
                else:
                    # Adiciona caractere se limite de 12 e imprimível
                    if len(nome) < 12 and eventos.unicode.isprintable():
                        nome += eventos.unicode
            if eventos.type == pygame.MOUSEBUTTONDOWN:
                if eventos.button == 1 and botao_rect.collidepoint(eventos.pos):
                    if nome.strip() != "":
                        input_ativo = False

        # Desenha tela final e placar
        TELA.blit(tela_final, (0, 0))
        desenhar_placar(TELA, (LARGURA - 220, 20), (200, 180), placar, font_cabecalho_pequeno, font_texto_pequeno)

        # Animação dos tigrinhos caindo
        for t in tigrinho_chuva:
            t["y"] += t["vel"]
            TELA.blit(tigrinho_chuva_img, (t["x"], t["y"]))
            if t["y"] > ALTURA:
                t["y"] = random.randint(-100, -10)
                t["x"] = random.randint(0, LARGURA)

        texto_topo = font_cabecalho_pequeno.render("Receita Federal te pegou!", True, (255, 255, 255))
        TELA.blit(texto_topo, (LARGURA // 2 - texto_topo.get_width() // 2, 20))

        TELA.blit(tigrinho_grades_img, (LARGURA // 2 - tigrinho_grades_img.get_width() // 2, ALTURA // 2 - 200))

        texto_score = font_cabecalho_pequeno.render(f"Sua pontuação:  {ponto}", True, (255, 255, 255))
        TELA.blit(texto_score, (50, 400))

        # Caixa para digitar nome
        caixa_nome = pygame.Rect(40, 440, 300, 40)
        pygame.draw.rect(TELA, (70, 70, 70), caixa_nome, border_radius=12)
        texto_nome = font_texto_pequeno.render(nome, True, (255, 255, 255))
        TELA.blit(texto_nome, (caixa_nome.x + 10, caixa_nome.y + 5))

        # Botão reiniciar
        pygame.draw.rect(TELA, (70, 70, 70), botao_rect.inflate(20, 10), border_radius=12)
        TELA.blit(botao_texto, botao_rect)

        pygame.display.flip()

    salvar_score(nome.strip(), pontos)  # Salva o nome e a pontuação

    # Tela de espera para reiniciar
    esperando = True
    while esperando:
        for eventos in pygame.event.get():
            if eventos.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if eventos.type == pygame.KEYDOWN and eventos.key == pygame.K_SPACE:
                esperando = False  # Aperte espaço para reiniciar

        TELA.blit(imagem_fundo, (0, 0))
        texto_final = font_cabecalho_pequeno.render(f"{nome.strip()} - Pontuação: {pontos}", True, (255, 255, 255))
        TELA.blit(texto_final, (LARGURA // 2 - texto_final.get_width() // 2, ALTURA // 2))
        instrucoes = font_cabecalho_pequeno.render("Pressione ESPAÇO para reiniciar", True, (255, 255, 255))
        TELA.blit(instrucoes, (LARGURA // 2 - instrucoes.get_width() // 2, ALTURA - 60))
        pygame.display.flip()

def reiniciar_jogo():
    # Reseta todas variáveis para reiniciar partida
    global bird_y, velocidade, pontos, contador_canos, moedas, tempo_gerar_moeda, canos
    global gravity, cano_velocidade, difficulty_timer

    bird_y = 300
    velocidade = 0
    pontos = 0
    contador_canos = 0
    moedas = []
    tempo_gerar_moeda = 0
    canos = criar_canos_iniciais()

    gravity = gravity_inicial
    cano_velocidade = cano_velocidade_inicial
    difficulty_timer = 0

    pygame.mixer.music.play(-1)  # Recomeça música de fundo

# Tela inicial do jogo (função do módulo 'teste')
teste.tela_inicial(TELA, imagem_fundo, ALTURA, LARGURA, fonte, moeda_img_chuva, moedas_chuva)

canos = criar_canos_iniciais()

rodando = True
while rodando:   #loop Principal do nosso gamee.
    dt = clock.tick(FPS)   # Controla FPS e pega tempo desde último frame
    difficulty_timer += dt

    # Aumenta dificuldade a cada 5 segundos
    if difficulty_timer >= gravity_timer:
        gravity += 0.05
        cano_velocidade += 0.3
        difficulty_timer = 0

    # Gera moedas periodicamente
    tempo_gerar_moeda += 1
    if tempo_gerar_moeda > 90:
        moedas.append([LARGURA, random.randint(100, ALTURA - 100)])
        tempo_gerar_moeda = 0

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                velocidade = pulo  # Pulo do personagem ao pressionar espaço

    velocidade += gravity
    bird_y += velocidade

    personagem_rect = pygame.Rect(bird_x, bird_y, 40, 40)  # Retângulo para colisões

    # Atualiza posição dos canos e controle de canos móveis
    for cano in canos:
        cano['x'] -= cano_velocidade
        if cano['x'] + cano_largura < 0:  # Quando cano sai da tela, reposiciona à direita
            cano['x'] = max(c['x'] for c in canos) + espaco_entre_canos
            pontos += 1
            contador_canos += 1
            if contador_canos % 3 == 0:
                cano['movel'] = True
                cano['pos_y'] = random.randint(100, ALTURA - cano_espaco - 100)
            else:
                cano['movel'] = False
                cano['altura'] = random.randint(100, 400)

        if cano['movel']:
            cano['pos_y'] += cano_movel_vel_vertical * cano['direcao']
            if cano['pos_y'] <= 50 or cano['pos_y'] + cano_espaco >= ALTURA - 50:
                cano['direcao'] *= -1  # Inverte direção do movimento vertical
            cano['altura'] = cano['pos_y']

    # Atualiza posição das moedas que caem
    for moeda in moedas:
        moeda[0] -= cano_velocidade

    # Remove moedas que saíram da tela (lado esquerdo)
    moedas = [m for m in moedas if m[0] > -30]

    # Verifica colisão do personagem com os canos
    for cano in canos:
        cano_cima_rect = pygame.Rect(cano['x'], 0, cano_largura, cano['altura'])
        cano_baixo_rect = pygame.Rect(cano['x'], cano['altura'] + cano_espaco, cano_largura,
                                     ALTURA - (cano['altura'] + cano_espaco))

        if personagem_rect.colliderect(cano_cima_rect) or personagem_rect.colliderect(cano_baixo_rect):
            som_morte.play()
            pygame.mixer.music.stop()
            tela_game_over(pontos)
            reiniciar_jogo()

    # Verifica colisão com moedas para coletar
    for moeda in moedas[:]:
        moeda_rect = pygame.Rect(moeda[0], moeda[1], 30, 30)
        if personagem_rect.colliderect(moeda_rect):
            som_moeda.play()
            moedas.remove(moeda)
            pontos += 2

    # Verifica se personagem saiu da tela (morre)
    if bird_y > ALTURA or bird_y < -50:
        som_morte.play()
        pygame.mixer.music.stop()
        tela_game_over(pontos)
        reiniciar_jogo()

    # Desenho da tela - fundo, moedas, canos, personagem e texto de pontuação
    TELA.blit(imagem_fundo, (0, 0))

    for moeda in moedas:
        TELA.blit(moeda_img, moeda)

    for cano in canos:
        altura_cima = cano['altura']
        cano_cima_img = pygame.transform.scale(cano_textura_cima, (cano_largura, altura_cima))
        TELA.blit(cano_cima_img, (cano['x'], 0))

        altura_baixo = ALTURA - (cano['altura'] + cano_espaco)
        cano_baixo_img = pygame.transform.scale(cano_textura, (cano_largura, altura_baixo))
        TELA.blit(cano_baixo_img, (cano['x'], cano['altura'] + cano_espaco))

    TELA.blit(personagem_img, (bird_x, bird_y))

    texto_pontos = font_cabecalho_pequeno.render(f"Pontos: {pontos}", True, PRETO)
    TELA.blit(texto_pontos, (10, 10))

    pygame.display.update()

pygame.quit()