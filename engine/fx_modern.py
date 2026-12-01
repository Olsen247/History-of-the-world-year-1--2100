"""Modern-war effects: flag-unit front lines, planes, airships, warships with dotted routes."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S3 = 3
_cache = {}

def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def pr(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def eio(x): x = cl(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2

# ---------------- flags (simplified, period-correct, no hate symbols) ----------------
def _flag(code, w=30, h=20):
    W, H = w * S3, h * S3
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def hstripes(cols):
        n = len(cols)
        for i, c in enumerate(cols): d.rectangle([0, H * i / n, W, H * (i + 1) / n], fill=c)
    def vstripes(cols):
        n = len(cols)
        for i, c in enumerate(cols): d.rectangle([W * i / n, 0, W * (i + 1) / n, H], fill=c)
    R, Wh, B, K, Y, G = (200, 30, 40), (245, 245, 245), (30, 60, 150), (20, 20, 20), (250, 210, 40), (20, 130, 60)
    if code == "de1914": hstripes([K, Wh, R])
    elif code == "fr": vstripes([B, Wh, R])
    elif code == "be": vstripes([K, Y, R])
    elif code == "it": vstripes([G, Wh, R])
    elif code == "ru": hstripes([Wh, (40, 80, 180), R])
    elif code == "ah": hstripes([R, Wh, R])
    elif code == "nl": hstripes([R, Wh, B])
    elif code == "ot":
        d.rectangle([0, 0, W, H], fill=R)
        d.ellipse([W * .30, H * .25, W * .55, H * .75], fill=Wh); d.ellipse([W * .36, H * .28, W * .60, H * .72], fill=R)
    elif code == "us":
        for i in range(7): d.rectangle([0, H * i / 7, W, H * (i + 0.5) / 7], fill=R)
        d.rectangle([0, H * 0.5 / 7, W, H], outline=None)
        for i in range(7): d.rectangle([0, H * (i + 0.5) / 7, W, H * (i + 1) / 7], fill=Wh)
        d.rectangle([0, 0, W * .42, H * .54], fill=B)
    elif code == "rs": hstripes([R, (40, 70, 160), Wh])
    elif code == "pl": hstripes([Wh, (220, 20, 60)])
    elif code in ("au", "nz"):      # blue ensigns: small Union canton + Southern Cross stars
        NB = (20, 40, 120); d.rectangle([0, 0, W, H], fill=NB)
        cw, ch = W * .5, H * .5
        d.line([(0, 0), (cw, ch)], fill=Wh, width=int(H * .1)); d.line([(0, ch), (cw, 0)], fill=Wh, width=int(H * .1))
        d.rectangle([cw * .40, 0, cw * .60, ch], fill=Wh); d.rectangle([0, ch * .35, cw, ch * .65], fill=Wh)
        d.rectangle([cw * .45, 0, cw * .55, ch], fill=R); d.rectangle([0, ch * .42, cw, ch * .58], fill=R)
        stars = [(.75, .25), (.62, .55), (.88, .5), (.75, .82)] + ([(.25, .78)] if code == "au" else [])
        for sx, sy in stars:
            r = H * (.09 if code == "au" else .08)
            if code == "nz": d.ellipse([W * sx - r * 1.4, H * sy - r * 1.4, W * sx + r * 1.4, H * sy + r * 1.4], fill=Wh)
            d.ellipse([W * sx - r, H * sy - r, W * sx + r, H * sy + r], fill=Wh if code == "au" else R)
    elif code == "uk":
        d.rectangle([0, 0, W, H], fill=B)
        d.line([(0, 0), (W, H)], fill=Wh, width=int(H * .22)); d.line([(0, H), (W, 0)], fill=Wh, width=int(H * .22))
        d.line([(0, 0), (W, H)], fill=R, width=int(H * .08)); d.line([(0, H), (W, 0)], fill=R, width=int(H * .08))
        d.rectangle([W * .40, 0, W * .60, H], fill=Wh); d.rectangle([0, H * .35, W, H * .65], fill=Wh)
        d.rectangle([W * .45, 0, W * .55, H], fill=R); d.rectangle([0, H * .41, W, H * .59], fill=R)
    else:  # plain colour chip, code = "rgb:r,g,b"
        r, g, b = [int(v) for v in code.split(":")[1].split(",")]
        d.rectangle([0, 0, W, H], fill=(r, g, b))
    im = im.resize((w, h), Image.LANCZOS)
    out = Image.new("RGBA", (w + 6, h + 6), (0, 0, 0, 0))
    sh = Image.new("RGBA", (w + 2, h + 2), (0, 0, 0, 150)); out.alpha_composite(sh, (3, 4))
    border = Image.new("RGBA", (w + 2, h + 2), (255, 255, 255, 230)); out.alpha_composite(border, (1, 1))
    out.alpha_composite(im, (2, 2))
    return out

def flag(code, scale=1.0):
    k = ("flag", code, round(scale, 2))
    if k not in _cache:
        _cache[k] = _flag(code, max(8, int(30 * scale)), max(6, int(20 * scale)))
    return _cache[k]

# ---------------- vehicles ----------------
def _plane(size=60, col=(225, 225, 220)):
    n = size * S3; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = (90, 90, 90, 255); c = col + (255,)
    d.rounded_rectangle([n * .44, n * .10, n * .56, n * .86], radius=n * .05, fill=c, outline=dk, width=S3)       # fuselage (nose up)
    d.rounded_rectangle([n * .06, n * .26, n * .94, n * .38], radius=n * .04, fill=c, outline=dk, width=S3)       # upper wing
    d.rounded_rectangle([n * .12, n * .40, n * .88, n * .49], radius=n * .04, fill=col + (230,), outline=dk, width=S3)
    d.rounded_rectangle([n * .32, n * .76, n * .68, n * .84], radius=n * .03, fill=c, outline=dk, width=S3)       # tail
    d.line([(n * .40, n * .08), (n * .60, n * .08)], fill=dk, width=2 * S3)                                        # propeller
    im = im.resize((size, size), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: int(v * .45)))
    out = Image.new("RGBA", (size + 14, size + 14), (0, 0, 0, 0)); out.alpha_composite(sh, (12, 12)); out.alpha_composite(im, (0, 0))
    return out

def _airship(size=110):
    n = size * S3; im = Image.new("RGBA", (n, int(n * .45)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    h = n * .45
    d.ellipse([0, h * .1, n, h * .8], fill=(190, 195, 200, 255), outline=(90, 95, 100, 255), width=2 * S3)
    for k in range(1, 8): x = n * k / 8; d.line([(x, h * .14), (x, h * .76)], fill=(150, 155, 160, 255), width=S3)
    d.polygon([(n * .02, h * .45), (-n * .0, h * .15), (n * .12, h * .35)], fill=(160, 165, 170, 255))
    d.rounded_rectangle([n * .42, h * .78, n * .58, h * .95], radius=S3 * 3, fill=(80, 80, 85, 255))
    im = im.resize((size, int(size * .45)), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: int(v * .4)))
    out = Image.new("RGBA", (im.width + 24, im.height + 24), (0, 0, 0, 0)); out.alpha_composite(sh, (20, 20)); out.alpha_composite(im, (0, 0))
    return out

def _warship(size=70):
    n = size * S3; im = Image.new("RGBA", (n, int(n * .32)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    h = n * .32
    d.polygon([(0, h * .55), (n * .12, h * .25), (n * .88, h * .25), (n, h * .55), (n * .88, h * .85), (n * .12, h * .85)], fill=(175, 180, 185, 255),
              outline=(80, 85, 90, 255))
    d.rectangle([n * .38, h * .30, n * .62, h * .70], fill=(140, 145, 150, 255))
    for x in (.22, .78): d.ellipse([n * x - h * .14, h * .41, n * x + h * .14, h * .69], fill=(110, 115, 120, 255))
    im = im.resize((size, int(size * .32)), Image.LANCZOS)
    return im

def _jet(size=60, col=(215, 220, 228)):
    n = size * S3; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = (80, 85, 95, 255); c = col + (255,)
    d.polygon([(n * .5, n * .04), (n * .56, n * .2), (n * .56, n * .84), (n * .44, n * .84), (n * .44, n * .2)], fill=c, outline=dk)   # fuselage, nose up
    d.polygon([(n * .44, n * .36), (n * .04, n * .62), (n * .06, n * .68), (n * .44, n * .54)], fill=c, outline=dk)                 # swept wings
    d.polygon([(n * .56, n * .36), (n * .96, n * .62), (n * .94, n * .68), (n * .56, n * .54)], fill=c, outline=dk)
    d.polygon([(n * .44, n * .74), (n * .28, n * .88), (n * .44, n * .86)], fill=c, outline=dk)
    d.polygon([(n * .56, n * .74), (n * .72, n * .88), (n * .56, n * .86)], fill=c, outline=dk)
    im = im.resize((size, size), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: int(v * .45)))
    out = Image.new("RGBA", (size + 14, size + 14), (0, 0, 0, 0)); out.alpha_composite(sh, (12, 12)); out.alpha_composite(im, (0, 0))
    return out

def _train(size=70):
    n = size * S3; h = int(n * .5); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    blk = (30, 30, 34, 255); red = (170, 40, 40, 255)
    d.rounded_rectangle([n * .30, h * .35, n * .92, h * .78], radius=h * .12, fill=blk)                          # boiler
    d.rectangle([n * .06, h * .18, n * .34, h * .78], fill=red, outline=blk, width=S3 * 2)                        # cab
    d.rectangle([n * .70, h * .08, n * .80, h * .38], fill=blk)                                                  # chimney
    d.polygon([(n * .92, h * .62), (n * 1.0, h * .86), (n * .88, h * .86)], fill=(120, 120, 125, 255))           # cowcatcher
    for x in (.18, .46, .66, .84): d.ellipse([n * x - h * .12, h * .70, n * x + h * .12, h * .94], fill=(60, 60, 64, 255), outline=(200, 170, 70, 255), width=S3)
    im = im.resize((size, int(size * .5)), Image.LANCZOS)
    out = Image.new("RGBA", (im.width + 10, im.height + 10), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0); a.paste(im.getchannel("A"), (5, 5))
    ol = Image.new("RGBA", out.size, (255, 255, 255, 255)); ol.putalpha(a.filter(ImageFilter.MaxFilter(3)).point(lambda v: int(v * .85)))
    out.alpha_composite(ol); out.alpha_composite(im, (5, 5)); return out

def _rocket(size=90):
    n = size * S3; w = int(n * .36); im = Image.new("RGBA", (w, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    wh = (240, 240, 236, 255); dk = (60, 60, 66, 255)
    d.polygon([(w * .5, 0), (w * .70, n * .16), (w * .30, n * .16)], fill=wh, outline=dk)
    d.rectangle([w * .30, n * .16, w * .70, n * .80], fill=wh, outline=dk)
    for y in (.34, .56): d.rectangle([w * .30, n * y, w * .70, n * (y + .04)], fill=dk)
    d.polygon([(w * .30, n * .64), (w * .02, n * .86), (w * .30, n * .80)], fill=dk)
    d.polygon([(w * .70, n * .64), (w * .98, n * .86), (w * .70, n * .80)], fill=dk)
    d.polygon([(w * .34, n * .80), (w * .66, n * .80), (w * .5, n * 1.0)], fill=(255, 170, 40, 255))
    return im.resize((int(w / S3), size), Image.LANCZOS)


def _outl(im, pad=4):
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0); a.paste(im.getchannel("A"), (pad, pad))
    ol = Image.new("RGBA", out.size, (255, 255, 255, 255)); ol.putalpha(a.filter(ImageFilter.MaxFilter(3)).point(lambda v: int(v * .85)))
    out.alpha_composite(ol); out.alpha_composite(im, (pad, pad)); return out

def _tank(size=60, col=(95, 105, 80)):
    """Side view, gun to the right (WW1 rhomboid if size<0 not used; generic WW2 style)."""
    n = size * S3; h = int(n * .6); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = tuple(int(v * .55) for v in col) + (255,); c = col + (255,)
    d.rounded_rectangle([n * .04, h * .55, n * .92, h * .95], radius=h * .2, fill=(45, 45, 45, 255))          # tracks
    for x in (.14, .3, .46, .62, .78): d.ellipse([n * x - h * .1, h * .62, n * x + h * .1, h * .88], fill=(110, 110, 110, 255))
    d.polygon([(n * .08, h * .58), (n * .2, h * .36), (n * .82, h * .36), (n * .9, h * .58)], fill=c, outline=dk)   # hull
    d.rounded_rectangle([n * .32, h * .12, n * .64, h * .4], radius=h * .08, fill=c, outline=dk)                      # turret
    d.rectangle([n * .64, h * .2, n * 1.0, h * .27], fill=dk)                                                      # gun
    return _outl(im.resize((size, int(size * .6)), Image.LANCZOS))

def _tank1916(size=60, col=(120, 110, 80)):
    """British Mark I (1916): rhomboid hull with tracks running all the way round, gun in a side sponson, no turret."""
    n = size * S3; h = int(n * .55); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = tuple(int(v * .55) for v in col) + (255,); c = col + (255,)
    hull = [(n * .02, h * .55), (n * .16, h * .08), (n * .70, h * .08), (n * .98, h * .62), (n * .86, h * .96), (n * .12, h * .96)]
    d.polygon(hull, fill=(50, 48, 42, 255))
    inner = [(n * .08, h * .56), (n * .19, h * .2), (n * .68, h * .2), (n * .9, h * .62), (n * .82, h * .86), (n * .15, h * .86)]
    d.polygon(inner, fill=c, outline=dk)
    for i in range(12):
        x = n * (.12 + i * .065); d.line([(x, h * .9), (x + n * .02, h * .97)], fill=(90, 88, 80, 255), width=S3 * 2)
    d.rounded_rectangle([n * .38, h * .42, n * .58, h * .72], radius=h * .06, fill=dk)
    d.rectangle([n * .56, h * .5, n * .74, h * .58], fill=(40, 40, 40, 255))
    d.line([(n * .05, h * .6), (-1, h * .9)], fill=(40, 40, 40, 255), width=S3 * 2)   # steering tail
    return _outl(im.resize((size, int(size * .55)), Image.LANCZOS))

def _truck(size=40, col=(110, 120, 95)):
    """WW1 lorry (Verdun's Sacred Way): cab at the front (right), canvas-covered load bed, solid wheels."""
    n = size * S3; h = int(n * .6); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = tuple(int(v * .6) for v in col) + (255,); c = col + (255,)
    d.rounded_rectangle([n * .04, h * .12, n * .66, h * .7], radius=h * .14, fill=(170, 160, 125, 255), outline=dk)   # canvas
    d.rectangle([n * .68, h * .3, n * .92, h * .7], fill=c, outline=dk)                                               # cab
    d.rectangle([n * .76, h * .36, n * .88, h * .5], fill=(190, 210, 220, 255))
    d.rectangle([n * .02, h * .66, n * .96, h * .76], fill=dk)
    for x in (.18, .5, .82): d.ellipse([n * x - h * .14, h * .62, n * x + h * .14, h * .9], fill=(40, 40, 40, 255))
    return _outl(im.resize((size, int(size * .6)), Image.LANCZOS))

def _submarine(size=70):
    n = size * S3; h = int(n * .3); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    g = (70, 78, 86, 255)
    d.ellipse([0, h * .45, n, h * .95], fill=g)
    d.rounded_rectangle([n * .42, h * .1, n * .58, h * .6], radius=h * .05, fill=g)
    d.line([(n * .5, 0), (n * .5, h * .12)], fill=g, width=S3 * 2)
    return _outl(im.resize((size, int(size * .3)), Image.LANCZOS))

def _bomber(size=70, col=(200, 205, 210)):
    n = size * S3; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = (80, 85, 92, 255); c = col + (255,)
    d.rounded_rectangle([n * .45, n * .05, n * .55, n * .92], radius=n * .05, fill=c, outline=dk)
    d.polygon([(n * .02, n * .42), (n * .98, n * .42), (n * .98, n * .5), (n * .02, n * .5)], fill=c, outline=dk)
    for x in (.16, .32, .68, .84): d.ellipse([n * x - n * .035, n * .36, n * x + n * .035, n * .44], fill=dk)
    d.polygon([(n * .3, n * .84), (n * .7, n * .84), (n * .7, n * .9), (n * .3, n * .9)], fill=c, outline=dk)
    im = im.resize((size, size), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: int(v * .45)))
    out = Image.new("RGBA", (size + 14, size + 14), (0, 0, 0, 0)); out.alpha_composite(sh, (12, 12)); out.alpha_composite(im, (0, 0)); return out

