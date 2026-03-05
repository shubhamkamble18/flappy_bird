import pygame
import random
from src.constants import WIN_W, WIN_H, PIPE_W, PIPE_GAP, PIPE_SPEED, GROUND_H, PIPE_CAP

class Pipe:
    CAP_H = 26      # height of the pipe cap nub

    def __init__(self, pipe_img):
        # Scale pipe image to column width, very tall
        self.body_img = pygame.transform.smoothscale(pipe_img, (PIPE_W, WIN_H + 100))
        self.x        = float(WIN_W + 50)

        # Random gap position — keep gap within safe vertical range
        min_top = 70
        max_top = WIN_H - GROUND_H - PIPE_GAP - 70
        self.top_h  = random.randint(min_top, max_top)
        self.bot_y  = self.top_h + PIPE_GAP
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED

    def off_screen(self):
        return self.x + PIPE_W < 0

    # rects for collision ─────────────────────────────────────────────────────
    @property
    def top_rect(self):
        return pygame.Rect(int(self.x) + 3, 0, PIPE_W - 6, self.top_h)

    @property
    def bot_rect(self):
        return pygame.Rect(int(self.x) + 3, self.bot_y, PIPE_W - 6,
                           WIN_H - self.bot_y)

    # draw ────────────────────────────────────────────────────────────────────
    def draw(self, surf):
        ix = int(self.x)

        # ── bottom pipe ──────────────────────────────────────────────────────
        bot_h = WIN_H - self.bot_y
        bot_src = pygame.Rect(0, 0, PIPE_W, bot_h)
        surf.blit(self.body_img, (ix, self.bot_y), bot_src)
        # cap
        pygame.draw.rect(surf, PIPE_CAP,
                         (ix - 3, self.bot_y, PIPE_W + 6, self.CAP_H),
                         border_radius=4)
        pygame.draw.rect(surf, (40, 130, 40),
                         (ix - 3, self.bot_y, PIPE_W + 6, self.CAP_H),
                         2, border_radius=4)

        # ── top pipe (flipped vertically) ─────────────────────────────────────
        top_src_surf = pygame.transform.flip(self.body_img, False, True)
        top_src_rect = pygame.Rect(0, 0, PIPE_W, self.top_h)
        # blit from bottom of flipped image
        offset_y = (WIN_H + 100) - self.top_h
        surf.blit(top_src_surf, (ix, 0),
                  pygame.Rect(0, offset_y, PIPE_W, self.top_h))
        # cap
        cap_y = self.top_h - self.CAP_H
        pygame.draw.rect(surf, PIPE_CAP,
                         (ix - 3, cap_y, PIPE_W + 6, self.CAP_H),
                         border_radius=4)
        pygame.draw.rect(surf, (40, 130, 40),
                         (ix - 3, cap_y, PIPE_W + 6, self.CAP_H),
                         2, border_radius=4)
