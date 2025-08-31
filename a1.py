import pygame

pygame.init()
wid, hei = 500, 500

dispsurf = pygame.display.set_mode(( wid, hei))
pygame.display.set_caption("My first game screen")

bgcolor = (58, 58, 58)

image = pygame.transform.scale(
    pygame.image.load("cow.png").convert_alpha(), (300, 300))
imagerect = image.get_rect(center=(wid//2,
                                   hei//2-20))

def show():
    clock = pygame.time.Clock
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    
        dispsurf.fill(bgcolor)
        dispsurf.blit(image, imagerect)

        pygame.display.flip()
    clock.tick(30)

    pygame.quit()

if __name__ == "__main__":
    show()