def _carrier(size=90):
    n = size * S3; h = int(n * .26); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, h * .5), (n * .08, h * .1), (n * .95, h * .1), (n, h * .5), (n * .95, h * .9), (n * .08, h * .9)], fill=(120, 125, 130, 255), outline=(60, 62, 66, 255))
    d.line([(n * .1, h * .5), (n * .9, h * .5)], fill=(235, 235, 235, 255), width=S3)
    d.rectangle([n * .62, h * .02, n * .72, h * .3], fill=(90, 94, 100, 255))
    return im.resize((size, int(size * .26)), Image.LANCZOS)

def _container(size=80):
    """Container ship (2000s-2020s): long dark hull, stacks of coloured boxes, bridge at the stern (bow to the right)."""
    n = size * S3; h = int(n * .3); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, h * .55), (n * .9, h * .55), (n, h * .45), (n * .95, h * .95), (n * .04, h * .95)], fill=(40, 50, 70, 255), outline=(20, 25, 35, 255))
    cols = [(200, 60, 50), (40, 110, 180), (230, 170, 50), (70, 150, 90), (150, 150, 155)]
    for i in range(9):
        for j in range(2):
            x0 = n * (.2 + i * .075); y0 = h * (.33 - j * .16)
            d.rectangle([x0, y0, x0 + n * .07, y0 + h * .2], fill=cols[(i * 2 + j * 3) % 5] + (255,), outline=(30, 30, 30, 255))
    d.rectangle([n * .05, h * .05, n * .15, h * .55], fill=(235, 235, 230, 255), outline=(60, 60, 60, 255))
    return _outl(im.resize((size, int(size * .3)), Image.LANCZOS))

