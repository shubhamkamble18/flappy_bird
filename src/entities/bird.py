import pygame
from src.constants import WIN_W, WIN_H, BIRD_W, BIRD_H, JUMP_FORCE, GRAVITY

class Bird:
    X = WIN_W // 5          # fixed horizontal position

    def __init__(self, raw_img):
        self.img   = pygame.transform.smoothscale(raw_img, (BIRD_W, BIRD_H))
        self.y     = float(WIN_H // 2 - 30)
        self.vel   = 0.0
        self.angle = 0.0

    # physics ──────────────────────────────────────────────────────────────────
    def flap(self):
        self.vel = JUMP_FORCE

    def update(self):
        self.vel   = min(self.vel + GRAVITY, 12)
        self.y    += self.vel
        tgt        = max(-28, min(80, -self.vel * 4.5))
        self.angle += (tgt - self.angle) * 0.20

    # collision rect (shrunken for fairness) ──────────────────────────────────
    @property
    def rect(self):
        return pygame.Rect(self.X + 6, int(self.y) + 4,
                           BIRD_W - 12, BIRD_H - 8)

    @property
    def bottom(self):
        return int(self.y) + BIRD_H

    # draw ────────────────────────────────────────────────────────────────────
    def draw(self, surf):
        rot = pygame.transform.rotate(self.img, self.angle)
        cx  = self.X + BIRD_W // 2
        cy  = int(self.y) + BIRD_H // 2
        surf.blit(rot, rot.get_rect(center=(cx, cy)))
