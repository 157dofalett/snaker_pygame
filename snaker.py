import pygame
import time
import random

pygame.init()

# Configurações da tela
largura, altura = 600, 400
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Snake Game")

# Cores
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)

# Configurações da cobra
tamanho_bloco = 20
velocidade = 15

# Fonte
fonte = pygame.font.SysFont("arial", 25)

def mostrar_pontos(pontos):
    valor = fonte.render("Pontuação: " + str(pontos), True, BRANCO)
    tela.blit(valor, [10, 10])

def jogo():
    fim = False
    fechar = False

    x = largura / 2
    y = altura / 2
    dx = 0
    dy = 0

    cobra = []
    comprimento = 1

    comida_x = round(random.randrange(0, largura - tamanho_bloco) / 20.0) * 20.0
    comida_y = round(random.randrange(0, altura - tamanho_bloco) / 20.0) * 20.0

    clock = pygame.time.Clock()

    while not fim:
        while fechar:
            tela.fill(PRETO)
            msg = fonte.render("Game Over! Pressione C para jogar novamente ou Q para sair", True, VERMELHO)
            tela.blit(msg, [largura / 10, altura / 2])
            mostrar_pontos(comprimento - 1)
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_q:
                        fim = True
                        fechar = False
                    if evento.key == pygame.K_c:
                        jogo()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim = True
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    dx = -tamanho_bloco
                    dy = 0
                elif evento.key == pygame.K_RIGHT:
                    dx = tamanho_bloco
                    dy = 0
                elif evento.key == pygame.K_UP:
                    dy = -tamanho_bloco
                    dx = 0
                elif evento.key == pygame.K_DOWN:
                    dy = tamanho_bloco
                    dx = 0

        x += dx
        y += dy
        tela.fill(PRETO)
        pygame.draw.rect(tela, VERMELHO, [comida_x, comida_y, tamanho_bloco, tamanho_bloco])
        cabeca = []
        cabeca.append(x)
        cabeca.append(y)
        cobra.append(cabeca)
        if len(cobra) > comprimento:
            del cobra[0]

        for parte in cobra[:-1]:
            if parte == cabeca:
                fechar = True

        for parte in cobra:
            pygame.draw.rect(tela, VERDE, [parte[0], parte[1], tamanho_bloco, tamanho_bloco])

        mostrar_pontos(comprimento - 1)
        pygame.display.update()

        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, largura - tamanho_bloco) / 20.0) * 20.0
            comida_y = round(random.randrange(0, altura - tamanho_bloco) / 20.0) * 20.0
            comprimento += 1

        if x >= largura or x < 0 or y >= altura or y < 0:
            fechar = True

        clock.tick(velocidade)

    pygame.quit()
    quit()

jogo()