def _landing(size=40):
    n = size * S3; h = int(n * .5); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, h * .2), (n * .85, h * .2), (n, h * .5), (n * .85, h * .8), (0, h * .8)], fill=(95, 110, 95, 255), outline=(50, 60, 50, 255))
    return _outl(im.resize((size, int(size * .5)), Image.LANCZOS))

def _helicopter(size=62, col=(92, 104, 70)):
    """Bell UH-1 "Huey" side view (Vietnam 1965-75): olive drab cabin with a rounded glass nose to the right, thin tail boom,
    tail rotor, skids, and the long two-blade main rotor seen edge-on with a faint spinning disc."""
    n = size * S3; h = int(n * .55); im = Image.new("RGBA", (n, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = tuple(int(v * .55) for v in col) + (255,); c = col + (255,)
    d.ellipse([n * .06, h * .08, n * .94, h * .26], fill=(230, 230, 225, 60))                      # rotor disc (blur)
    d.rectangle([n * .04, h * .15, n * .96, h * .19], fill=(40, 40, 40, 255))                      # main rotor blades
    d.rectangle([n * .52, h * .17, n * .56, h * .32], fill=dk)                                      # rotor mast
    d.polygon([(n * .02, h * .40), (n * .40, h * .44), (n * .40, h * .56), (n * .04, h * .50)], fill=c, outline=dk)   # tail boom
    d.polygon([(n * .00, h * .28), (n * .06, h * .28), (n * .08, h * .50), (n * .02, h * .50)], fill=c, outline=dk)   # fin
    d.ellipse([n * -.03, h * .26, n * .09, h * .38], fill=(60, 60, 60, 160))                        # tail rotor
    d.rounded_rectangle([n * .34, h * .30, n * .86, h * .74], radius=h * .14, fill=c, outline=dk)   # cabin
    d.chord([n * .70, h * .30, n * .98, h * .74], 270, 90, fill=c, outline=dk)                      # nose
    d.chord([n * .76, h * .34, n * .96, h * .58], 270, 90, fill=(170, 205, 220, 255))               # windscreen
    d.rectangle([n * .52, h * .40, n * .66, h * .60], fill=(50, 56, 40, 255))                      # open side door
    d.line([(n * .38, h * .92), (n * .90, h * .92)], fill=(45, 45, 45, 255), width=S3 * 2)          # skids
    for x in (.46, .78): d.line([(n * x, h * .74), (n * (x - .03), h * .92)], fill=(45, 45, 45, 255), width=S3 * 2)
    return _outl(im.resize((size, int(size * .55)), Image.LANCZOS))

def _stealth(size=60):
    """F-117-style stealth jet seen from above, nose up: dark faceted arrowhead with a V-tail."""
    n = size * S3; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = (38, 40, 46, 255); hi = (70, 74, 84, 255); ol = (150, 155, 165, 255)
    d.polygon([(n * .5, n * .04), (n * .96, n * .74), (n * .62, n * .70), (n * .5, n * .82), (n * .38, n * .70), (n * .04, n * .74)], fill=c, outline=ol)
    d.polygon([(n * .5, n * .04), (n * .58, n * .5), (n * .5, n * .66), (n * .42, n * .5)], fill=hi)
    d.polygon([(n * .44, n * .62), (n * .32, n * .92), (n * .40, n * .92), (n * .48, n * .70)], fill=c, outline=ol)
    d.polygon([(n * .56, n * .62), (n * .68, n * .92), (n * .60, n * .92), (n * .52, n * .70)], fill=c, outline=ol)
    im = im.resize((size, size), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: int(v * .45)))
    out = Image.new("RGBA", (size + 14, size + 14), (0, 0, 0, 0)); out.alpha_composite(sh, (12, 12)); out.alpha_composite(im, (0, 0))
    return out

EXTRA = {"container": (_container, 76), "helicopter": (_helicopter, 62), "stealth": (_stealth, 56), "truck": (_truck, 40), "tank1916": (_tank1916, 58), "tank": (_tank, 56), "submarine": (_submarine, 70), "bomber": (_bomber, 66), "carrier": (_carrier, 92), "landing_craft": (_landing, 40)}

def sprite(kind, size):
    k = (kind, size)
    if k not in _cache:
        if kind == "steamer":
            import fx_eras as FE; _cache[k] = FE.ship("steamer", (190, 60, 50), size)
        else:
            fns = {"plane": _plane, "airship": _airship, "warship": _warship, "jet": _jet, "train": _train, "rocket": _rocket}
            fns.update({k2: v[0] for k2, v in EXTRA.items()})
            _cache[k] = fns[kind](size)
    return _cache[k]

# ---------------- path helpers ----------------
def _lens(pts): return [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
def point_at(pts, f):
    L = _lens(pts); tot = sum(L) or 1; tgt = tot * cl(f); acc = 0
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if acc + l >= tgt:
            u = (tgt - acc) / l if l else 0
            return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u), math.atan2(b[1] - a[1], b[0] - a[0])
        acc += l
    return pts[-1], math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0])

