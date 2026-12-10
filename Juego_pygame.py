import pygame
import random
pygame.init()

pygame.display.set_caption("Juego Pygame")
ventana = pygame.display.set_mode([700, 700])

#Colores
blue = (0, 0, 255)
red = (255, 0, 0)
green = (0, 255, 0)
fucsia = (255, 0, 255)
yellow = (255, 255, 0)

#Jugador
player_width = 20
player_height = 20
apple_width = 40
apple_height = 40
jugador = pygame.Rect(0, 0, player_width, player_height)
jugador2 = pygame.Rect(680, 680, player_width, player_height)
apple = pygame.Rect(350, 350, apple_width, apple_height)

#Velocidad
Velocidad1 = 1
Velocidad2 = 1

#Imagen de la manzana
apple_image = pygame.image.load("Manzana_pygame.png")
#Dimensiones de la imagen
apple_image = pygame.transform.scale(apple_image, (apple_width, apple_height))

clock = pygame.time.Clock()

#Score
score = 0
score2 = 0
font = pygame.font.Font(None, 24)
ganador = ""

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

#Jugador 1 movimiento
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        jugador.x = max(jugador.x - Velocidad1, 0)
    if keys[pygame.K_RIGHT]:
        jugador.x = min(jugador.x + Velocidad1, 680)
    if keys[pygame.K_UP]:
        jugador.y = max(jugador.y - Velocidad1, 0)
    if keys[pygame.K_DOWN]:
        jugador.y = min(jugador.y + Velocidad1, 680 )
#Jugador 2 movimiento
    if keys[pygame.K_a]:
        jugador2.x = max(jugador2.x - Velocidad2, 0)
    if keys[pygame.K_d]:
        jugador2.x = min(jugador2.x + Velocidad2, 680)
    if keys[pygame.K_w]:
        jugador2.y = max(jugador2.y - Velocidad2, 0)
    if keys[pygame.K_s]:  
        jugador2.y = min(jugador2.y + Velocidad2, 680)

#Manzanas
    if jugador.colliderect(apple):
        apple.x = random.randint(0, 660)
        apple.y = random.randint(0, 660)
        score += 1
        Velocidad1 += 5
        Velocidad2 += 5
    if jugador2.colliderect(apple):
        apple.x = random.randint(0, 660)
        apple.y = random.randint(0, 660)
        score2 += 1
        Velocidad2 += 5
        Velocidad1 += 5

#Mensaje final
    if score >= 5:
        ganador = "Gana Jugador 1"
        running = False
    elif score2 >= 5:
        ganador = "Gana Jugador 2"
        running = False

    ventana.fill(blue)
    pygame.draw.rect(ventana, fucsia, jugador)
    pygame.draw.rect(ventana, green, jugador2)
    ventana.blit(apple_image, (apple.x, apple.y))
    score_text = font.render(f"JUGADOR 1: {score}", True, yellow)
    ventana.blit(score_text, (10, 10))
    score_text2 = font.render(f"JUGADOR 2: {score2}", True, yellow)
    ventana.blit(score_text2, (540, 10))
    fuente = pygame.font.Font(None, 48)
    texto_ganador = fuente.render(ganador, True, yellow)
    rect_texto = texto_ganador.get_rect(center=ventana.get_rect().center)
    ventana.blit(texto_ganador, rect_texto)
    pygame.display.update()
    clock.tick(60)

pygame.time.wait(3000)
pygame.quit()