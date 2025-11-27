import pygame
from pygame.locals import *
from sys import exit
from random import randint

pygame.init()

# ==============================
# CONFIGURAÇÕES DA JANELA
# ==============================
largura = 1920
altura = 1080

janela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo da Cobrinha")

relogio = pygame.time.Clock()

# ==============================
# PONTUAÇÃO
# ==============================
pontos = 0
fonte = pygame.font.SysFont('arial', 60, True, True)

# ==============================
# CONFIGURAÇÃO DA COBRA
# ==============================
tamanho = 35
velocidade = 10

x = largura // 2
y = altura // 2

vx = velocidade
vy = 0

corpo = []
comprimento_inicial = 5

# ==============================
# FRUTA
# ==============================
fruta_x = randint(50, largura - 50)
fruta_y = randint(50, altura - 50)

# ==============================
# FUNÇÃO – DESENHAR COBRA
# ==============================
def desenhar_cobra(corpo):
    for pos in corpo:
        pygame.draw.rect(janela, (0, 255, 0), (pos[0], pos[1], tamanho, tamanho))

# ==============================
# LOOP PRINCIPAL
# ==============================
while True:
    relogio.tick(15)
    janela.fill((0, 0, 0))

    # ==========================
    # EVENTOS
    # ==========================
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

        elif event.type == KEYDOWN:
            if event.key == K_UP and vy == 0:
                vx = 0
                vy = -velocidade
            if event.key == K_DOWN and vy == 0:
                vx = 0
                vy = velocidade
            if event.key == K_LEFT and vx == 0:
                vx = -velocidade
                vy = 0
            if event.key == K_RIGHT and vx == 0:
                vx = velocidade
                vy = 0

    # ==========================
    # MOVIMENTO DA COBRA
    # ==========================
    x += vx
    y += vy

    # Wrap-around da tela
    if x < 0:
        x = largura
    if x > largura:
        x = 0
    if y < 0:
        y = altura
    if y > altura:
        y = 0

    # ==========================
    # ATUALIZA LISTA DO CORPO
    # ==========================
    corpo.append([x, y])
    if len(corpo) > comprimento_inicial:
        del corpo[0]

    # ==========================
    # COLISÃO CONSIGO MESMA
    # ==========================
    for parte in corpo[:-1]:
        if parte == [x, y]:
            pygame.quit()
            exit()

    # ==========================
    # FRUTA
    # ==========================
    pygame.draw.circle(janela, (255, 0, 0), (fruta_x, fruta_y), 20)

    # Comeu?
    if (x - fruta_x) ** 2 + (y - fruta_y) ** 2 < (tamanho + 20) ** 2:
        fruta_x = randint(50, largura - 50)
        fruta_y = randint(50, altura - 50)
        pontos += 1
        comprimento_inicial += 1

    # ==========================
    # DESENHO
    # ==========================
    desenhar_cobra(corpo)

    texto = fonte.render(f"Pontos: {pontos}", True, (255, 255, 255))
    janela.blit(texto, (largura // 2 - 120, 30))

    pygame.display.update()
