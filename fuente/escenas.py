"""Ilustraciones SVG (320 × 190) para actividades, retos y sesiones del taller.
Estilo plano con contorno, como las escenas de Descifrando CoCube."""
import math

INK = "#15202b"
COL = {"red": "#E5484D", "blue": "#2D7FF9", "yellow": "#F5C518", "green": "#2BB673", "orange": "#F28C28", "white": "#F4F6FA"}
PORTS = {1: ["red", "red", "orange", "yellow"], 2: ["red", "red", "blue", "blue"], 3: ["green", "red", "blue", "yellow"],
         4: ["green", "red", "blue", "yellow"], 9: ["yellow", "orange", "red", "red"], 8: ["yellow", "blue", "red", "green"],
         7: ["yellow", "blue", "red", "green"], 6: ["yellow", "blue", "red", "green"]}
SKIN = ["#e0a878", "#c68b5e", "#8d5a3b", "#f1c6a0", "#a8714a"]
HAIR = ["#a8642a", "#2b1d14", "#e8b04a", "#5a3a22", "#151515"]
SHIRT = ["#5a3fa8", "#2D7FF9", "#2BB673", "#E5484D", "#F28C28", "#0a6573"]


def R(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {extra}/>'


def C(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" {extra}/>'


def P(d, fill="none", stroke=INK, w=2, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def T(x, y, s, size=10, fill=INK, w=700, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial,sans-serif" font-weight="{w}" font-size="{size}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def G(x, y, inner, s=1.0, rot=0):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({s})">{inner}</g>'


# ------------------------------------------------------------------ fondos
def fondo(k):
    if k == "aula":
        return R(0, 0, 320, 190, "#eaf3fb") + R(0, 138, 320, 52, "#d9b98f") + R(0, 136, 320, 4, "#b8935f")
    if k == "cielo":
        return R(0, 0, 320, 190, "#dff0fb") + R(0, 150, 320, 40, "#9ccf7a") + nube(60, 40) + nube(250, 30, .8)
    if k == "parque":
        return R(0, 0, 320, 190, "#e3f4fb") + R(0, 140, 320, 50, "#8fcb6b") + arbol(28, 140) + arbol(292, 140, .8) + sol(270, 34)
    if k == "obra":
        return (R(0, 0, 320, 190, "#fff2d9") + R(0, 150, 320, 40, "#c9a26b") +
                "".join(R(x, 150, 14, 6, "#f5c518") + R(x + 14, 150, 14, 6, INK) for x in range(0, 320, 28)))
    if k == "feria":
        s = R(0, 0, 320, 190, "#2a2f5b") + R(0, 150, 320, 40, "#3c4377")
        for i in range(9):
            s += C(20 + i * 36, 18 + (i % 2) * 8, 3, ["#F5C518", "#E5484D", "#2BB673"][i % 3])
        return s
    if k == "noche":
        return R(0, 0, 320, 190, "#1d2547") + "".join(C(x, y, 1.6, "#fff") for x, y in [(30, 20), (80, 50), (140, 18), (200, 40), (260, 22), (300, 60), (110, 80)])
    if k == "lluvia":
        return R(0, 0, 320, 190, "#cfd9e3") + R(0, 150, 320, 40, "#7fa36a") + nube(80, 34, 1.2, "#9aa8b6") + nube(230, 28, 1, "#9aa8b6")
    return R(0, 0, 320, 190, "#eef4f8")


def nube(x, y, s=1.0, col="#fff"):
    return G(x, y, C(0, 0, 14, col) + C(16, -6, 16, col) + C(32, 0, 13, col) + R(-4, 0, 40, 12, col, 6), s)


def sol(x, y):
    return G(x, y, "".join(P(f"M{14*math.cos(a):.1f} {14*math.sin(a):.1f}L{22*math.cos(a):.1f} {22*math.sin(a):.1f}", stroke="#f5b800", w=3)
                           for a in [i * math.pi / 4 for i in range(8)]) + C(0, 0, 11, "#ffcf33", f'stroke="#f5b800" stroke-width="2"'))


def arbol(x, y, s=1.0):
    return G(x, y, R(-4, -30, 8, 30, "#8a5a33") + C(0, -42, 20, "#4fae5b") + C(-12, -34, 12, "#5fbf6a") + C(12, -34, 12, "#43a04f"), s)


def gota(x, y, s=1.0, col="#3d8bfd"):
    return G(x, y, P("M0 -8 C 6 0 6 6 0 6 C -6 6 -6 0 0 -8z", fill=col, stroke="none"), s)


def nota_m(x, y, s=1.0, col=INK):
    return G(x, y, C(0, 8, 4.5, col) + R(3.5, -8, 2, 16, col) + P("M5.5 -8 q 7 3 7 9", stroke=col, w=2), s)


def ondas(x, y, n=3, ang=0, col="#7FD3FF", s=1.0):
    return G(x, y, "".join(P(f"M{6+i*7} -{6+i*3} q {6} {6+i*3} 0 {12+i*6}", stroke=col, w=2.4) for i in range(n)), s, ang)


def estrella(x, y, r=8, col="#F5C518"):
    pts = " ".join(f"{x + (r if i % 2 == 0 else r*.45)*math.cos(-math.pi/2 + i*math.pi/5):.1f},{y + (r if i % 2 == 0 else r*.45)*math.sin(-math.pi/2 + i*math.pi/5):.1f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{col}" stroke="{INK}" stroke-width="1.2"/>'


def bocadillo(x, y, txt, w=None, col="#fff"):
    w = w or 12 + 7.2 * len(txt)
    return (R(x - w / 2, y - 14, w, 24, col, 8, f'stroke="{INK}" stroke-width="2"') + P(f"M{x-6} {y+10} l-6 10 l14 -10", fill=col, w=2)
            + R(x - 7, y + 8, 14, 4, col) + T(x, y + 3, txt, 11))


# ------------------------------------------------------------------ la placa kidsIOT
def placa(x, y, s=1.0, texto="Hola!", hl=(), tcol="#7FD3FF", rot=0):
    """Placa vista desde arriba, centrada en (x, y). Unos 150 × 104 a escala 1."""
    o = [R(-73, -50, 150, 104, "#000", 12, 'opacity=".15"'), R(-75, -52, 150, 104, "#151B2B", 12, f'stroke="{INK}" stroke-width="1.5"')]
    for cx, cy in [(-64, -41), (64, -41), (-64, 41), (64, 41)]:
        o.append(C(cx, cy, 5, "#fff"))
    def port(px, py, n):
        q = PORTS[n]; out = R(px - 1.5, py - 1.5, 23, 23, "#0E1320", 3)
        for (dx, dy), c in zip([(0, 0), (10, 0), (0, 10), (10, 10)], q):
            out += R(px + dx, py + dy, 10, 10, COL[c])
        if n in hl:
            out += R(px - 4, py - 4, 28, 28, "none", 5, 'stroke="#FFCC00" stroke-width="3"')
        return out + C(px + 10, py + 10, 5.4, "#fff", 'opacity=".92"') + T(px + 10, py + 13.5, n, 8, "#1F2A44", 800)
    for n, px in zip([1, 2, 3, 4], [-48, -18, 12, 42]):
        o.append(port(px, -44, n))
    for n, px in zip([9, 8, 7, 6], [-48, -18, 12, 42]):
        o.append(port(px, 22, n))
    o.append(R(52, -12, 22, 22, "#0E1320", 2) + R(53, -11, 10, 20, COL["blue"]) + R(63, -11, 10, 20, COL["white"])
             + C(63, -1, 5.4, "#fff") + T(63, 2.5, 5, 8, "#1F2A44", 800))
    o.append(R(-26, -15, 52, 32, COL["red"], 5) + R(-21, -11, 42, 20, "#05070C", 2) + T(0, 3, texto, 9 if len(texto) < 7 else 7, tcol))
    o.append(T(0, 14.5, "kidsIOT", 4.5, "#fff"))
    for i in range(3):
        for j in range(2):
            o.append(R(-68 + j * 7, -10 + i * 6, 5, 4.5, "#D9B44A", 1))
    if "S" in hl:
        o.append(R(-71, -13, 18, 23, "none", 3, 'stroke="#FFCC00" stroke-width="2.5"'))
    return G(x, y, "".join(o), s, rot)


def cable(x1, y1, x2, y2, col="#2b3445"):
    mx = (x1 + x2) / 2
    return P(f"M{x1} {y1} C {mx} {y1}, {mx} {y2}, {x2} {y2}", stroke=col, w=3)


# ------------------------------------------------------------------ módulos
def modulo(x, y, kind, s=1.0, extra=""):
    base = R(-22, -16, 44, 32, "#151B2B", 5, f'stroke="{INK}" stroke-width="1.2"') + C(12, -9, 3.2, "#E8DCC0") + C(12, 9, 3.2, "#E8DCC0")
    p = {
        "boton": R(-17, -10, 20, 20, "#2F3747", 3) + C(-7, 0, 7, "#F5C518", 'stroke="#C99A00" stroke-width="1.5"'),
        "tactil": "".join(C(-7 + dx, dy, 4.5, "#E9DCC3") for dx, dy in [(-4, -4), (4, -4), (-4, 4), (4, 4), (0, 0)]),
        "zumbador": C(-6, 0, 10, "#0A0D14") + C(-6, 0, 6.5, "#232A38") + C(-6, 0, 1.8, "#0A0D14"),
        "pot": R(-16, -9, 18, 18, "#C9CED8", 2) + C(-7, 0, 7, "#F28C28") + R(-8, -7, 2, 6, "#fff", 1),
        "vapor": "".join(f'<polygon points="{" ".join(f"{-6+r*math.cos(a*math.pi/3):.1f},{r*math.sin(a*math.pi/3):.1f}" for a in range(6))}" fill="{"#E8C766" if r == 11 else "none"}" stroke="#8A6B12" stroke-width="1"/>' for r in (11, 7, 3)),
        "joy": C(-6, 0, 12, "#2F3747") + C(-6, 0, 8, "#0A0D14") + C(-8, -2, 3, "#3B4458"),
        "ir": R(-14, -7, 9, 12, "#0A0D14", 2) + C(-9.5, -4, 3, "#2F3747"),
        "led": C(-6, 0, 8, "#FFD43B", 'stroke="#E0B000" stroke-width="1.5"'),
    }
    if kind == "ultra":
        u = R(-32, -14, 64, 28, "#2363C9", 4, f'stroke="{INK}" stroke-width="1.2"')
        for cx in (-16, 16):
            u += C(cx, 0, 11, "#C9CED8", 'stroke="#8E96A6" stroke-width="1.5"') + C(cx, 0, 7.5, "#3B4458")
        return G(x, y, u + extra, s)
    return G(x, y, base + p[kind] + extra, s)


def mando_ir(x, y, s=1.0, rot=-12):
    o = R(-12, -26, 24, 52, "#151B2B", 6, f'stroke="{INK}" stroke-width="1.2"') + C(0, -14, 3, COL["red"])
    for dx, dy in [(0, -6), (0, 6), (-6, 0), (6, 0)]:
        o += C(dx, -14 + dy * .9, 2.6, COL["blue"])
    for r in range(3):
        for c in range(3):
            o += C(-6 + c * 6, 2 + r * 7, 2.2, "#E9ECF2")
    return G(x, y, o, s, rot)


def servo(x, y, s=1.0, kind="360", ang=0, brazo=True):
    body = "#2D7FF9" if kind == "360" else "#9AA3B2"
    o = R(-20, -12, 40, 24, body, 4, f'stroke="{INK}" stroke-width="1.2"') + R(-26, -4, 52, 8, body, 3, f'stroke="{INK}" stroke-width="1"')
    arm = (R(-3, -22, 6, 24, "#F4F6FA", 3, f'stroke="{INK}" stroke-width="1"') if brazo else "")
    o += C(-8, -2, 6, "#1d3b6b" if kind == "360" else "#5b6375") + G(-8, -2, arm, 1, ang)
    o += T(6, 8, "360°" if kind == "360" else "270°", 6.5, "#fff")
    return G(x, y, o, s)


def flecha_giro(x, y, r=14, col="#E5484D", s=1.0):
    return G(x, y, P(f"M{r} 0 A {r} {r} 0 1 1 {r*.2:.1f} {-r*.98:.1f}", stroke=col, w=2.6) + P(f"M{r*.2-4:.1f} {-r-4:.1f} l6 4 l-6 4", stroke=col, w=2.6), s)


# ------------------------------------------------------------------ personas
def persona(x, y, s=1.0, i=0, boca="sonrisa", pelo="corto", brazo=None):
    sk, hr, sh = SKIN[i % 5], HAIR[(i * 2 + 1) % 5], SHIRT[(i * 5 + 1) % 6]
    o = P("M-33 62C-33 34-20 25 0 25S33 34 33 62z", fill=sh, w=2)
    if brazo == "arriba":
        o += P("M22 34 L40 6", stroke=sh, w=9) + C(41, 4, 6, sk, f'stroke="{INK}" stroke-width="1.5"')
    elif brazo == "señala":
        o += P("M24 38 L52 30", stroke=sh, w=9) + C(54, 29, 5.5, sk, f'stroke="{INK}" stroke-width="1.5"')
    o += R(-7, 12, 14, 18, sk, 5)
    if pelo == "largo":
        o += R(-20, -8, 40, 36, hr, 12)
    o += C(0, 0, 18, sk, f'stroke="{INK}" stroke-width="1.5"')
    if pelo == "coleta":
        o += C(20, -6, 8, hr)
    o += P("M-18-6C-18-28 18-28 18-6C8-14-8-14-18-6z", fill=hr, stroke=hr, w=1)
    o += C(-6, 2, 2.1, INK) + C(6, 2, 2.1, INK)
    o += {"sonrisa": P("M-5 9q5 4 10 0", w=1.8), "o": C(0, 10, 3, INK), "risa": P("M-6 8q6 7 12 0z", fill="#fff", w=1.6),
          "duda": P("M-5 10h10", w=1.8)}[boca]
    return G(x, y, o, s)


# ------------------------------------------------------------------ máquinas (siluetas de LEGO Technic)
VIGA = "#9AA3B2"


def viga(x1, y1, x2, y2, col=VIGA, w=8):
    return P(f"M{x1} {y1}L{x2} {y2}", stroke=INK, w=w + 2.4) + P(f"M{x1} {y1}L{x2} {y2}", stroke=col, w=w)


def maquina(k, x, y, s=1.0, t=0):
    o = ""
    if k == "balancin":
        a = -14 if t == 0 else 14
        o = viga(-8, 30, 0, 0) + viga(8, 30, 0, 0) + G(0, 0, viga(-60, 0, 60, 0, "#F28C28") + C(-56, -10, 9, "#E5484D") + C(56, -10, 9, "#2D7FF9"), 1, a) + C(0, 0, 5, "#fff", f'stroke="{INK}" stroke-width="1.5"')
    elif k == "mezclador":
        o = viga(-30, 30, -20, 0) + viga(30, 30, 20, 0) + G(0, -6, P("M-28 -14 L28 -22 L22 22 L-22 22z", fill="#F28C28", w=2) + P("M-18 0 h30", stroke="#fff", w=3), 1, -18) + flecha_giro(0, -6, 30, "#E5484D")
    elif k == "molino":
        o = viga(-10, 40, 0, -10) + viga(10, 40, 0, -10) + G(0, -12, "".join(G(0, 0, R(-4, -44, 8, 40, "#F4F6FA", 2, f'stroke="{INK}" stroke-width="1.5"'), 1, a) for a in (0, 90, 180, 270)) + C(0, 0, 6, "#E5484D", f'stroke="{INK}" stroke-width="1.5"'), 1, 20)
    elif k == "noria":
        o = viga(-30, 50, 0, 0) + viga(30, 50, 0, 0) + C(0, 0, 40, "none", f'stroke="{INK}" stroke-width="4"') + C(0, 0, 40, "none", 'stroke="#2D7FF9" stroke-width="2.5"')
        for i in range(6):
            a = i * math.pi / 3
            o += viga(0, 0, 40 * math.cos(a), 40 * math.sin(a), VIGA, 3) + R(40 * math.cos(a) - 7, 40 * math.sin(a), 14, 11, ["#E5484D", "#F5C518", "#2BB673"][i % 3], 3, f'stroke="{INK}" stroke-width="1.2"')
        o += C(0, 0, 6, "#fff", f'stroke="{INK}" stroke-width="1.5"')
    elif k == "comba":
        o = viga(-60, 30, -60, -10) + viga(60, 30, 60, -10) + P("M-60 -10 C -30 50 30 50 60 -10", stroke="#E5484D", w=3) + C(-60, -10, 5, "#fff", f'stroke="{INK}" stroke-width="1.5"')
    elif k == "rompedor":
        o = viga(-40, 30, -40, -20) + G(-40, -20, viga(0, 0, 60, 10, "#F28C28") + R(52, 6, 18, 22, "#5b6375", 3, f'stroke="{INK}" stroke-width="1.5"'), 1, 10 if t == 0 else -20) + C(-40, -20, 5, "#fff", f'stroke="{INK}" stroke-width="1.5"') + R(-10, 30, 70, 6, "#c9a26b")
    elif k == "cinta":
        o = R(-70, -8, 140, 16, "#2b3445", 8) + C(-62, 0, 7, VIGA, f'stroke="{INK}" stroke-width="1.5"') + C(62, 0, 7, VIGA, f'stroke="{INK}" stroke-width="1.5"') + viga(-50, 8, -54, 36) + viga(50, 8, 54, 36) + R(-20, -26, 22, 18, "#F5C518", 3, f'stroke="{INK}" stroke-width="1.5"') + P("M20 -18 h24 m-6 -5 l6 5 l-6 5", stroke="#E5484D", w=2.6)
    elif k == "grua":
        o = viga(0, 50, 0, -40) + viga(-30, -40, 70, -40, "#F5C518") + R(-34, -36, 16, 14, "#5b6375", 2) + P("M50 -40 V 0", stroke=INK, w=1.5) + P("M44 0 h12 v6 q-6 6 -12 0z", fill="#9AA3B2", w=1.5) + R(-22, 46, 44, 10, "#5b6375", 3)
    elif k == "barrera":
        a = -60 if t else 0
        o = R(-8, -10, 16, 46, "#E5484D", 3, f'stroke="{INK}" stroke-width="1.5"') + G(0, -4, R(0, -4, 90, 8, "#fff", 3, f'stroke="{INK}" stroke-width="1.5"') + "".join(R(12 + i * 20, -4, 10, 8, "#E5484D") for i in range(4)), 1, a) + C(0, -4, 4, "#fff", f'stroke="{INK}" stroke-width="1.5"')
    return G(x, y, o, s)


def coche(x, y, s=1.0, col="#2D7FF9"):
    return G(x, y, P("M-34 6 L-30 -8 L-16 -18 L14 -18 L26 -8 L34 -6 L34 8 L-34 8z", fill=col, w=2) + R(-12, -15, 12, 8, "#dff0fb", 2) + R(4, -15, 10, 8, "#dff0fb", 2) + C(-20, 9, 7, INK) + C(20, 9, 7, INK) + C(-20, 9, 3, "#ccc") + C(20, 9, 3, "#ccc"), s)


def dado(x, y, n=5, s=1.0):
    pts = {1: [(0, 0)], 2: [(-6, -6), (6, 6)], 3: [(-6, -6), (0, 0), (6, 6)], 4: [(-6, -6), (6, -6), (-6, 6), (6, 6)],
           5: [(-6, -6), (6, -6), (0, 0), (-6, 6), (6, 6)], 6: [(-6, -6), (6, -6), (-6, 0), (6, 0), (-6, 6), (6, 6)]}[n]
    return G(x, y, R(-13, -13, 26, 26, "#fff", 5, f'stroke="{INK}" stroke-width="2"') + "".join(C(a, b, 2.4, INK) for a, b in pts), s, 12)


def cohete(x, y, s=1.0):
    return G(x, y, P("M0 -34 C 12 -20 12 10 8 18 L-8 18 C -12 10 -12 -20 0 -34z", fill="#F4F6FA", w=2) + C(0, -8, 5, "#7FD3FF", f'stroke="{INK}" stroke-width="1.5"') + P("M-8 6 L-18 22 L-8 18z", fill=COL["red"], w=1.5) + P("M8 6 L18 22 L8 18z", fill=COL["red"], w=1.5) + P("M-6 20 Q 0 40 6 20z", fill="#F5C518", w=1.5), s, 20)


def cronometro(x, y, s=1.0):
    return G(x, y, C(0, 0, 16, "#fff", f'stroke="{INK}" stroke-width="2"') + R(-3, -22, 6, 5, INK) + P("M0 0 L0 -10 M0 0 L7 4", w=2.2), s)


def wifi(x, y, s=1.0, col="#2D7FF9"):
    return G(x, y, "".join(P(f"M{-r} {-r*.2:.1f} Q 0 {-r*1.1:.1f} {r} {-r*.2:.1f}", stroke=col, w=3) for r in (8, 15, 22)) + C(0, 4, 3, col), s)


def movil(x, y, s=1.0, txt="GIRA"):
    return G(x, y, R(-14, -26, 28, 52, "#151B2B", 5) + R(-11, -20, 22, 38, "#dff0fb", 2) + T(0, 2, txt, 6), s)


# ------------------------------------------------------------------ escena completa
def svg(contenido, alt, fondo_k="aula"):
    return (f'<svg viewBox="0 0 320 190" role="img" aria-label="{alt}" xmlns="http://www.w3.org/2000/svg">'
            '<clipPath id="m"><rect width="320" height="190" rx="14"/></clipPath>'
            f'<g clip-path="url(#m)">{fondo(fondo_k)}{contenido}</g></svg>')
