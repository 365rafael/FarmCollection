import pygame
from config import *


class Jogador(pygame.sprite.Sprite):
    def __init__(self, imagem):
        super().__init__()
        self.image = imagem
        self.rect = self.image.get_rect()
        self.rect.center = (LARGURA // 2, ALTURA // 2)
        self.velocidade = 5
        self.pontos = 0
        self.direcao = "direita"

    def update(self):
        """Atualiza a posição do jogador baseado nas teclas pressionadas"""
        teclas = pygame.key.get_pressed()

        # Movimentação
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            self.rect.x -= self.velocidade
            self.direcao = "esquerda"
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            self.rect.x += self.velocidade
            self.direcao = "direita"
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            self.rect.y -= self.velocidade
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            self.rect.y += self.velocidade

        # Manter dentro da tela
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(LARGURA, self.rect.right)
        self.rect.top = max(0, self.rect.top)
        self.rect.bottom = min(ALTURA, self.rect.bottom)