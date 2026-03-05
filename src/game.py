import math
import random
import sys
import pygame
from pygame.locals import *

from src.constants import *
from src.utils import make_gradient, draw_panel, draw_text, draw_score
from src.entities.bird import Bird
from src.entities.pipe import Pipe

class Game:
    def __init__(self):
        pygame.init()
        self.screen  = pygame.display.set_mode((WIN_W, WIN_H))
        pygame.display.set_caption("Flappy Bird")
        self.clock   = pygame.time.Clock()

        # Fonts
        self.f_title  = pygame.font.SysFont("Arial Black", 52, bold=True)
        self.f_sub    = pygame.font.SysFont("Arial Black", 28, bold=True)
        self.f_mid    = pygame.font.SysFont("Arial",       20, bold=True)
        self.f_sm     = pygame.font.SysFont("Arial",       16)

        self._load_assets()
        self._build_static_surfaces()

        self.best     = 0
        self.state    = WELCOME
        self._reset()

    # ── Asset loading ──────────────────────────────────────────────────────────
    def _load_assets(self):
        def ld(p, alpha=True):
            i = pygame.image.load(p)
            return i.convert_alpha() if alpha else i.convert()

        self.raw_bird   = ld(SPR + "Flappy-Bird.png")
        self.raw_bg     = ld(SPR + "background.png",  alpha=False)
        self.raw_pipe   = ld(SPR + "pipe.png")
        self.raw_base   = ld(SPR + "base.png",        alpha=False)
        self.num_imgs   = []
        for i in range(10):
            n = ld(f"{SPR}{i}.png")
            # scale numbers to a consistent height (36px)
            ratio = 36 / n.get_height()
            self.num_imgs.append(
                pygame.transform.smoothscale(n,
                    (int(n.get_width()*ratio), 36)))

    # ── Pre-rendered / scaled surfaces ────────────────────────────────────────
    def _build_static_surfaces(self):
        # Gradient sky
        self.sky_surf   = make_gradient(WIN_W, WIN_H, SKY_TOP, SKY_BOT)

        # Background cityscape — fit width, sit just above ground
        bh = int(WIN_H * 0.55)
        self.bg_surf    = pygame.transform.smoothscale(self.raw_bg, (WIN_W, bh))
        self.bg_y       = WIN_H - GROUND_H - bh

        # Ground tile (double-wide for seamless scroll)
        self.gnd_surf   = pygame.transform.smoothscale(
                              self.raw_base, (WIN_W * 2, GROUND_H))
        self.gnd_x      = 0
        self.gnd_y      = WIN_H - GROUND_H

    # ── Round reset ───────────────────────────────────────────────────────────
    def _reset(self):
        self.bird        = Bird(self.raw_bird)
        self.pipes       = []
        self.score       = 0
        self.spawn_timer = 0
        self.grace       = 0    # collision-grace frames after round starts
        self.bob_tick    = 0    # welcome-screen bob animation tick
        self.flash       = 0    # white-flash timer (death)
        self.shake       = 0    # screen-shake timer (death)

    # ═══════════════════════════════════════════════════════════════════════════
    # Main loop
    # ═══════════════════════════════════════════════════════════════════════════
    def run(self):
        while True:
            self._events()
            self._update()
            self._render()
            self.clock.tick(FPS)

    # ── Input (keyboard only) ─────────────────────────────────────────────────
    def _events(self):
        for evt in pygame.event.get():
            if evt.type == QUIT:
                pygame.quit(); sys.exit()
            if evt.type == KEYDOWN:
                if evt.key == K_ESCAPE:
                    pygame.quit(); sys.exit()
                if evt.key in (K_SPACE, K_UP):
                    self._flap()

    def _flap(self):
        if self.state == WELCOME:
            self.state = PLAYING
            self.grace = 45          # 45-frame grace period (¾ sec)
            self.bird.flap()
        elif self.state == PLAYING:
            self.bird.flap()
        elif self.state == GAMEOVER:
            self._reset()
            self.state = WELCOME

    # ── Update ────────────────────────────────────────────────────────────────
    def _update(self):
        # Always scroll ground
        self.gnd_x -= 2
        if self.gnd_x <= -WIN_W:
            self.gnd_x = 0

        if self.state == WELCOME:
            # Gentle bobbing bird on welcome screen
            self.bob_tick += 1
            self.bird.y = (WIN_H // 2 - 30) + math.sin(self.bob_tick * 0.07) * 10
            return

        if self.state == GAMEOVER:
            self.flash = max(0, self.flash - 1)
            self.shake = max(0, self.shake - 1)
            return

        # ── PLAYING ───────────────────────────────────────────────────────────
        self.bird.update()

        if self.grace > 0:
            self.grace -= 1

        # Pipe spawning
        self.spawn_timer += 1
        if self.spawn_timer >= PIPE_INTERVAL:
            self.pipes.append(Pipe(self.raw_pipe))
            self.spawn_timer = 0

        for p in self.pipes:
            p.update()
            if not p.passed and p.x + PIPE_W < Bird.X:
                p.passed = True
                self.score += 1

        self.pipes = [p for p in self.pipes if not p.off_screen()]

        # Collision (skip during grace period)
        if self.grace == 0:
            br = self.bird.rect
            # Ground or ceiling
            if self.bird.bottom >= self.gnd_y or self.bird.y < 0:
                self._die(); return
            # Pipes
            for p in self.pipes:
                if br.colliderect(p.top_rect) or br.colliderect(p.bot_rect):
                    self._die(); return

    def _die(self):
        if self.score > self.best:
            self.best = self.score
        self.state = GAMEOVER
        self.flash = 10
        self.shake = 16

    # ── Render ────────────────────────────────────────────────────────────────
    def _render(self):
        # Work on an off-screen surface so we can shake it
        canvas = pygame.Surface((WIN_W, WIN_H))

        # Sky + cityscape background
        canvas.blit(self.sky_surf, (0, 0))
        canvas.blit(self.bg_surf,  (0, self.bg_y))

        # Pipes
        for p in self.pipes:
            p.draw(canvas)

        # Ground
        canvas.blit(self.gnd_surf, (self.gnd_x,        self.gnd_y))
        canvas.blit(self.gnd_surf, (self.gnd_x + WIN_W, self.gnd_y))
        pygame.draw.line(canvas, (160, 140, 80),
                         (0, self.gnd_y), (WIN_W, self.gnd_y), 2)

        # Bird
        self.bird.draw(canvas)

        # Death flash
        if self.flash > 0:
            fl = pygame.Surface((WIN_W, WIN_H))
            fl.fill(WHITE)
            fl.set_alpha(int(200 * self.flash / 10))
            canvas.blit(fl, (0, 0))

        # Overlays
        if self.state == WELCOME:
            self._draw_welcome(canvas)
        elif self.state == PLAYING:
            draw_score(canvas, self.score, self.num_imgs, cy=68)
        elif self.state == GAMEOVER:
            draw_score(canvas, self.score, self.num_imgs, cy=68)
            self._draw_gameover(canvas)

        # Screen shake
        dx = random.randint(-5, 5) if self.shake > 0 else 0
        dy = random.randint(-3, 3) if self.shake > 0 else 0
        self.screen.fill(BLACK)
        self.screen.blit(canvas, (dx, dy))
        pygame.display.flip()

    # ── Welcome overlay ───────────────────────────────────────────────────────
    def _draw_welcome(self, surf):
        # Dark banner behind title
        banner = pygame.Surface((WIN_W, 110), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 110))
        surf.blit(banner, (0, 108))

        draw_text(surf, "FLAPPY", self.f_title, YELLOW,  WIN_W//2, 145)
        draw_text(surf, "BIRD",   self.f_title, ORANGE,  WIN_W//2, 198)

        # Pulsing "PRESS SPACE TO START"
        alpha = int(190 + 65 * math.sin(pygame.time.get_ticks() * 0.0045))
        tap   = self.f_mid.render("PRESS  SPACE  /  ↑  TO  START", True, WHITE)
        tap.set_alpha(alpha)
        surf.blit(tap, tap.get_rect(center=(WIN_W//2, 265)))

        # Best score badge
        if self.best > 0:
            draw_panel(surf, pygame.Rect(WIN_W//2 - 65, 285, 130, 36),
                       (0, 0, 0, 160), radius=18)
            draw_text(surf, f"BEST  {self.best}", self.f_sm,
                      YELLOW, WIN_W//2, 303, shadow_col=None)

    # ── Game-over overlay ─────────────────────────────────────────────────────
    def _draw_gameover(self, surf):
        # Dim whole screen
        dim = pygame.Surface((WIN_W, WIN_H), pygame.SRCALPHA)
        dim.fill((0, 0, 0, 130))
        surf.blit(dim, (0, 0))

        # Card
        cw, ch = 290, 210
        cx = (WIN_W - cw) // 2
        cy = WIN_H // 2 - ch // 2 - 10
        draw_panel(surf, pygame.Rect(cx, cy, cw, ch), (15, 15, 40, 240), radius=20)
        pygame.draw.rect(surf, YELLOW, (cx, cy, cw, ch), 2, border_radius=20)

        draw_text(surf, "GAME OVER", self.f_sub, RED,    WIN_W//2, cy + 34)
        pygame.draw.line(surf, (70, 70, 110),
                         (cx+18, cy+58), (cx+cw-18, cy+58), 1)

        # Score rows
        row1_y = cy + 88
        draw_text(surf, "SCORE",       self.f_sm,  (170,200,255), cx+72,  row1_y, shadow_col=None)
        draw_text(surf, str(self.score), self.f_sub, WHITE,        cx+210, row1_y)

        row2_y = cy + 128
        draw_text(surf, "BEST",        self.f_sm,  (170,200,255), cx+72,  row2_y, shadow_col=None)
        best_col = YELLOW if self.score > 0 and self.score >= self.best else WHITE
        draw_text(surf, str(self.best),  self.f_sub, best_col,    cx+210, row2_y)

        if self.score > 0 and self.score == self.best:
            draw_text(surf, "★  NEW  BEST!", self.f_sm, YELLOW, WIN_W//2, cy+158, shadow_col=None)

        # Restart button
        btn = pygame.Rect(cx+45, cy+170, cw-90, 34)
        draw_panel(surf, btn, (255, 200, 0, 230), radius=17)
        draw_text(surf, "SPACE / ↑  TO  RESTART",
                  self.f_sm, DARK, WIN_W//2, btn.centery+1, shadow_col=None)
