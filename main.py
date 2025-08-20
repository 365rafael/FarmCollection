import pygame
import random
import sys
import os

# Inicialização do Pygame
pygame.init()
pygame.mixer.init()  # Inicializar o sistema de áudio

# Configurações da tela
LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Rato vs Gatos - Colete os Queijos!")

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 0, 255)
AMARELO = (255, 255, 0)
CINZA = (150, 150, 150)
AZUL_CLARO = (100, 100, 255)

# Relógio para controlar FPS
clock = pygame.time.Clock()
FPS = 60

# Estados do jogo
MENU = 0
JOGANDO = 1
GAME_OVER = 2
INSTRUCOES = 3
estado_jogo = MENU

# Fonte para texto
fonte_pequena = pygame.font.SysFont(None, 36)
fonte_media = pygame.font.SysFont(None, 48)
fonte_grande = pygame.font.SysFont(None, 72)


# Carregar imagens
def carregar_imagem(nome, tamanho=None):
    try:
        # Tenta carregar a imagem
        imagem = pygame.image.load(nome).convert_alpha()
        if tamanho:
            imagem = pygame.transform.scale(imagem, tamanho)
        return imagem
    except:
        # Se não encontrar a imagem, cria uma placeholder
        print(f"Imagem {nome} não encontrada. Criando placeholder.")
        superficie = pygame.Surface(tamanho if tamanho else (30, 30))
        superficie.fill(VERMELHO if "gato" in nome else (AMARELO if "queijo" in nome else AZUL))
        return superficie


# Carregar sons
def carregar_som(nome):
    try:
        # Tenta carregar o som
        som = pygame.mixer.Sound(nome)
        return som
    except:
        # Se não encontrar o arquivo, retorna None
        print(f"Som {nome} não encontrado.")
        return None


# Carregar imagens
imagem_rato = carregar_imagem("assets/rato.png", (30, 30))
imagem_queijo = carregar_imagem("assets/queijo.png", (20, 20))
imagem_gato = carregar_imagem("assets/gato.png", (40, 40))
imagem_fundo = carregar_imagem("assets/fundo.png", (LARGURA, ALTURA))

# Carregar sons
som_coletar = carregar_som("assets/coletar.wav")
som_gameover = carregar_som("assets/gameover.wav")
som_mouseover = carregar_som("assets/mouseover.wav")
som_clique = carregar_som("assets/clique.wav")

# Configurar música de fundo
try:
    pygame.mixer.music.load("musica_fundo.mp3")
    musica_carregada = True
except:
    print("Música de fundo não encontrada.")
    musica_carregada = False

# Variável para controlar se o mouse já estava sobre um botão
mouse_sobre_botao = False


