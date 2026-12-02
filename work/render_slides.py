# Render the video's title / prompt / code / terminal slides with PIL.
# Code slides show REAL lines from game/index.html (this session's own code),
# revealed progressively to feel like typing. Terminal lines are the real
# outputs of this session's build commands.
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BG = (5, 5, 16)
CYAN = (0, 229, 255)
MAGENTA = (255, 93, 162)
WHITE = (234, 246, 255)
DIM = (143, 155, 179)
GOLD = (255, 159, 67)

OUT = '/home/hatch/workspace/makefun/entries/post-x-the-agent-builds-a-game-from-20261202-0800/work/slides/'
import os
os.makedirs(OUT, exist_ok=True)

def font(name, size):
    return ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/{name}.ttf', size)

F_BIG = font('DejaVuSans-Bold', 120)
F_MED = font('DejaVuSans-Bold', 58)
F_MED2 = font('DejaVuSans-Bold', 46)
F_TXT = font('DejaVuSans', 46)
F_SMALL = font('DejaVuSans-Bold', 34)
F_MONO = font('DejaVuSansMono', 30)
F_MONO_SM = font('DejaVuSansMono', 28)

def base():
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    # faint stars
    import random
    rnd = random.Random(42)
    for _ in range(120):
        x, y = rnd.randint(0, W - 1), rnd.randint(0, H - 1)
        r = rnd.choice([1, 1, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 110, 160))
    return img, d

def center(d, y, text, f, color):
    bb = d.textbbox((0, 0), text, font=f)
    d.text(((W - (bb[2] - bb[0])) / 2, y), text, font=f, fill=color)

# --- 1. Hook slide ---
img, d = base()
center(d, 700, 'ONE', F_BIG, CYAN)
center(d, 840, 'PROMPT.', F_BIG, CYAN)
center(d, 1030, 'One ship. Zero mercy.', F_MED, WHITE)
center(d, 1130, 'Watch my AI agent build a game', F_TXT, DIM)
center(d, 1200, 'from a single sentence.', F_TXT, DIM)
d.text((80, 1820), 'NEON DODGE  ·  MAKE.FUN', font=F_SMALL, fill=DIM)
img.save(OUT + 'hook.png')

# --- 2. Prompt slide ---
img, d = base()
d.text((80, 260), 'THE ONE PROMPT', font=F_MED, fill=MAGENTA)
d.line([(80, 340), (1000, 340)], fill=CYAN, width=4)
prompt = ('"Build a tiny browser game called Neon Dodge: a glowing ship at the bottom of '
          'a dark starfield moves left and right with arrow keys, A/D, or touch drag, '
          'dodging falling meteors; every meteor that passes the bottom scores a point, '
          'the fall speed ramps up over time, the ship has 3 shields and loses one per '
          'hit, and losing all 3 ends the game with a restart button. Single '
          'self-contained HTML file, canvas rendering, neon style, no external assets, '
          'no libraries."')
lines = []
for para in prompt.split('\n'):
    lines += textwrap.wrap(para, width=38)
y = 420
for ln in lines:
    d.text((80, y), ln, font=F_TXT, fill=WHITE)
    y += 62
d.text((80, 1820), 'THAT WAS THE WHOLE BRIEF.', font=F_SMALL, fill=CYAN)
img.save(OUT + 'prompt.png')

# --- 3. Code editor slides: real lines from game/index.html, progressive reveal ---
with open('/home/hatch/workspace/makefun/entries/post-x-the-agent-builds-a-game-from-20261202-0800/game/index.html') as f:
    code_lines = f.read().splitlines()
# Show the gameplay core (spawn / collision / scoring), lines are 1-based.
START = 130  # around spawnMeteor / step()
SNIP = code_lines[START - 1:START - 1 + 34]
for step_i, n in enumerate([8, 16, 24, 34]):
    img, d = base()
    # editor window
    d.rounded_rectangle([60, 200, 1020, 200 + 34 * 42 + 60], radius=18, fill=(13, 13, 32), outline=(40, 60, 100), width=2)
    d.ellipse([90, 228, 114, 252], fill=(255, 95, 86))
    d.ellipse([130, 228, 154, 252], fill=(255, 189, 46))
    d.ellipse([170, 228, 194, 252], fill=(39, 201, 63))
    d.text((230, 222), 'game/index.html  —  Neon Dodge', font=F_MONO_SM, fill=DIM)
    d.text((80, 120), 'THE AGENT WRITES THE GAME', font=F_MED2, fill=MAGENTA)
    y = 280
    for j, ln in enumerate(SNIP[:n]):
        d.text((84, y), f'{START + j:>3}', font=F_MONO, fill=(70, 80, 110))
        d.text((170, y), ln[:52], font=F_MONO, fill=WHITE)
        y += 42
    # blinking cursor block at end
    d.rectangle([170, y - 6, 190, y + 26], fill=CYAN)
    d.text((80, 1820), 'NO HAND-EDITS  ·  WRITTEN IN THIS SESSION', font=F_SMALL, fill=DIM)
    img.save(OUT + f'code{step_i}.png')

# --- 4. Terminal slide: real outputs from this session ---
img, d = base()
d.text((80, 200), 'BUILD LOG', font=F_MED, fill=MAGENTA)
d.line([(80, 280), (1000, 280)], fill=CYAN, width=4)
term = [
    ('$ node --version', CYAN),
    ('v24.22.1', WHITE),
    ('$ ffmpeg -version', CYAN),
    ('ffmpeg 8.1.2', WHITE),
    ('$ node cdp_capture.mjs', CYAN),
    ('saved 130 frames; final score 19', WHITE),
    ('$ node main.ts', CYAN),
    ('POST.json copied to out/  ✓', (80, 220, 120)),
]
y = 360
for text, col in term:
    d.text((80, y), text, font=F_MONO, fill=col)
    y += 64
d.text((80, 1820), 'GAME LOADS  ·  GAME PLAYS  ·  SCORE CLIMBS', font=F_SMALL, fill=DIM)
img.save(OUT + 'terminal.png')
print('slides written:', sorted(os.listdir(OUT)))
