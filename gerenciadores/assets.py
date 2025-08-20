import pygame
from config import *

def carregar_imagem(nome, tamanho=None):
    """
    Carrega uma imagem e opcionalmente redimensiona
    Retorna uma surface pygame
    """
    try:
        imagem = pygame.image.load(nome).convert_alpha()
        if tamanho:
            imagem = pygame.transform.scale(imagem, tamanho)
        return imagem
    except:
        print(f"Imagem {nome} não encontrada. Criando placeholder.")
        superficie = pygame.Surface(tamanho if tamanho else (30, 30))
        if "gato" in nome:
            superficie.fill(VERMELHO)
        elif "queijo" in nome:
            superficie.fill(AMARELO)
        else:
            superficie.fill(AZUL)
        return superficie

def carregar_som(nome):
    """
    Carrega um arquivo de som
    Retorna um objeto Sound ou None se não encontrar
    """
    try:
        return pygame.mixer.Sound(nome)
    except:
        print(f"Som {nome} não encontrado.")
        return None

def carregar_musica(nome):
    """
    Tenta carregar música de fundo
    Retorna True se bem-sucedido, False caso contrário
    """
    try:
        pygame.mixer.music.load(nome)
        return True
    except:
        print(f"Música {nome} não encontrada.")
        return False