# Classe do Jogador
class Jogador(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = imagem_rato
        self.rect = self.image.get_rect()
        self.rect.center = (LARGURA // 2, ALTURA // 2)
        self.velocidade = 5
        self.pontos = 0
        self.direcao = "direita"  # Para possível animação

    def update(self):
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            self.rect.x -= self.velocidade
            self.direcao = "esquerda"
            # Poderia adicionar rotação da imagem aqui
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            self.rect.x += self.velocidade
            self.direcao = "direita"
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            self.rect.y -= self.velocidade
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            self.rect.y += self.velocidade

        # Manter o jogador dentro da tela
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LARGURA:
            self.rect.right = LARGURA
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > ALTURA:
            self.rect.bottom = ALTURA


# Classe dos Itens para coletar
class Item(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = imagem_queijo
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, LARGURA - self.rect.width)
        self.rect.y = random.randint(0, ALTURA - self.rect.height)
        self.rotacao = 0

    def update(self):
        # Animação de rotação leve do queijo
        self.rotacao = (self.rotacao + 1) % 360
        self.image = pygame.transform.rotate(imagem_queijo, self.rotacao / 10)
        self.rect = self.image.get_rect(center=self.rect.center)


# Classe dos Inimigos
class Inimigo(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = imagem_gato
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, LARGURA - self.rect.width)
        self.rect.y = random.randint(0, ALTURA - self.rect.height)
        self.velocidade_x = random.choice([-3, -2, -1, 1, 2, 3])
        self.velocidade_y = random.choice([-3, -2, -1, 1, 2, 3])
        self.direcao = "direita" if self.velocidade_x > 0 else "esquerda"

    def update(self):
        self.rect.x += self.velocidade_x
        self.rect.y += self.velocidade_y

        # Atualizar direção com base no movimento
        if self.velocidade_x > 0:
            self.direcao = "direita"
        elif self.velocidade_x < 0:
            self.direcao = "esquerda"

        # Virar a imagem conforme a direção
        if self.direcao == "esquerda":
            self.image = pygame.transform.flip(imagem_gato, True, False)
        else:
            self.image = imagem_gato

        # Rebater nas bordas
        if self.rect.left < 0 or self.rect.right > LARGURA:
            self.velocidade_x *= -1
        if self.rect.top < 0 or self.rect.bottom > ALTURA:
            self.velocidade_y *= -1


# Classe Botão para o menu
class Botao:
    def __init__(self, x, y, largura, altura, texto, cor_normal, cor_hover):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.cor_normal = cor_normal
        self.cor_hover = cor_hover
        self.cor_atual = cor_normal
        self.fonte = fonte_pequena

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


# Função para inicializar o jogo
def inicializar_jogo():
    global todos_sprites, itens, inimigos, jogador

    # Grupos de sprites
    todos_sprites = pygame.sprite.Group()
    itens = pygame.sprite.Group()
    inimigos = pygame.sprite.Group()

    # Criar jogador
    jogador = Jogador()
    todos_sprites.add(jogador)

    # Criar itens
    for i in range(10):
        item = Item()
        todos_sprites.add(item)
        itens.add(item)

    # Criar inimigos
    for i in range(5):
        inimigo = Inimigo()
        todos_sprites.add(inimigo)
        inimigos.add(inimigo)


# Criar botões do menu
botao_jogar = Botao(LARGURA // 2 - 100, 250, 200, 50, "Jogar", VERDE, (100, 255, 100))
botao_instrucoes = Botao(LARGURA // 2 - 100, 320, 200, 50, "Instruções", AMARELO, (255, 255, 100))
botao_sair = Botao(LARGURA // 2 - 100, 390, 200, 50, "Sair", VERMELHO, (255, 100, 100))
botao_voltar = Botao(LARGURA // 2 - 100, 450, 200, 50, "Voltar", CINZA, (200, 200, 200))
botao_menu_principal = Botao(LARGURA // 2 - 100, 400, 200, 50, "Menu Principal", AZUL_CLARO, (150, 150, 255))

# Inicializar o jogo
inicializar_jogo()

# Iniciar música de fundo
if musica_carregada:
    pygame.mixer.music.play(-1)  # -1 significa loop infinito
    pygame.mixer.music.set_volume(0.5)  # Volume da música (0.0 a 1.0)

# Ajustar volume dos efeitos sonoros
if som_coletar:
    som_coletar.set_volume(0.7)
if som_gameover:
    som_gameover.set_volume(0.7)
if som_mouseover:
    som_mouseover.set_volume(0.5)
if som_clique:
    som_clique.set_volume(0.6)

# Loop principal do jogo
rodando = True
while rodando:
    # Manter o loop rodando na velocidade correta
    clock.tick(FPS)

    # Obter a posição do mouse
    mouse_pos = pygame.mouse.get_pos()

    # Processar eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if estado_jogo == MENU:
                if botao_jogar.verificar_clique(mouse_pos):
                    if som_clique:
                        som_clique.play()
                    estado_jogo = JOGANDO
                elif botao_instrucoes.verificar_clique(mouse_pos):
                    if som_clique:
                        som_clique.play()
                    estado_jogo = INSTRUCOES
                elif botao_sair.verificar_clique(mouse_pos):
                    if som_clique:
                        som_clique.play()
                    rodando = False

            elif estado_jogo == INSTRUCOES:
                if botao_voltar.verificar_clique(mouse_pos):
                    if som_clique:
                        som_clique.play()
                    estado_jogo = MENU

            elif estado_jogo == GAME_OVER:
                if botao_menu_principal.verificar_clique(mouse_pos):
                    if som_clique:
                        som_clique.play()
                    estado_jogo = MENU
                    inicializar_jogo()

    # Verificar hover sobre botões e tocar som
    hover_detectado = False
    if estado_jogo == MENU:
        if botao_jogar.verificar_hover(mouse_pos):
            hover_detectado = True
        if botao_instrucoes.verificar_hover(mouse_pos):
            hover_detectado = True
        if botao_sair.verificar_hover(mouse_pos):
            hover_detectado = True
    elif estado_jogo == INSTRUCOES:
        if botao_voltar.verificar_hover(mouse_pos):
            hover_detectado = True
    elif estado_jogo == GAME_OVER:
        if botao_menu_principal.verificar_hover(mouse_pos):
            hover_detectado = True

    # Tocar som de mouse over apenas uma vez quando o mouse entra no botão
    if hover_detectado and not mouse_sobre_botao and som_mouseover:
        som_mouseover.play()
    mouse_sobre_botao = hover_detectado

    # Atualizar o jogo se estiver jogando
    if estado_jogo == JOGANDO:
        todos_sprites.update()

        # Verificar colisões - jogador e itens
        colisoes_itens = pygame.sprite.spritecollide(jogador, itens, True)
        for colisao in colisoes_itens:
            jogador.pontos += 1
            # Tocar som de coleta
            if som_coletar:
                som_coletar.play()
            # Criar novo item
            novo_item = Item()
            todos_sprites.add(novo_item)
            itens.add(novo_item)

        # Verificar colisões - jogador e inimigos
        colisoes_inimigos = pygame.sprite.spritecollide(jogador, inimigos, False)
        if colisoes_inimigos:
            # Tocar som de game over
            if som_gameover:
                som_gameover.play()
            # Fim de jogo
            estado_jogo = GAME_OVER
            # Parar música de fundo
            if musica_carregada:
                pygame.mixer.music.stop()

    # Renderizar (desenhar)
    if estado_jogo == JOGANDO:
        # Desenhar fundo primeiro
        tela.blit(imagem_fundo, (0, 0))
    else:
        tela.fill((50, 50, 100))  # Fundo azul escuro para menus

    if estado_jogo == MENU:
        # Desenhar título
        titulo = fonte_grande.render("Rato vs Gatos", True, BRANCO)
        tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 100))

        subtitulo = fonte_media.render("Colete os Queijos!", True, AMARELO)
        tela.blit(subtitulo, (LARGURA // 2 - subtitulo.get_width() // 2, 170))

        # Desenhar botões
        botao_jogar.desenhar(tela)
        botao_instrucoes.desenhar(tela)
        botao_sair.desenhar(tela)

        # Desenhar miniaturas das imagens
        tela.blit(pygame.transform.scale(imagem_rato, (60, 60)), (150, 250))
        tela.blit(pygame.transform.scale(imagem_queijo, (50, 50)), (150, 330))
        tela.blit(pygame.transform.scale(imagem_gato, (60, 60)), (150, 400))

    elif estado_jogo == JOGANDO:
        # Desenhar o jogo (sprites já foram desenhados acima)
        todos_sprites.draw(tela)

        # Desenhar pontuação
        texto_pontos = fonte_pequena.render(f"Queijos: {jogador.pontos}", True, BRANCO)
        tela.blit(texto_pontos, (10, 10))

    elif estado_jogo == GAME_OVER:
        # Tela de game over
        texto_game_over = fonte_grande.render("GAME OVER", True, VERMELHO)
        tela.blit(texto_game_over, (LARGURA // 2 - texto_game_over.get_width() // 2, 150))

        texto_pontuacao_final = fonte_media.render(f"Queijos Coletados: {jogador.pontos}", True, AMARELO)
        tela.blit(texto_pontuacao_final, (LARGURA // 2 - texto_pontuacao_final.get_width() // 2, 250))

        texto_mensagem = fonte_pequena.render("O gato te pegou!", True, BRANCO)
        tela.blit(texto_mensagem, (LARGURA // 2 - texto_mensagem.get_width() // 2, 320))

        botao_menu_principal.desenhar(tela)

    elif estado_jogo == INSTRUCOES:
        # Tela de instruções
        titulo = fonte_grande.render("Instruções", True, BRANCO)
        tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 50))

        instrucoes = [
            "Use as teclas WASD ou setas para mover o rato",
            "Colete os queijos para ganhar pontos",
            "Evite os gatos ou será pego!",
            "Cada queijo coletado aparece outro",
            "Boa sorte!"
        ]

        for i, linha in enumerate(instrucoes):
            texto = fonte_pequena.render(linha, True, BRANCO)
            tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 150 + i * 40))

        # Desenhar imagens ilustrativas
        tela.blit(imagem_rato, (LARGURA // 2 - 150, 350))
        tela.blit(imagem_queijo, (LARGURA // 2 - 50, 350))
        tela.blit(imagem_gato, (LARGURA // 2 + 50, 350))

        botao_voltar.desenhar(tela)

    # Atualizar a tela
    pygame.display.flip()

pygame.quit()
sys.exit()