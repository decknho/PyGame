import pygame
import random
import sys

pygame.init()
pygame.mixer.init()

# Tela
LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Space Survival")

clock = pygame.time.Clock()

fonte = pygame.font.SysFont("arial", 36)
fonte_grande = pygame.font.SysFont("arial", 64)

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 120)
VERMELHO = (255, 70, 70)

pygame.mixer.music.load("aud/musica.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

som_clique = pygame.mixer.Sound("aud/clique.wav")
som_explosao = pygame.mixer.Sound("aud/explosao.wav")
som_whoosh = pygame.mixer.Sound("aud/whoosh.wav")
som_win = pygame.mixer.Sound("aud/win.wav")

engine_sound = pygame.mixer.Sound("aud/engine.mp3")
engine_sound.set_volume(0.2)
engine_sound.play(-1)

imagem_nave = pygame.image.load("images/nave.png").convert_alpha()
imagem_nave = pygame.transform.scale(imagem_nave, (70, 70))

# Meteoros aleatórios
meteor_imgs = [

    pygame.image.load("images/Meteors_001.png").convert_alpha(),
    pygame.image.load("images/Meteors_002.png").convert_alpha(),
    pygame.image.load("images/Meteors_003.png").convert_alpha(),
    pygame.image.load("images/Meteors_004.png").convert_alpha()

]

meteor_imgs = [
    pygame.transform.scale(img, (60, 60))
    for img in meteor_imgs
]
estrelas = []

for i in range(120):

    estrelas.append([

        random.randint(0, LARGURA),
        random.randint(0, ALTURA),
        random.randint(1, 3),
        random.randint(1, 4)

    ])
jogador = pygame.Rect(370, 500, 70, 70)

velocidade_jogador = 7

inimigos = []

SPAWN_METEORO = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_METEORO, 700)

estado = "menu"

tempo_inicio = 0
TEMPO_VITORIA = 30


def desenhar_texto(texto, fonte, cor, x, y):

    render = fonte.render(texto, True, cor)
    rect = render.get_rect(center=(x, y))

    tela.blit(render, rect)


def criar_meteoro():

    x = random.randint(0, LARGURA - 60)

    rect = pygame.Rect(x, -60, 60, 60)

    imagem = random.choice(meteor_imgs)

    velocidade = random.randint(4, 8)

    inimigos.append({

        "rect": rect,
        "img": imagem,
        "vel": velocidade

    })


def resetar_jogo():

    global estado
    global tempo_inicio
    global inimigos

    jogador.x = 370
    jogador.y = 500

    inimigos.clear()

    tempo_inicio = pygame.time.get_ticks()

    estado = "jogando"


def desenhar_fundo():

    tela.fill(PRETO)

    for estrela in estrelas:

        estrela[1] += estrela[3]

        if estrela[1] > ALTURA:

            estrela[0] = random.randint(0, LARGURA)
            estrela[1] = 0

        pygame.draw.circle(

            tela,
            BRANCO,
            (estrela[0], estrela[1]),
            estrela[2]

        )

rodando = True

while rodando:

    clock.tick(60)

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        # MENU
        if estado == "menu":

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_SPACE:

                    som_clique.play()

                    resetar_jogo()

        # JOGANDO
        if estado == "jogando":

            if evento.type == SPAWN_METEORO:

                criar_meteoro()

        # RESTART
        if estado == "game_over" or estado == "vitoria":

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_r:

                    som_clique.play()

                    resetar_jogo()

    desenhar_fundo()

    if estado == "menu":

        desenhar_texto(

            "SPACE SURVIVAL",
            fonte_grande,
            VERDE,
            LARGURA // 2,
            200

        )

        desenhar_texto(

            "Desvie dos meteoros",
            fonte,
            BRANCO,
            LARGURA // 2,
            300

        )

        # Texto piscando
        if pygame.time.get_ticks() % 1000 < 500:

            desenhar_texto(

                "Pressione ESPAÇO",
                fonte,
                VERDE,
                LARGURA // 2,
                400

            )

        desenhar_texto(

            "Controle sua nave com WASD ou setas",
            fonte,
            BRANCO,
            LARGURA // 2,
            550

        )

        pygame.display.update()

        continue

    if estado == "jogando":

        tempo_atual = (
            pygame.time.get_ticks() - tempo_inicio
        ) // 1000

        # Movimento
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            jogador.x -= velocidade_jogador

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            jogador.x += velocidade_jogador

        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            jogador.y -= velocidade_jogador

        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            jogador.y += velocidade_jogador

        # Limites
        if jogador.x < 0:
            jogador.x = 0

        if jogador.x > LARGURA - jogador.width:
            jogador.x = LARGURA - jogador.width

        if jogador.y < 0:
            jogador.y = 0

        if jogador.y > ALTURA - jogador.height:
            jogador.y = ALTURA - jogador.height

        # Dificuldade progressiva
        aumento_dificuldade = tempo_atual // 5

        # Meteoros
        for meteoro in inimigos:

            meteoro["rect"].y += (
                meteoro["vel"] + aumento_dificuldade
            )

            # Colisão
            if jogador.colliderect(meteoro["rect"]):

                som_explosao.play()

                estado = "game_over"

            # Whoosh aleatório
            if meteoro["rect"].y == 300:

                if random.randint(1, 5) == 1:
                    som_whoosh.play()

        # Remove meteoros
        inimigos = [

            m for m in inimigos
            if m["rect"].y < ALTURA + 100

        ]

        # Vitória
        if tempo_atual >= TEMPO_VITORIA:

            som_win.play()

            estado = "vitoria"

        # Nave
        tela.blit(

            imagem_nave,
            (jogador.x, jogador.y)

        )

        # Meteoros
        for meteoro in inimigos:

            tela.blit(

                meteoro["img"],
                (meteoro["rect"].x, meteoro["rect"].y)

            )

        # HUD
        desenhar_texto(

            f"Tempo: {tempo_atual}s",
            fonte,
            BRANCO,
            120,
            40

        )

        desenhar_texto(

            f"Pontos: {tempo_atual * 10}",
            fonte,
            VERDE,
            650,
            40

        )

    if estado == "game_over":

        desenhar_texto(

            "GAME OVER",
            fonte_grande,
            VERMELHO,
            LARGURA // 2,
            250

        )

        desenhar_texto(

            "Pressione R para reiniciar",
            fonte,
            BRANCO,
            LARGURA // 2,
            350

        )

    if estado == "vitoria":

        desenhar_texto(

            "VOCÊ VENCEU!",
            fonte_grande,
            VERDE,
            LARGURA // 2,
            250

        )

        desenhar_texto(

            "Você sobreviveu!",
            fonte,
            BRANCO,
            LARGURA // 2,
            330

        )

        desenhar_texto(

            "Pressione R para jogar novamente",
            fonte,
            BRANCO,
            LARGURA // 2,
            400

        )

    pygame.display.update()

pygame.quit()
sys.exit()