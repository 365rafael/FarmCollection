import pygame
import sys
from config import *
from gerenciadores.assets import carregar_imagem, carregar_som, carregar_musica
from gerenciadores.jogo import GerenciadorJogo


def main():
    # Inicialização do Pygame
    pygame.init()
    pygame.mixer.init()

    # Configuração da tela
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Rato vs Gatos - Colete os Queijos!")
    clock = pygame.time.Clock()

    # Carregar assets
    assets = {
        "rato": carregar_imagem(IMAGEM_RATO, (30, 30)),
        "queijo": carregar_imagem(IMAGEM_QUEIJO, (20, 20)),
        "gato": carregar_imagem(IMAGEM_GATO, (40, 40)),
        "fundo": carregar_imagem(IMAGEM_FUNDO, (LARGURA, ALTURA))
    }

    sons = {
        "coletar": carregar_som(SOM_COLETAR),
        "gameover": carregar_som(SOM_GAMEOVER),
        "mouseover": carregar_som(SOM_MOUSEOVER),
        "clique": carregar_som(SOM_CLIQUE)
    }

    # Configurar música de fundo
    musica_carregada = carregar_musica(MUSICA_FUNDO)
    if musica_carregada:
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.5)

    # Ajustar volumes dos sons
    for som in sons.values():
        if som:
            som.set_volume(0.7)
    if sons["mouseover"]:
        sons["mouseover"].set_volume(0.5)
    if sons["clique"]:
        sons["clique"].set_volume(0.6)

    # Fontes
    fontes = {
        "pequena": pygame.font.SysFont(None, 36),
        "media": pygame.font.SysFont(None, 48),
        "grande": pygame.font.SysFont(None, 72)
    }

    # Gerenciador do jogo
    gerenciador = GerenciadorJogo(assets)

    # Loop principal
    rodando = True
    while rodando:
        clock.tick(FPS)
        mouse_pos = pygame.mouse.get_pos()

        # Processar eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            else:
                rodando = gerenciador.processar_eventos(evento, mouse_pos, sons)

        # Atualizar
        gerenciador.atualizar(mouse_pos, sons)

        # Renderizar
        gerenciador.renderizar(tela, fontes)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()