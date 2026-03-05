import pygame
from src.constants import WIN_W

def make_gradient(w, h, top, bot):
    surf = pygame.Surface((w, h))
    for y in range(h):
        t = y / h
        c = (int(top[0] + (bot[0]-top[0])*t),
             int(top[1] + (bot[1]-top[1])*t),
             int(top[2] + (bot[2]-top[2])*t))
        pygame.draw.line(surf, c, (0, y), (w, y))
    return surf

def draw_panel(surf, rect, colour, radius=14):
    s = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
    pygame.draw.rect(s, colour, s.get_rect(), border_radius=radius)
    surf.blit(s, rect.topleft)

def draw_text(surf, text, font, colour, cx, cy, shadow_col=(0, 0, 0)):
    if shadow_col:
        shad = font.render(text, True, shadow_col)
        sr   = shad.get_rect(center=(cx+2, cy+2))
        surf.blit(shad, sr)
    img = font.render(text, True, colour)
    surf.blit(img, img.get_rect(center=(cx, cy)))

def draw_score(surf, score, num_imgs, cy):
    digits  = [int(d) for d in str(score)]
    total_w = sum(num_imgs[d].get_width() for d in digits) + 3*(len(digits)-1)
    x       = (WIN_W - total_w) // 2
    for d in digits:
        img = num_imgs[d]
        surf.blit(img, (x, cy - img.get_height()//2))
        x  += img.get_width() + 3