def dotted(d, pts, upto, col=(240, 240, 240, 200), dash=10, gap=9, width=4):
    L = _lens(pts); tot = sum(L); s = 0.0
    while s < tot * upto:
        p0, _ = point_at(pts, s / tot); p1, _ = point_at(pts, min(s + dash, tot * upto) / tot)
        d.line([p0, p1], fill=col, width=width); s += dash + gap

def rotate(im, ang_deg): return im.rotate(ang_deg, resample=Image.BICUBIC, expand=True)

# ---------------- drawers ----------------
def draw_front(fr, S, vw, t, ev, zscale):
    """Two rows of flag units along a (moving) front line."""
    t0 = ev.get("t_in", -1); tout = ev.get("t_out", 1e9)
    if t < t0 or t > tout + 0.5: return
    a = min(pr(t, t0, t0 + 0.6), 1 - pr(t, tout, tout + 0.5))
    k = eio(pr(t, ev.get("move0", 1e9), ev.get("move1", 1e9)))
    P0, P1 = ev["path0"], ev.get("path1", ev["path0"])
    geo = [(p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k) for p0, p1 in zip(P0, P1)]
    pts = [S(*p) for p in geo]
    sc = cl(zscale(vw) * ev.get("scale", 0.9), 0.55, 1.3)
    tot = sum(_lens(pts)); step = 30 * sc * ev.get("density", 1.0)
    n = int(tot / step)
    lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line(pts, fill=(255, 255, 255, int(170 * a)), width=max(2, int(4 * sc)), joint="curve")
    lay = lay.filter(ImageFilter.GaussianBlur(1.2)); fr.paste(lay, (0, 0), lay)
    rnd = random.Random(7)
    for side, codes in ((-1, ev["side_a"]), (1, ev["side_b"])):
        for i in range(n):
            f = (i + 0.5) / n
            (x, y), ang = point_at(pts, f)
            code = codes[int(f * len(codes)) % len(codes)] if isinstance(codes[0], str) and ev.get("by_segment") else codes[i % len(codes)]
            jit = rnd.uniform(-3, 3); wob = math.sin(t * 2.5 + i) * 1.2
            for row in range(ev.get("rows", 2)):
                off = (16 + row * 22) * sc + jit
                px = x - math.sin(ang) * off * side; py = y + math.cos(ang) * off * side + wob
                im = flag(code, sc)
                if a < 0.999:
                    im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
                fr.paste(im, (int(px - im.width / 2), int(py - im.height / 2)), im)

