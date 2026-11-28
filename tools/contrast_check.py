"""WCAG contrast check for the Arc Ctrl+Tab palette across Space accents.
Mimics CSS color-mix(in srgb) with premultiplied alpha, then composites on black
(worst case for the panel's 3% transparency)."""
import sys

def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def lum(rgb):
    r, g, b = (lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

def mix(c1, p1, c2):
    """c = (r,g,b,a). p1 in 0..1 weight of c1. Premultiplied interpolation."""
    p2 = 1 - p1
    a = c1[3] * p1 + c2[3] * p2
    if a == 0:
        return (0, 0, 0, 0)
    out = [(c1[i] * c1[3] * p1 + c2[i] * c2[3] * p2) / a for i in range(3)]
    return (*out, a)

def over(fg, bg):
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3))

WHITE = (255, 255, 255, 1)
BLACK = (0, 0, 0, 1)
accents = {
    "white": (255, 255, 255, 1),
    "black": (0, 0, 0, 1),
    "navy #1a237e": (26, 35, 126, 1),
    "yellow #ffd54a": (255, 213, 74, 1),
    "green #4cd68a": (76, 214, 138, 1),
    "red #ff5d73": (255, 93, 115, 1),
    "blue #7aa2f7": (122, 162, 247, 1),
}

print(f"{'accent':16} {'text/panel':>10} {'dim label/panel':>16} {'text/selected':>14} {'ring/panel':>11}")
worst = [99, 99, 99, 99]
for name, acc in accents.items():
    panel = over(mix(acc, 0.12, (18, 18, 20, 0.97)), (0, 0, 0))
    ring = mix(acc, 0.55, WHITE)[:3]
    card_on = mix(acc, 0.30, (24, 24, 28, 1))[:3]
    dim_label = over((255, 255, 255, 0.86), panel)
    r = (
        ratio((255, 255, 255), panel),
        ratio(dim_label, panel),
        ratio((255, 255, 255), card_on),
        ratio(ring, panel),
    )
    worst = [min(w, v) for w, v in zip(worst, r)]
    print(f"{name:16} {r[0]:10.1f} {r[1]:16.1f} {r[2]:14.1f} {r[3]:11.1f}")
print(f"{'WORST':16} {worst[0]:10.1f} {worst[1]:16.1f} {worst[2]:14.1f} {worst[3]:11.1f}")
print("Targets: text >= 4.5 (AA), ring >= 3.0 (non-text)")
sys.exit(0 if worst[0] >= 4.5 and worst[1] >= 4.5 and worst[2] >= 4.5 and worst[3] >= 3.0 else 1)
