import pygame
import random
from config import *
from entidades.jogador import Jogador
from entidades.item import Item
from entidades.inimigo import Inimigo
from ui.botao import Botao


class GerenciadorJogo:
    def __init__(self, assets):
        self.assets = assets
        self.estado_jogo = MENU
        self.mouse_sobre_botao = False
        self.inicializar_jogo()
        self.criar_botoes()

    def inicializar_jogo(self):
        """Inicializa ou reinicia o jogo"""
        self.todos_sprites = pygame.sprite.Group()
        self.itens = pygame.sprite.Group()
        self.inimigos = pygame.sprite.Group()

        # Criar jogador
        self.jogador = Jogador(self.assets["rato"])
        self.todos_sprites.add(self.jogador)

        # Criar itens
        for _ in range(10):
            item = Item(self.assets["queijo"])
            self.todos_sprites.add(item)
            self.itens.add(item)

        # Criar inimigos
        for _ in range(5):
            inimigo = Inimigo(self.assets["gato"])
            self.todos_sprites.add(inimigo)
            self.inimigos.add(inimigo)

    def criar_botoes(self):
        """Cria os botões do menu"""
        fonte_pequena = pygame.font.SysFont(None, 36)

        self.botoes = {
            "jogar": Botao(LARGURA // 2 - 100, 250, 200, 50, "Jogar", VERDE, (100, 255, 100), fonte_pequena),
            "instrucoes": Botao(LARGURA // 2 - 100, 320, 200, 50, "Instruções", AMARELO, (255, 255, 100),
                                fonte_pequena),
            "sair": Botao(LARGURA // 2 - 100, 390, 200, 50, "Sair", VERMELHO, (255, 100, 100), fonte_pequena),
            "voltar": Botao(LARGURA // 2 - 100, 450, 200, 50, "Voltar", CINZA, (200, 200, 200), fonte_pequena),
            "menu_principal": Botao(LARGURA // 2 - 100, 400, 200, 50, "Menu Principal", AZUL_CLARO, (150, 150, 255),
                                    fonte_pequena)
        }

    def processar_eventos(self, evento, mouse_pos, sons):
        """Processa eventos do jogo"""
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if self.estado_jogo == MENU:
                if self.botoes["jogar"].verificar_clique(mouse_pos):
                    if sons["clique"]:
                        sons["clique"].play()
                    self.estado_jogo = JOGANDO
                elif self.botoes["instrucoes"].verificar_clique(mouse_pos):
                    if sons["clique"]:
                        sons["clique"].play()
                    self.estado_jogo = INSTRUCOES
                elif self.botoes["sair"].verificar_clique(mouse_pos):
                    if sons["clique"]:
                        sons["clique"].play()
                    return False  # Sair do jogo

            elif self.estado_jogo == INSTRUCOES:
                if self.botoes["voltar"].verificar_clique(mouse_pos):
                    if sons["clique"]:
                        sons["clique"].play()
                    self.estado_jogo = MENU

            elif self.estado_jogo == GAME_OVER:
                if self.botoes["menu_principal"].verificar_clique(mouse_pos):
                    if sons["clique"]:
                        sons["clique"].play()
                    self.estado_jogo = MENU
                    self.inicializar_jogo()
        return True  # Continuar jogando

    def atualizar(self, mouse_pos, sons):
        """Atualiza o estado do jogo"""
        hover_detectado = False

        if self.estado_jogo == MENU:
            for botao in [self.botoes["jogar"], self.botoes["instrucoes"], self.botoes["sair"]]:
                if botao.verificar_hover(mouse_pos):
                    hover_detectado = True
        elif self.estado_jogo == INSTRUCOES:
            if self.botoes["voltar"].verificar_hover(mouse_pos):
                hover_detectado = True
        elif self.estado_jogo == GAME_OVER:
            if self.botoes["menu_principal"].verificar_hover(mouse_pos):
                hover_detectado = True

        # Tocar som de mouse over
        if hover_detectado and not self.mouse_sobre_botao and sons["mouseover"]:
            sons["mouseover"].play()
        self.mouse_sobre_botao = hover_detectado

        # Atualizar o jogo se estiver jogando
        if self.estado_jogo == JOGANDO:
            # Atualizar apenas o jogador (movimentação)
            self.jogador.update()

            # Atualizar inimigos (apenas movimento)
            for inimigo in self.inimigos:
                inimigo.update_movimento()

            # Atualizar itens (apenas animação)
            for item in self.itens:
                item.update_animacao()

            # Verificar colisões com itens (apenas jogador)
            colisoes_itens = pygame.sprite.spritecollide(self.jogador, self.itens, True)
            for _ in colisoes_itens:
                self.jogador.pontos += 1
                if sons["coletar"]:
                    sons["coletar"].play()
                # Criar novo item
                novo_item = Item(self.assets["queijo"])
                self.todos_sprites.add(novo_item)
                self.itens.add(novo_item)

            # Verificar colisões com inimigos
            if pygame.sprite.spritecollide(self.jogador, self.inimigos, False):
                if sons["gameover"]:
                    sons["gameover"].play()
                self.estado_jogo = GAME_OVER

    def renderizar(self, tela, fontes):
        """Renderiza o jogo na tela"""
        if self.estado_jogo == JOGANDO:
            tela.blit(self.assets["fundo"], (0, 0))
        else:
            tela.fill((50, 50, 100))

        if self.estado_jogo == MENU:
            self._renderizar_menu(tela, fontes)
        elif self.estado_jogo == JOGANDO:
            self._renderizar_jogo(tela, fontes)
        elif self.estado_jogo == GAME_OVER:
            self._renderizar_game_over(tela, fontes)
        elif self.estado_jogo == INSTRUCOES:
            self._renderizar_instrucoes(tela, fontes)

    def _renderizar_menu(self, tela, fontes):
        """Renderiza a tela de menu"""
        titulo = fontes["grande"].render("Rato vs Gatos", True, BRANCO)
        tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 100))

        subtitulo = fontes["media"].render("Quantos queijos consegue coletar?", True, AMARELO)
        tela.blit(subtitulo, (LARGURA // 2 - subtitulo.get_width() // 2, 170))

        # Desenhar botões
        self.botoes["jogar"].desenhar(tela)
        self.botoes["instrucoes"].desenhar(tela)
        self.botoes["sair"].desenhar(tela)

        # Miniaturas das imagens
        tela.blit(pygame.transform.scale(self.assets["rato"], (60, 60)), (150, 250))
        tela.blit(pygame.transform.scale(self.assets["queijo"], (50, 50)), (150, 330))
        tela.blit(pygame.transform.scale(self.assets["gato"], (60, 60)), (150, 400))

    def _renderizar_jogo(self, tela, fontes):
        """Renderiza o jogo em si"""
        self.todos_sprites.draw(tela)

        # Criar superfície semi-transparente com bordas arredondadas
        largura_texto = fontes["pequena"].size(f"Queijos: {self.jogador.pontos}")[0] + 20
        superficie = pygame.Surface((largura_texto, 40), pygame.SRCALPHA)

        # Desenhar fundo arredondado semi-transparente
        pygame.draw.rect(superficie, (0, 0, 0, 180), (0, 0, largura_texto, 40), border_radius=10)
        pygame.draw.rect(superficie, (255, 255, 255, 100), (0, 0, largura_texto, 40), 2, border_radius=10)

        # Aplicar a superfície na tela
        tela.blit(superficie, (5, 5))

        # Desenhar o texto
        texto_pontos = fontes["pequena"].render(f"Queijos: {self.jogador.pontos}", True, BRANCO)
        tela.blit(texto_pontos, (15, 15))

    def _renderizar_game_over(self, tela, fontes):
        """Renderiza a tela de game over"""
        texto_game_over = fontes["grande"].render("GAME OVER", True, VERMELHO)
        tela.blit(texto_game_over, (LARGURA // 2 - texto_game_over.get_width() // 2, 150))

        texto_pontuacao = fontes["media"].render(f"Queijos Coletados: {self.jogador.pontos}", True, AMARELO)
        tela.blit(texto_pontuacao, (LARGURA // 2 - texto_pontuacao.get_width() // 2, 250))

        texto_mensagem = fontes["pequena"].render("O gato te pegou, mané!", True, BRANCO)
        tela.blit(texto_mensagem, (LARGURA // 2 - texto_mensagem.get_width() // 2, 320))

        self.botoes["menu_principal"].desenhar(tela)

    def _renderizar_instrucoes(self, tela, fontes):
        """Renderiza a tela de instruções"""
        titulo = fontes["grande"].render("Instruções", True, BRANCO)
        tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 50))

        instrucoes = [
            "Use as teclas WASD ou setas para mover o rato",
            "Colete os queijos para ganhar pontos",
            "Evite os gatos ou será pego!",
            "Cada queijo coletado aparece outro",
            "Boa sorte!"
        ]

        for i, linha in enumerate(instrucoes):
            texto = fontes["pequena"].render(linha, True, BRANCO)
            tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 150 + i * 40))

        # Imagens ilustrativas
        tela.blit(self.assets["rato"], (LARGURA // 2 - 150, 350))
        tela.blit(self.assets["queijo"], (LARGURA // 2 - 50, 350))
        tela.blit(self.assets["gato"], (LARGURA // 2 + 50, 350))

        self.botoes["voltar"].desenhar(tela)