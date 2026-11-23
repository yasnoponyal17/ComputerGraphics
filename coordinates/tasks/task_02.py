import sys
import pygame
from pygame.locals import QUIT


def main():
    pygame.init()
    screen = pygame.display.set_mode((700, 500))
    pygame.display.set_caption("Задача 2: Графические примитивы")
    font = pygame.font.SysFont("Arial", 22)
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((250, 250, 250))

        # Окружность
        pygame.draw.circle(screen, (220, 40, 40), (180, 220), 85, width=4)

        # Линии
        pygame.draw.line(screen, (0, 140, 60), (320, 120), (600, 180), width=4)
        pygame.draw.line(screen, (20, 80, 200), (320, 320), (600, 240), width=3)

        # Текст разными цветами
        screen.blit(font.render("Окружность", True, (220, 40, 40)), (120, 320))
        screen.blit(font.render("Линии", True, (0, 140, 60)), (420, 110))
        screen.blit(font.render("Текст в Pygame", True, (130, 30, 180)), (360, 350))

        pygame.display.update()
        clock.tick(30)


if __name__ == "__main__":
    main()