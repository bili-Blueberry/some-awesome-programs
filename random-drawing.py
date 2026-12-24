import pygame
import random
pygame.init()
screen = pygame.display.set_mode([random.randint(1, 1000), random.randint(1, 1000)])
pygame.display.set_caption("Click to draw")
keep_going = True
mousedown = False
while keep_going:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            keep_going = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousedown = True
        if event.type == pygame.MOUSEBUTTONUP:
            mousedown = False
    if mousedown:
        spot = pygame.mouse.get_pos()
        pygame.draw.circle(screen, (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)), spot, random.randint(0, 1000))
    pygame.display.update()
pygame.quit()