def draw_vehicle(fr, S, vw, t, ev, zscale):
    t0, t1 = ev["t0"], ev["t1"]; until = ev.get("until", t1 + 0.8)
    if t < t0 or t > until: return
    fade = 1 - pr(t, until - 0.5, until)
    if ev["kind"] == "rocket": return _draw_rocket(fr, S, vw, t, ev, zscale, fade)
    pts = [S(*p) for p in ev["path"]]
    k = pr(t, t0, t1) if ev.get("linear", True) else eio(pr(t, t0, t1))
    if ev.get("route", True):
        lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        kind = ev["kind"]; zw = zscale(vw)
        if kind == "train":      # railway: dark line with white sleepers, laid as the train goes
            seg = _upto(pts, 1.0 if ev.get("rail_first") else k)
            if len(seg) > 1:
                d.line(seg, fill=(30, 30, 30, int(230 * fade)), width=max(3, int(7 * zw)), joint="curve")
                dotted(d, seg, 1.0, col=(240, 240, 235, int(220 * fade)), dash=3, gap=9, width=max(5, int(13 * zw)))
                d.line(seg, fill=(30, 30, 30, int(230 * fade)), width=max(2, int(3 * zw)), joint="curve")
        elif kind == "jet":      # contrail: solid white line fading towards the tail
            seg = _upto(pts, k)
            if len(seg) > 1:
                d.line(seg, fill=(255, 255, 255, int(150 * fade)), width=max(2, int(5 * zw)), joint="curve")
                lay = lay.filter(ImageFilter.GaussianBlur(1.5)); d = ImageDraw.Draw(lay)
        elif kind == "rocket":
            pass
        else:
            dotted(d, pts, k if kind not in ("warship", "steamer", "carrier", "submarine") else 1.0, col=(235, 235, 235, int(190 * fade)), width=max(2, int(4 * zw)))
        fr.paste(lay, (0, 0), lay)
    (x, y), ang = point_at(pts, k)
    size = int({"plane": 54, "airship": 120, "warship": 78, "jet": 58, "train": 64, "steamer": 66, **{k2: v[1] for k2, v in EXTRA.items()}}[ev["kind"]] * zscale(vw) * ev.get("scale", 1.0))
    im = sprite(ev["kind"], size)
    if ev["kind"] == "train":
        rnd = random.Random(int(t * 30))
        lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)   # steam puffs drifting behind
        for j in range(5):
            (px, py), _ = point_at(pts, max(0, k - 0.015 * (j + 1)))
            r = (7 + j * 4) * zscale(vw); py -= (18 + j * 6) * zscale(vw)
            d.ellipse([px - r, py - r, px + r, py + r], fill=(245, 245, 245, int(150 * fade * (1 - j / 5))))
        fr.paste(lay.filter(ImageFilter.GaussianBlur(2)), (0, 0), lay.filter(ImageFilter.GaussianBlur(2)))
        if math.cos(ang) < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    elif ev["kind"] in ("plane", "jet", "bomber", "stealth"): im = rotate(im, -math.degrees(ang) - 90)
    elif ev["kind"] in ("tank", "tank1916", "truck", "submarine", "carrier", "landing_craft"):
        if math.cos(ang) < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    elif ev["kind"] == "steamer":
        if math.cos(ang) < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    elif ev["kind"] == "warship":
        im = rotate(im, -math.degrees(ang))
        lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)   # wake
        for j in range(6):
            (wx, wy), _ = point_at(pts, max(0, k - 0.012 * (j + 1)))
            r = (6 + j * 3) * zscale(vw); d.ellipse([wx - r, wy - r, wx + r, wy + r], outline=(255, 255, 255, int(120 * fade * (1 - j / 6))), width=2)
        fr.paste(lay, (0, 0), lay)
    else:
        if math.cos(ang) < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if fade < 0.999:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * fade)))
    fr.paste(im, (int(x - im.width / 2), int(y - im.height / 2)), im)

