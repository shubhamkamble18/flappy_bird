# Constants ────
FPS          = 60
WIN_W        = 400
WIN_H        = 600

BIRD_W       = 44          # fixed bird display size (pixels)
BIRD_H       = 32

PIPE_GAP     = 165         # vertical gap between top & bottom pipe
PIPE_W       = 62          # pipe column width
PIPE_SPEED   = 3
PIPE_INTERVAL= 90          # frames between pipe spawns

GRAVITY      = 0.42
JUMP_FORCE   = -8.5

GROUND_H     = 80          # visible ground strip height

# Colours
SKY_TOP   = (113, 197, 206)
SKY_BOT   = ( 62, 162, 180)
WHITE     = (255, 255, 255)
BLACK     = (  0,   0,   0)
YELLOW    = (255, 220,  50)
ORANGE    = (255, 140,   0)
DARK      = ( 30,  30,  50)
RED       = (255,  70,  70)
PIPE_COL  = ( 80, 185,  80)
PIPE_CAP  = ( 60, 160,  60)
GROUND_COL= (222, 216, 149)
GROUND_LI = (197, 191, 117)

# Asset paths
SPR = "assets/sprites/"

# Game states
WELCOME  = "welcome"
PLAYING  = "playing"
GAMEOVER = "gameover"
