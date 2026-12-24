"""Kat 3.0 look: soft-lit rooms, light on the ORIGINAL cat drawing, and the stacked hook text. Used by skit.py.
Needs only pillow + numpy. Rooms are PNGs in rooms/ (make_rooms.py draws them; not needed for rendering)."""
import math, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import loops as L

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "assets", "LilitaOne-Regular.ttf")
W, H, INK = L.W, L.H, L.INK
ROOMS = ("bedroom", "kitchen", "living", "office", "bathroom", "park", "street", "cafe")
FGS = ("counter", "blanket", "sofa", "desk")
_c = {}


def room(name, bg, night=False):
    """Room picture with the wall in the shot's bg colour (parks and streets have their own sky)."""
    a = np.array(L.hexc(bg)[:3], np.float32)
    if night: a = a * (.62, .56, .84)
    y = np.linspace(0, 1, 1300)[:, None]
    wall = np.zeros((H, W, 4), np.uint8); wall[..., 3] = 255
    top, low = np.minimum(255, a * 1.05 + 6), a * (.93, .90, .92)
    wall[:1300, :, :3] = (top + (low - top) * y)[:, None, :]; wall[1300:, :, :3] = low
    im = Image.fromarray(wall, "RGBA"); im.alpha_composite(Image.open(os.path.join(HERE, "rooms", f"{name}_{'night' if night else 'day'}.png")).convert("RGBA")); return im


def fg(world, name, night=False):
    k = ("fg", name, night)
    if k not in _c:
        im = Image.open(os.path.join(HERE, "rooms", f"fg_{name}.png")).convert("RGBA")
        if night: a = np.asarray(im).astype(np.float32); a[..., :3] *= (.68, .62, .88); im = Image.fromarray(a.astype(np.uint8), "RGBA")
        _c[k] = im
    world.alpha_composite(_c[k])


def light(img, night=False):
    """Soft light on the cat (the drawing itself is untouched) + blush sits on the fur, not on the wall behind."""
    a = np.asarray(img).astype(np.float32).copy(); al = a[..., 3]
    p = (a[..., 0] - a[..., 2] > 12) & (al < 235) & (al > 50) & (a[..., 0] > 200)
    k = (al[p] / 255)[:, None]; a[p, :3] = a[p, :3] * k + 255 * (1 - k); a[p, 3] = 255
    n = a.shape[0]; key = ("lt", n, night)
    if key not in _c:
        yy, xx = np.mgrid[0:n, 0:n] / n; g = np.clip((xx - .27) * .9 + (yy - .2) * 1.0, 0, 1)[..., None]
        warm, cool = np.array([255, 217, 138.]), np.array([120, 104, 196.])
        w1, w2 = np.clip(.45 - g, 0, 1) * .26, np.clip(g - .42, 0, 1) * (.50 if night else .34)
        _c[key] = (1 - w1 - w2, warm * w1 + cool * w2)
    m, add = _c[key]; solid = al > 60; a[solid, :3] = (a[..., :3] * m + add)[solid]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def extras(d, st, t, x, gy, size):
    """Emotion marks scaled to the cat, so they read in close-ups too."""
    ex, s, hy = st.get("extras", []), size / 1540, gy - .364 * size
    if "sweat" in ex or "sweat_big" in ex:
        for i, (dx, dy, z) in enumerate(((262, -190, 1.0), (335, -55, .74), (-306, -150, .82))[: 3 if "sweat_big" in ex else 2]):
            ph = (t * .9 + i * .33) % 1; X, Y, r = x + dx * s, hy + (dy + ph * 46) * s, 40 * z * max(s, .62)
            pts = [(X + r * math.sin(a) * (.5 - .5 * math.cos(a)) ** .8, Y - r * 1.5 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 40)]
            d.polygon(pts, fill=L.hexc("#8fd3f8")); d.line(pts + pts[:2], fill=INK, width=max(5, int(9 * s)), joint="curve")
            d.ellipse([X - r * .42, Y + r * .1, X - r * .08, Y + r * .72], fill=(255, 255, 255, 235))
    if "sparkles" in ex:
        for i, (dx, dy, z) in enumerate(((-350, -250, 1.0), (350, -200, 1.25), (390, 60, .7), (-390, 20, .7))):
            r = 58 * z * max(s, .62) * (.75 + .25 * math.sin(t * 5 + i * 1.7)); X, Y = x + dx * s, hy + dy * s
            pts = [(X + (r if k % 2 == 0 else r * .3) * math.sin(k * math.pi / 4), Y - (r if k % 2 == 0 else r * .3) * math.cos(k * math.pi / 4)) for k in range(8)]
            d.polygon(pts, fill=L.hexc("#fff0a0")); d.line(pts + pts[:2], fill=INK, width=max(4, int(8 * s)), joint="curve")
    if "hearts" in ex:
        for i in range(6):
            ph = (t * .45 + i / 6) % 1; L.heart(d, x + (1 if i % 2 else -1) * (400 + 45 * math.sin(i * 1.7 + ph * 5)) * s, hy + (-40 - ph * 420) * s, (34 + 12 * math.sin(i)) * max(s, .7), L.hexc("#ff6f91", int(255 * min(1, (1 - ph) * 1.6))), outline=False)
    rest = [e for e in ex if e not in ("sweat", "sweat_big", "sparkles", "hearts")]
    if rest: L.extras(d, dict(st, extras=rest), t, 1.0, x, gy - .29 * size)