def _upto(pts, k):
    L = _lens(pts); tot = sum(L); tgt = tot * cl(k); out = [pts[0]]; acc = 0
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if acc + l < tgt: out.append(b); acc += l
        else:
            u = (tgt - acc) / l if l else 0; out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)); break
    return out

def _draw_rocket(fr, S, vw, t, ev, zscale, fade):
    """Rocket launch from ev["path"][0]: rises straight up on screen with a flame and smoke column."""
    x, y = S(*ev["path"][0]); p = eio(pr(t, ev["t0"], ev["t1"])); z = zscale(vw) * ev.get("scale", 1.0)
    rise = p * ev.get("height", 700) * z
    lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(int(t * 25))
    for j in range(14):
        f = j / 14; yy = y - rise * f; r = (10 + 22 * (1 - f)) * z * rnd.uniform(.8, 1.2)
        d.ellipse([x - r + rnd.uniform(-4, 4), yy - r, x + r, yy + r], fill=(235, 235, 235, int(150 * fade * (0.4 + 0.6 * (1 - f)))))
    fr.paste(lay.filter(ImageFilter.GaussianBlur(4)), (0, 0), lay.filter(ImageFilter.GaussianBlur(4)))
    im = sprite("rocket", int(90 * z))
    if fade < 0.999:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * fade)))
    fr.paste(im, (int(x - im.width / 2), int(y - rise - im.height * .8)), im)

