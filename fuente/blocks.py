"""Mini-lenguaje para escribir programas de MicroBlocks una sola vez y obtener:
- el HTML con los bloques en español (mismo marcado que Descifrando CoCube),
- el texto GP para el proyecto .ubp que se abre en MicroBlocks."""
import html as _h

CTRL, VAR, OPS, DISP, KIOT, TIME, LIST = "#D18C25", "#D3732A", "#479D1D", "#4852BF", "#1E997A", "#9F42A5", "#C44E6B"
SQ = {"in": "#0070ff", "an": "#ff0000", "joy": "#00c612", "dist": "#fff000", "s270": "#C0C0C0", "s360": "#FFA500"}
NOTAS = {"do": "c", "re": "d", "mi": "e", "fa": "f", "sol": "g", "la": "a", "si": "b"}


# ------------------------------------------------------------------ argumentos
class A:
    pass


class N(A):
    def __init__(s, v): s.v = v
    def html(s): return f'<span class="mb-num">{s.v}</span>'
    def gp(s): return str(s.v)


class S(A):
    def __init__(s, v): s.v = v
    def html(s): return f'<span class="mb-str">{_h.escape(str(s.v))}</span>'
    def gp(s): return "'" + str(s.v).replace("'", "''") + "'"


class M(A):
    """Menú desplegable: texto visible y valor GP."""
    def __init__(s, ver, gp=None): s.ver, s.g = ver, (gp if gp is not None else ver)
    def html(s): return f'<span class="mb-menu">{_h.escape(str(s.ver))} ▾</span>'
    def gp(s): return str(s.g) if isinstance(s.g, (int, float)) or str(s.g).lstrip("-").isdigit() else "'" + str(s.g) + "'"


class Bool(A):
    def __init__(s, v): s.v = v
    def html(s): return f'<span class="mb-bool {"on" if s.v else "off"}"></span>'
    def gp(s): return "(booleanConstant " + ("true" if s.v else "false") + ")"


class V(A):
    def __init__(s, n): s.n = n
    def html(s): return f'<span class="mb-rep" style="background-color:{VAR}"><span class="mb-t">{s.n}</span></span>'
    def gp(s): return s.n


def _arg(x):
    if isinstance(x, A):
        return x
    if isinstance(x, bool):
        return Bool(x)
    if isinstance(x, (int, float)):
        return N(x)
    return S(x)


class R(A):
    """Reportero (bloque redondeado o hexagonal)."""
    def __init__(s, op, *args):
        s.op, s.args = op, [_arg(a) for a in args]

    def parts(s):
        sp = REP[s.op]
        return sp

    def html(s):
        col, tpl, hexa, sq = REP[s.op]
        inner = _fill(tpl, s.args, sq)
        return f'<span class="mb-rep{" mb-hex" if hexa else ""}" style="background-color:{col}">{inner}</span>'

    def gp(s):
        g = REPGP.get(s.op, s.op)
        if g in ("and", "or"):
            return f"({g} {s.args[0].gp()} {s.args[1].gp()})"
        if g in INFIX:
            return f"({s.args[0].gp()} {g} {s.args[1].gp()})"
        name = g if g.replace("_", "").isalnum() else f"'{g}'"
        return "(" + " ".join([name] + [a.gp() for a in s.args]) + ")"


INFIX = {"+", "-", "*", "/", ">", "<", "==", "and", "or", "%", "<=", ">="}


def op(a, sym, b):
    return R({"+": "+", "-": "-", "*": "×", "/": "/", ">": ">", "<": "<", "=": "==", "y": "and", "o": "or"}.get(sym, sym), a, b)


def no(x): return R("not", x)
def azar(a, b): return R("random", a, b)


# color, plantilla, hexagonal, cuadradito de color de la librería
REP = {
    "+": (OPS, ["_", "+", "_"], False, None), "-": (OPS, ["_", "−", "_"], False, None),
    "×": (OPS, ["_", "×", "_"], False, None), "/": (OPS, ["_", "/", "_"], False, None),
    ">": (OPS, ["_", ">", "_"], True, None), "<": (OPS, ["_", "<", "_"], True, None),
    "==": (OPS, ["_", "=", "_"], True, None), "and": (OPS, ["_", "y", "_"], True, None),
    "or": (OPS, ["_", "o", "_"], True, None), "not": (OPS, ["no", "_"], True, None),
    "random": (OPS, ["número al azar entre", "_", "y", "_"], False, None),
    "abs": (OPS, ["valor absoluto de", "_"], False, None),
    "timer": (TIME, ["cronómetro"], False, None), "millisOp": (TIME, ["milisegundos"], False, None),
    "eng buttonPressed": (KIOT, ["¿botón presionado?", "_"], False, SQ["in"]),
    "eng touching": (KIOT, ["¿tocando?", "_"], False, SQ["in"]),
    "eng receiveIRCode": (KIOT, ["recibe el código IR", "_"], False, SQ["in"]),
    "eng potentiometer": (KIOT, ["potenciómetro", "_"], False, SQ["an"]),
    "eng steam": (KIOT, ["vapor", "_"], False, SQ["an"]),
    "eng joystick": (KIOT, ["joystick", "_"], False, SQ["joy"]),
    "eng distance": (KIOT, ["distancia (cm) puerto", "_"], False, SQ["dist"]),
    "getIPAddress": (KIOT, ["dirección IP"], False, None),
    "[net:httpServerGetRequest]": (KIOT, ["petición HTTP al servidor datos binarios", "_", "puerto", "_"], False, None),
    "size": (LIST, ["tamaño de", "_"], False, None),
}
REPGP = {"×": "*", "random": "random", "abs": "abs"}


