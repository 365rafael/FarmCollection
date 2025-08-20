import pygame
import random
from config import *


class Inimigo(pygame.sprite.Sprite):
    def __init__(self, imagem):
        super().__init__()
        self.image = imagem
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, LARGURA - self.rect.width)
        self.rect.y = random.randint(0, ALTURA - self.rect.height)
        self.velocidade_x = random.choice([-3, -2, -1, 1, 2, 3])
        self.velocidade_y = random.choice([-3, -2, -1, 1, 2, 3])
        self.direcao = "direita" if self.velocidade_x > 0 else "esquerda"
        self.imagem_original = imagem  # Guardar a imagem original

    def update_movimento(self):
        """Atualiza apenas o movimento do inimigo"""
        self.rect.x += self.velocidade_x
        self.rect.y += self.velocidade_y

        # Atualizar direção
        if self.velocidade_x > 0:
            self.direcao = "direita"
        elif self.velocidade_x < 0:
            self.direcao = "esquerda"

        # Virar imagem conforme direção
        if self.direcao == "esquerda":
            self.image = pygame.transform.flip(self.imagem_original, True, False)
        else:
            self.image = self.imagem_original

        # Rebater nas bordas
        if self.rect.left < 0 or self.rect.right > LARGURA:
            self.velocidade_x *= -1
        if self.rect.top < 0 or self.rect.bottom > ALTURA:
            self.velocidade_y *= -1