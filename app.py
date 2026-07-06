import pygame
import cv2

from eye_tracker import EyeTracker

pygame.init()

WIDTH = 1200
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("GazeOS v0.2")

clock = pygame.time.Clock()

tracker = EyeTracker()

font = pygame.font.SysFont("Segoe UI", 30)

cards = [
    ("HOME", 90),
    ("FILES", 340),
    ("MUSIC", 590),
    ("SETTINGS", 840),
]

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    frame = tracker.update()

    screen.fill((18,22,35))

    title = pygame.font.SysFont("Segoe UI",50).render(
        "GAZE OS",
        True,
        (255,255,255)
    )

    screen.blit(title,(470,40))

    for text,x in cards:

        pygame.draw.rect(
            screen,
            (70,70,95),
            (x,170,180,120),
            border_radius=18
        )

        txt = font.render(text,True,(255,255,255))

        screen.blit(txt,(x+35,215))

    if frame is not None:

        frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

        frame = cv2.resize(frame,(320,240))

        surf = pygame.image.frombuffer(
            frame.tobytes(),
            frame.shape[1::-1],
            "RGB"
        )

        screen.blit(surf,(20,430))

    pygame.display.flip()

tracker.release()

pygame.quit()