def _fill(tpl, args, sq=None):
    out, i, on = [], 0, False
    if sq:
        out.append(f'<i class="mb-sq" style="background:{sq}"></i>')
    for t in tpl:
        if t == "_":
            out.append(args[i].html() if i < len(args) else ""); i += 1
        elif t.startswith("?"):          # trozo opcional: solo si quedan argumentos
            on = i < len(args)
            if on:
                out.append(f'<span class="mb-t">{t[1:]}</span>')
        elif t.startswith("!"):          # cierre del trozo opcional
            if on:
                out.append(f'<span class="mb-t">{t[1:]}</span>')
        else:
            out.append(f'<span class="mb-t">{t}</span>')
    return "".join(out)


# ------------------------------------------------------------------ bloques de orden
# op: (color, plantilla, cuadradito)
CMD = {
    "whenStarted": (CTRL, ["al empezar"], None),
    "waitMillis": (CTRL, ["espera", "_", "milisegundos"], None),
    "waitUntil": (CTRL, ["espera hasta que", "_"], None),
    "sayIt": (DISP, ["di", "_*"], None),
    "scroll_text": (DISP, ["anima el texto", "_"], None),
    "=": (VAR, ["asigna a", "_", "el valor", "_"], None),
    "+=": (VAR, ["aumenta", "_", "en", "_"], None),
    "resetTimer": (TIME, ["reinicia cronómetro"], None),
    "eng play note": (KIOT, ["toca la nota", "_", "octava", "_", "durante", "_", "puerto", "_"], SQ["in"]),
    "eng servoToDegrees": (KIOT, ["pon el servo", "_", "a", "_", "grados (0 a 270)"], SQ["s270"]),
    "eng servoToSpeed": (KIOT, ["pon el servo", "_", "a la velocidad", "_", "(0 a 100)", "_", "?durante", "_", "!segundos"], SQ["s360"]),
    "eng stopServo": (KIOT, ["deten servo", "_"], SQ["s360"]),
    "attach buzzer to pin": (DISP, ["inicializa zumbador en el pin", "_"], None),
    "play frequency": (DISP, ["toca la frecuencia", "_", "durante", "_", "ms"], None),
    "wifiConnect": (KIOT, ["conéctate a la wifi", "_", "con contraseña", "_"], None),
    "[net:respondToHttpRequest]": (KIOT, ["responde", "_", "a la petición HTTP con contenido", "_"], None),
}
C_BLOCKS = {"forever": ["por siempre"], "repeat": ["repite", "_", "veces"], "repeatUntil": ["repite hasta que", "_"],
            "if": ["si", "_"]}


