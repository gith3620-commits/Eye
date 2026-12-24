import cv2
import pygame
import numpy as np
import sys

VIDEO_PATH = "eyes.mp4"

# ASCII characters
CHARS = " .,:-=+*#%@"

pygame.init()

WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ASCII BLINKING EYES")

font = pygame.font.SysFont("Courier New", 10, bold=True)

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("Cannot open video!")
    sys.exit()

clock = pygame.time.Clock()

COLS = 125
ROWS = 55

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ret, frame = cap.read()

    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    # Convert video to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Resize image
    small = cv2.resize(gray, (COLS, ROWS))

    screen.fill((0, 0, 5))

    for y in range(ROWS):
        for x in range(COLS):

            brightness = small[y, x]

            index = int(brightness / 256 * len(CHARS))
            index = min(index, len(CHARS) - 1)

            char = CHARS[index]

            if brightness > 130:
                color = (0, 220, 255)
            else:
                color = (0, 100, 160)

            text = font.render(char, True, color)

            screen.blit(text, (x * 8, y * 10))

    pygame.display.flip()
    clock.tick(30)

cap.release()
pygame.quit()
