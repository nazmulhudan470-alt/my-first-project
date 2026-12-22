"""Play a video as ASCII art.

Usage:
    python ascii_video.py myvideo.mp4            (white)
    python ascii_video.py myvideo.mp4 --color    (original colours)
Press Esc to quit.
"""
import sys

import cv2
import pygame

CHARS = " .:-=+*#%@"
COLS = 120

args = [a for a in sys.argv[1:] if a != "--color"]
color = "--color" in sys.argv
if not args:
    sys.exit("Usage: python ascii_video.py myvideo.mp4 [--color]")

cap = cv2.VideoCapture(args[0])
ok, frame = cap.read()
if not ok:
    sys.exit("Cannot open video: " + args[0])

pygame.init()
font = pygame.font.SysFont("Courier New", 10, bold=True)
cell_w, cell_h = font.size("A")[0], font.get_linesize()
h, w = frame.shape[:2]
rows = max(1, int(COLS * h / w * cell_w / cell_h))
screen = pygame.display.set_mode((COLS * cell_w, rows * cell_h))
pygame.display.set_caption("ASCII Video")
clock = pygame.time.Clock()
fps = cap.get(cv2.CAP_PROP_FPS) or 30
cache = {}

running = True
while running and ok:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
        ):
            running = False

    small = cv2.resize(frame, (COLS, rows), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    screen.fill((0, 0, 0))
    for y in range(rows):
        for x in range(COLS):
            char = CHARS[int(gray[y, x]) * (len(CHARS) - 1) // 255]
            if char == " ":
                continue
            if color:
                b, g, r = (int(v) for v in small[y, x])
                text = font.render(char, True, (r, g, b))
            else:
                if char not in cache:
                    cache[char] = font.render(char, True, (255, 255, 255))
                text = cache[char]
            screen.blit(text, (x * cell_w, y * cell_h))
    pygame.display.flip()
    clock.tick(fps)
    ok, frame = cap.read()

cap.release()
pygame.quit()
