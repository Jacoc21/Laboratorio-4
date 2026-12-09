import pygame
pygame.init()

pygame.display.set_caption("Juego Pygame")
ventana = pygame.display.set_mode([250, 250])

#Colores
blue = (0, 0, 255)
red = (255, 0, 0)
green = (0, 255, 0)
fucsia = (255, 0, 255)

#Jugador
jugador = player_width = 10
jugador = player_height = 10
jugador = pygame.Rect(0, 0, player_width, player_height)
jugador2 = pygame.Rect(240, 240,player_width, player_height)
apple = pygame.Rect(120, 120, player_width, player_height)

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

#Jugador 1 movimiento
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and jugador.x > 0:
        jugador.x -= 2
    if keys[pygame.K_RIGHT] and jugador.x < 240:
        jugador.x += 2
    if keys[pygame.K_UP] and jugador.y > 0:
        jugador.y -= 2
    if keys[pygame.K_DOWN] and jugador.y < 240:
        jugador.y += 2
#Jugador 2 movimiento
    if keys[pygame.K_a] and jugador2.x > 0:
        jugador2.x -= 2
    if keys[pygame.K_d] and jugador2.x < 240:
        jugador2.x += 2
    if keys[pygame.K_w] and jugador2.y > 0:
        jugador2.y -= 2
    if keys[pygame.K_s] and jugador2.y < 240:   
        jugador2.y += 2

#Manzanas
    if jugador.colliderect(apple):
        apple.x = random.randint(0, 240)
        apple.y = random.randint(0, 240)
    
    ventana.fill(blue)
    pygame.draw.rect(ventana, fucsia, jugador)
    pygame.draw.rect(ventana, green, jugador2)
    pygame.draw.circle(ventana, red, apple.center, player_width // 2)
    pygame.display.update()
    clock.tick(60)

pygame.quit()