# ---------------------------------------------------------------- stacked hook
def split(caption):
    """Fallback only: scripts should give hook=(small, mid, key) themselves."""
    c = re.sub(r"[^\w\s'’:,.!?&%\"-]", "", caption).strip()
    m = re.match(r"(?i)(tag (?:the |your |a )?(?:one|person|friend|mom|dad|someone|sibling|coworker)|send this to|pov:?)\s+(.*)", c)
    small, rest = (m.group(1), m.group(2)) if m else ("", c)
    w = rest.split(); n = 1
    while n < len(w) - (1 if len(w) > 2 else 0) and len(" ".join(w[-n - 1:])) <= 11: n += 1
    return small, " ".join(w[:-n]), " ".join(w[-n:])


def hook_layer(h, col="#ffd23f"):
    im = Image.new("RGBA", (W, 680), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    small, mid, key = [str(x or "").strip() for x in h]
    def line(s, base, size, fill, sw, wmax):
        if not s: return
        f = ImageFont.truetype(FONT, size)
        while d.textlength(s, font=f) + 2 * sw > wmax and size > 60: size -= 4; f = ImageFont.truetype(FONT, size)
        for dy, c in ((int(size * .055), INK), (0, None)):
            d.text((W / 2, base + dy), s, font=f, fill=c or L.hexc(fill), anchor="ms", stroke_width=sw, stroke_fill=INK)
    line(small.lower(), 270, 80, "#ffffff", 8, 900); line(mid.lower(), 392, 124, "#ffffff", 11, 960); line(key.upper(), 566, 184, col, 15, 990)
    return im


def hook(frame, h, t, up=1.7, col="#ffd23f"):
    """Big and stacked over the opening close-up, then shrinks to the top while the story runs."""
    k0 = ("hk", tuple(h), col)
    if k0 not in _c: _c[k0] = hook_layer(h, col)
    im, k = _c[k0], L.ease((t - up) / .35)
    if k <= 0: frame.alpha_composite(im, (0, 0)); return
    s = 1 - .40 * k; key = ("hs", k0, round(s, 3))
    if key not in _c: _c[key] = im.resize((int(W * s), int(680 * s)), Image.LANCZOS)
    sm = _c[key]; frame.alpha_composite(sm, (int((W - sm.width) / 2), int(24 * k)))
