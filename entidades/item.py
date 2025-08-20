import pygame
import random
from config import *

class Item(pygame.sprite.Sprite):
    def __init__(self, imagem):
        super().__init__()
        self.image = imagem
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, LARGURA - self.rect.width)
        self.rect.y = random.randint(0, ALTURA - self.rect.height)
        self.rotacao = 0
        self.imagem_original = imagem  # Guardar a imagem original para rotação

    def update_animacao(self):
        """Atualiza apenas a animação do item (rotação)"""
        self.rotacao = (self.rotacao + 1) % 360
        self.image = pygame.transform.rotate(self.imagem_original, self.rotacao / 10)
        self.rect = self.image.get_rect(center=self.rect.center)