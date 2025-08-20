import pygame
from config import *


class Botao:
    def __init__(self, x, y, largura, altura, texto, cor_normal, cor_hover, fonte):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.cor_normal = cor_normal
        self.cor_hover = cor_hover
        self.cor_atual = cor_normal
        self.fonte = fonte

    def desenhar(self, superficie):
        pygame.draw.rect(superficie, self.cor_atual, self.rect, border_radius=10)
        pygame.draw.rect(superficie, PRETO, self.rect, 2, border_radius=10)

        texto_surface = self.fonte.render(self.texto, True, PRETO)
        texto_rect = texto_surface.get_rect(center=self.rect.center)
        superficie.blit(texto_surface, texto_rect)

    def verificar_clique(self, pos):
        return self.rect.collidepoint(pos)

    def verificar_hover(self, pos):
        if self.rect.collidepoint(pos):
            self.cor_atual = self.cor_hover
            return True
        else:
            self.cor_atual = self.cor_normal
            return False