class B:
    def __init__(s, op, *args, body=None, sino=None):
        s.op, s.args, s.body, s.sino = op, [_arg(a) if not isinstance(a, list) else a for a in args], body, sino

    # ---- HTML
    def html(s):
        if s.op in C_BLOCKS:
            line = _fill(C_BLOCKS[s.op], s.args)
            h = (f'<div class="mb-blk mb-c" style="background-color:{CTRL}"><div class="mb-line">{line}</div>'
                 f'<div class="mb-in">{"".join(b.html() for b in (s.body or []))}</div>')
            if s.sino is not None:
                h += (f'<div class="mb-line"><span class="mb-t">si no</span></div>'
                      f'<div class="mb-in">{"".join(b.html() for b in s.sino)}</div>')
            return h + '<div class="mb-end"></div></div>'
        col, tpl, sq = CMD[s.op]
        if "_*" in tpl:  # número variable de huecos
            tpl = [t for t in tpl if t != "_*"] + ["_"] * len(s.args)
        args = s.args
        if s.op in ("=", "+="):
            args = [M(s.args[0].n)] + s.args[1:]
        line = _fill(tpl, args, sq)
        if s.op == "whenStarted":
            return f'<div class="mb-blk mb-hat" style="background-color:{col}"><i class="mb-cap"></i><div class="mb-line">{line}</div></div>'
        return f'<div class="mb-blk" style="background-color:{col}"><div class="mb-line">{line}</div></div>'

    # ---- GP
    def gp(s, ind=0):
        p = "  " * ind
        if s.op == "forever":
            return f"{p}forever {{\n{_gpl(s.body, ind + 1)}{p}}}\n"
        if s.op == "repeat":
            return f"{p}repeat {s.args[0].gp()} {{\n{_gpl(s.body, ind + 1)}{p}}}\n"
        if s.op == "repeatUntil":
            return f"{p}repeatUntil {s.args[0].gp()} {{\n{_gpl(s.body, ind + 1)}{p}}}\n"
        if s.op == "if":
            t = f"{p}if {s.args[0].gp()} {{\n{_gpl(s.body, ind + 1)}{p}}}"
            if s.sino is not None:
                t += f" else {{\n{_gpl(s.sino, ind + 1)}{p}}}"
            return t + "\n"
        if s.op in ("=", "+="):
            return f"{p}{s.args[0].gp()} {s.op} {s.args[1].gp()}\n"
        name = s.op if s.op.replace("_", "").isalnum() else f"'{s.op}'"
        return p + " ".join([name] + [a.gp() for a in s.args]) + "\n"


def _gpl(bl, ind):
    return "".join(b.gp(ind) for b in (bl or []))


# ------------------------------------------------------------------ atajos
def al_empezar(): return B("whenStarted")
def siempre(*b): return B("forever", body=list(b))
def repite(n, *b): return B("repeat", n, body=list(b))
def repite_hasta(c, *b): return B("repeatUntil", c, body=list(b))
def si(c, *b, sino=None): return B("if", c, body=list(b), sino=sino)
def espera(ms): return B("waitMillis", ms)
def espera_hasta(c): return B("waitUntil", c)
def di(*a): return B("sayIt", *a)
def texto(t): return B("scroll_text", t)
def asigna(v, x): return B("=", V(v), x)
def aumenta(v, x): return B("+=", V(v), x)


def nota(n, octava=0, ms=300, puerto=6):
    return B("eng play note", M(n, "nt;" + NOTAS[n]), octava, ms, M(puerto, puerto))


def P(n): return M(n, n)                       # menú de puerto
SERVO1, SERVO2 = M("1 (io33)"), M("2 (io32)")
HOR, ANTI = M("sentido horario", "kiot;clockwise"), M("sentido antihorario", "kiot;counter-clockwise")


def servo_vel(v, sentido=None, seg=None, servo=None):
    a = [servo or SERVO1, v, sentido or HOR] + ([seg] if seg is not None else [])
    return B("eng servoToSpeed", *a)


def servo_para(servo=None): return B("eng stopServo", servo or SERVO1)
def servo_grados(g, servo=None): return B("eng servoToDegrees", servo or SERVO1, g)
def boton(p=2): return R("eng buttonPressed", P(p))
def tocando(p=2): return R("eng touching", P(p))
def ir(p=2): return R("eng receiveIRCode", P(p))
def pot(p=7): return R("eng potentiometer", P(p))
def vapor(p=7): return R("eng steam", P(p))
def joy(eje): return R("eng joystick", M(eje))
def distancia(p=9): return R("eng distance", P(p))
def crono(): return R("timer")


# ------------------------------------------------------------------ programa
class Prog:
    def __init__(s, scripts, variables=(), libs=("eng",), red=False):
        s.scripts, s.variables, s.libs, s.red = scripts, list(variables), set(libs), red

    def html(s, which=None):
        sc = s.scripts if which is None else [s.scripts[i] for i in which]
        return '<div class="mb-prog">' + "".join(
            '<div class="mb-script">' + "".join(b.html() for b in script) + "</div>" for script in sc) + "</div>"

    def gp_main(s, desc):
        head = ["module main", "author 'Pablo Moraga · Robótica con kidsIOT'", "version 1 0 ", f"description '{desc}'"]
        if s.variables:
            head.append("variables " + " ".join(s.variables) + " ")
        body = []
        y = 40
        for i, script in enumerate(s.scripts):
            body.append(f"script 40 {y} {{\n" + "".join(b.gp() for b in script) + "}\n")
            y += 60 + 36 * sum(_count(b) for b in script)
        return "\n".join(head) + "\n\n" + "\n".join(body)


def _count(b):
    return 1 + sum(_count(x) for x in (b.body or [])) + sum(_count(x) for x in (b.sino or [])) + (1 if b.body is not None else 0)


def frag(*blocks):
    """Trozo de programa para un paso: uno o varios bloques sueltos."""
    return '<div class="mb-prog"><div class="mb-script">' + "".join(b.html() for b in blocks) + "</div></div>"