def draw_glow(fr, S, vw, t, ev):
    """A soft searchlight sweep over a conquered area."""
    t0, t1 = ev["t0"], ev["t1"]
    if t < t0 or t > t1: return
    p = pr(t, t0, t1); a = math.sin(math.pi * p)
    x, y = S(*ev["pos"]); R = ev.get("radius", 420)
    lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ang = ev.get("a0", -40) + (ev.get("a1", 40) - ev.get("a0", -40)) * p
    d.pieslice([x - R, y - R, x + R, y + R], ang - 14, ang + 14, fill=(255, 235, 225, int(110 * a)))
    lay = lay.filter(ImageFilter.GaussianBlur(28)); fr.paste(lay, (0, 0), lay)

def draw_cities(fr, S, vw, t, ev, zscale):
    """Glowing city lights (industrial/modern eras). ev: cities=[(lon,lat,weight 0.3-1.5)], t0, t1 (fade/grow in), until."""
    t0 = ev["t0"]; until = ev.get("until", 1e9)
    if t < t0 or t > until: return
    g = eio(pr(t, t0, ev.get("t1", t0 + 1.5))) * (1 - pr(t, until - 0.5, until))
    lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); z = zscale(vw)
    col = ev.get("color", (255, 214, 140))
    for i, (lon, lat, w) in enumerate(ev["cities"]):
        x, y = S(lon, lat)
        if x < -50 or y < -50 or x > fr.width + 50 or y > fr.height + 50: continue
        tw = 0.85 + 0.15 * math.sin(t * 3 + i * 1.7)
        r = 46 * w * z * g * tw
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(170 * g),))
    lay = lay.filter(ImageFilter.GaussianBlur(10 * z))
    d = ImageDraw.Draw(lay)
    for lon, lat, w in ev["cities"]:
        x, y = S(lon, lat); r = 6 * w * z * g
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 235, int(255 * g)))
    fr.paste(lay, (0, 0), lay)


def draw_gas(fr, S, vw, t, ev, zscale):
    """Poison-gas cloud: puffs released along a line (the cylinders), drifting with the wind and spreading.
    ev: line=[(lon,lat),...], drift=(dlon, dlat) moved by t1, t0, t1, until, color."""
    t0, t1 = ev["t0"], ev["t1"]; until = ev.get("until", t1 + 1.0)
    if t < t0 or t > until: return
    fade = 1 - pr(t, until - 0.8, until)
    col = ev.get("color", (200, 215, 95)); z = zscale(vw) * ev.get("scale", 1.0)
    rnd = random.Random(11); lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    line = ev["line"]; dl, dt_ = ev.get("drift", (-0.3, 0.0))
    for i in range(ev.get("puffs", 70)):
        birth = t0 + (t1 - t0) * 0.45 * rnd.random()
        if t < birth: continue
        f = rnd.random(); (lon, lat), _ = point_at(line, f)
        age = pr(t, birth, t1 + 0.6)
        lon += dl * age + rnd.uniform(-.04, .04); lat += dt_ * age + rnd.uniform(-.03, .03) + math.sin(t + i) * 0.01
        x, y = S(lon, lat); r = (14 + 46 * age) * z * rnd.uniform(.7, 1.3)
        a = int(120 * fade * min(1, (t - birth) / 0.4) * (1 - 0.35 * age))
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(9 * max(z, .5))); fr.paste(lay, (0, 0), lay)
