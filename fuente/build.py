#!/usr/bin/env python3
"""Genera la web «Robótica con kidsIOT» (estilo Descifrando CoCube) en /home/claude/kx/docs."""
import os, shutil, json, glob, re, html, hashlib
from blocks import *
import escenas as E
import c_actividades as CA, c_retos as CR, c_taller as CT
import paginas as PG

ROOT = "/home/claude/kx/docs"
URL = "https://pablomoraga.github.io/roboticakidsiot/"
CC = "/home/claude/cc/docs"
OLD = "/home/claude/rk_old"
LIBS = "/home/claude/kx/libs"
VER = "1"

# ------------------------------------------------------------------ iconos (trazo, 24×24)
ICO = {
    "casa": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
    "trofeo": '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H4.5c0 3 1.5 4.5 3.7 4.7M16 6h3.5c0 3-1.5 4.5-3.7 4.7M12 13v4M8 21h8M9.5 17h5v4h-5z"/>',
    "reloj": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "gente": '<circle cx="9" cy="8" r="3"/><path d="M3.5 20c0-3.5 2.5-6 5.5-6s5.5 2.5 5.5 6"/><circle cx="17" cy="9" r="2.4"/><path d="M15.5 14.3c3 0 5 2.2 5 5.2"/>',
    "placa": '<rect x="3" y="5" width="18" height="14" rx="2"/><rect x="9" y="9.5" width="6" height="5" rx="1"/><path d="M6 8h1M17 8h1M6 16h1M17 16h1"/>',
    "objetivo": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
    "caja": '<path d="M3 7.5l9-4.5 9 4.5v9l-9 4.5-9-4.5z"/><path d="M3 7.5l9 4.5 9-4.5M12 12v9"/>',
    "ordenador": '<rect x="4.5" y="5" width="15" height="10" rx="1.5"/><path d="M2 18.5h20"/>',
    "cable": '<path d="M5 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM19 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4z"/><path d="M6.5 15.5L17.5 8.5"/>',
    "bloques": '<rect x="3" y="4" width="12" height="6" rx="1.5"/><rect x="6" y="14" width="15" height="6" rx="1.5"/><path d="M9 10v4"/>',
    "pistas": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
    "sol": '<path d="M5 12l4 4 10-10"/>',
    "reto": '<path d="M4 20l5-12 4 6 3-4 4 10z"/>',
    "docente": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.7 9 2.7 12 0v-5M22 9v5"/>',
    "ojo": '<path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4.5M12 17.2v.3"/>',
    "idea": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
    "abrir": '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "descarga": '<path d="M12 4v11M7 10l5 5 5-5M4 20h16"/>',
    "libro": '<path d="M4 4.5A1.5 1.5 0 0 1 5.5 3H20v15H5.5A1.5 1.5 0 0 0 4 19.5z"/><path d="M4 19.5A1.5 1.5 0 0 0 5.5 21H20v-3"/>',
    "bicho": '<ellipse cx="12" cy="13" rx="5" ry="6.5"/><path d="M12 6.5V20M7 10H3.5M7 15H3M17 10h3.5M17 15h4M9 5L7.5 3M15 5l1.5-2"/>',
    "llave": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18v3h3l6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
    "engranaje": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
    "lupa": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    "nota": '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    "sensor": '<path d="M12 12m-2 0a2 2 0 1 0 4 0 2 2 0 1 0-4 0M7.8 7.8a6 6 0 0 0 0 8.4M16.2 7.8a6 6 0 0 1 0 8.4M5 5a10 10 0 0 0 0 14M19 5a10 10 0 0 1 0 14"/>',
    "motor": '<circle cx="12" cy="12" r="8"/><path d="M12 4v4M12 16v4M4 12h4M16 12h4"/>',
    "juego": '<rect x="2.5" y="7" width="19" height="11" rx="5"/><path d="M7 11v3M5.5 12.5h3M15.5 11.5h.01M18 13.5h.01"/>',
    "pantalla": '<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M7 21h10M12 17v4"/>',
    "ciencia": '<path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7 15h10"/>',
    "check": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 12l3 3 5-6"/>',
    "calendario": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "mano": '<path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V12M11 11V4a1.5 1.5 0 0 1 3 0v7M14 11V5.5a1.5 1.5 0 0 1 3 0V14a7 7 0 0 1-7 7c-2.5 0-4-1-5.5-3L2 14.5a1.5 1.5 0 0 1 2.3-1.9L8 16"/>',
}


def ico(n, s=18, cls="ico"):
    return (f'<svg class="{cls}" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO[n]}</svg>')


RUEDA = ('<span class="rueda"><svg viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" '
         'd="M39.9 13.4L41.5 0.7L58.5 0.7L60.1 13.4L68.7 16.9L78.9 9.2L90.8 21.1L83.1 31.3L86.6 39.9L99.3 41.5L99.3 58.5L86.6 60.1L83.1 68.7L90.8 78.9L78.9 90.8L68.7 83.1L60.1 86.6L58.5 99.3L41.5 99.3L39.9 86.6L31.3 83.1L21.1 90.8L9.2 78.9L16.9 68.7L13.4 60.1L0.7 58.5L0.7 41.5L13.4 39.9L16.9 31.3L9.2 21.1L21.1 9.2L31.3 16.9ZM50 31a19 19 0 1 0 0 38a19 19 0 1 0 0-38Z"/></svg></span>')
MARCA = f'Robótica{RUEDA} con <em class="lapiz">kidsIOT</em>'
LAPIZ = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="lapiz" x="-5%" y="-10%" width="110%" height="120%">'
         '<feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.2"/></filter></svg>')

EDAD = {"8": "8–10 años", "10": "10–12 años", "12": "12–13 años"}
TIPO = {"pantalla": ("Pantalla", "pantalla"), "sonido": ("Sonido", "nota"), "sensor": ("Sensores", "sensor"),
        "juego": ("Juegos", "juego"), "motor": ("Motores", "motor"), "maquina": ("Máquinas", "engranaje")}
MODN = {"boton": "Botón", "tactil": "Sensor táctil", "zumbador": "Zumbador", "pot": "Potenciómetro", "vapor": "Sensor de vapor",
        "joy": "Joystick", "ultra": "Ultrasonidos", "ir": "Receptor IR y mando", "s360": "Servo de 360°", "s270": "Servo de 270°"}
MODIMG = {"boton": "mod-boton", "tactil": "mod-tactil", "zumbador": "mod-zumbador", "pot": "mod-potenciometro", "vapor": "mod-vapor",
          "joy": "mod-joystick", "ultra": "mod-ultrasonidos", "ir": "mod-receptor-ir", "s360": "mod-servo360", "s270": "mod-servo270"}
estrellas = lambda d: "★" * d + "☆" * (3 - d)

# ------------------------------------------------------------------ navegación
NAV = [
    ("empezar", "01", "Para empezar", [("index", "Presentación"), ("preparar", "Preparar la sesión"), ("conectar", "Conectar la placa"), ("como-usar", "Cómo están hechas las actividades")]),
    ("conoce", "02", "Conoce kidsIOT", [("index", "Presentación"), ("la-placa", "La placa y sus puertos"), ("modulos", "Sensores y actuadores"), ("servos", "Los dos servos"), ("el-kit", "Las piezas del kit")]),
    ("microblocks", "03", "Conoce MicroBlocks", [("index", "Presentación"), ("biblioteca", "La biblioteca KidsIOT"), ("espia", "El truco del espía"), ("bloques", "Los bloques que más se usan"), ("guardar", "Guardar y compartir")]),
    ("comenzamos", "04", "Comenzamos", None),
    ("retos", "05", "Retos", None),
    ("experto", "06", "Modo experto", [("index", "Presentación"), ("calibra", "Calibra tus sensores"), ("noria-conectada", "La noria conectada"), ("maquina-feria", "Tu máquina de feria")]),
    ("taller", "07", "Taller de 10 sesiones", None),
    ("saber", "08", "Para saber más", [("index", "Presentación"), ("revision", "Revisión de programas y montajes"), ("placa-por-dentro", "La placa por dentro"),
                                     ("software", "Software y bibliotecas"), ("conexiones-retos", "Conexiones de los retos"), ("problemas", "Problemas frecuentes"),
                                     ("metodologia", "Metodología y evaluación"), ("diario", "Diario de ingeniería"), ("recursos", "Recursos y créditos")]),
]
TOP = [("actividades.html", "Buscar"), ("empezar/index.html", "Empezar"), ("conoce/index.html", "kidsIOT"), ("microblocks/index.html", "MicroBlocks"),
       ("comenzamos/index.html", "Comenzamos"), ("retos/index.html", "Retos"), ("experto/index.html", "Experto"), ("taller/index.html", "Taller"), ("saber/index.html", "Saber más")]


def side_lists():
    out = {}
    for sec, num, tit, pages in NAV:
        if sec == "comenzamos":
            sub = [("index", "Presentación", None)]
            for g, gt, _ in CA.GRUPOS:
                sub.append((None, gt, [(a["slug"], f'{a["n"]:02d} · {a["titulo"]}') for a in CA.ACT if a["grupo"] == g]))
            out[sec] = sub
        elif sec == "retos":
            out[sec] = [("index", "Presentación", None), (None, "Máquinas del kit", [(r["slug"], f'{r["n"]:02d} · {r["titulo"]}') for r in CR.RETOS if not r.get("nueva")]),
                        (None, "Transforma tu máquina", [(r["slug"], f'{r["n"]:02d} · {r["titulo"]}') for r in CR.RETOS if r.get("nueva")]),
                        ("mejoras", "Mejoras de montaje", None)]
        elif sec == "taller":
            out[sec] = [("index", "Presentación", None), ("guia", "Guía para quien dinamiza", None),
                        (None, "Las 10 sesiones", [(s["slug"], f'{s["n"]:02d} · {s["titulo"]}') for s in CT.S]), ("pasaporte", "Pasaporte e insignias", None)]
        else:
            out[sec] = [(p, t, None) for p, t in pages]
    return out


SIDE = side_lists()


def orden():
    """Lista ordenada de todas las páginas (sección/slug, título) para anterior/siguiente."""
    o = []
    for sec, num, tit, _ in NAV:
        for slug, t, kids in SIDE[sec]:
            if kids:
                o += [(f"{sec}/{k}", kt) for k, kt in kids]
            else:
                o.append((f"{sec}/{slug}", t if slug != "index" else tit))
    return o


ORDEN = orden()


def side(cur):
    h = [f'<nav class="side" aria-label="Contenidos"><a class="side-home" href="../index.html">{ico("casa", 16)} Inicio</a>']
    csec = cur.split("/")[0]
    for sec, num, tit, _ in NAV:
        h.append(f'<details{" open" if sec == csec else ""}><summary><span class="num">{num}</span> {tit}</summary><ul>')
        for slug, t, kids in SIDE[sec]:
            if kids:
                op = any(f"{sec}/{k}" == cur for k, _ in kids)
                h.append(f'<li><details{" open" if op else ""}><summary>{t}</summary><ul>' + "".join(
                    f'<li><a href="../{sec}/{k}.html"{" class=\"on\"" if f"{sec}/{k}" == cur else ""}>{kt}</a></li>' for k, kt in kids) + "</ul></details></li>")
            else:
                h.append(f'<li><a href="../{sec}/{slug}.html"{" class=\"on\"" if f"{sec}/{slug}" == cur else ""}>{t}</a></li>')
        h.append("</ul></details>")
    return "".join(h) + "</nav>"


def pn(cur):
    keys = [k for k, _ in ORDEN]
    if cur not in keys:
        return ""
    i = keys.index(cur)
    a = f'<a class="pn-prev" href="../{ORDEN[i-1][0]}.html">← {ORDEN[i-1][1]}</a>' if i > 0 else "<span></span>"
    b = f'<a class="pn-next" href="../{ORDEN[i+1][0]}.html">{ORDEN[i+1][1]} →</a>' if i + 1 < len(ORDEN) else ""
    return f'<div class="pn">{a}{b}</div>'


def shell(path, title, desc, body, raiz="../", side_html=None, scripts=("datos", "app")):
    cur_top = path.split("/")[0] + "/index.html" if "/" in path else ""
    top = "".join(f'<a href="{raiz}{h}"{" class=\"on\"" if h.split("/")[0] == path.split("/")[0] and "/" in path else ""}>{t}</a>' for h, t in TOP)
    layout = f'<div class="layout with-side">{side_html}<main id="contenido">' if side_html else '<div class="layout home"><main id="contenido">'
    full = "Robótica con kidsIOT" if title == "Robótica con kidsIOT" else f"{title} · Robótica con kidsIOT"
    return (f'<!DOCTYPE html><html lang="es" data-raiz="{raiz}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(full)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{URL}{path}">'
            f'<meta name="author" content="Pablo Moraga"><meta property="og:type" content="website"><meta property="og:locale" content="es_ES">'
            f'<meta property="og:site_name" content="Robótica con kidsIOT"><meta property="og:image" content="{URL}img/portada.png">'
            f'<link rel="icon" href="{raiz}img/icono.svg"><link rel="stylesheet" href="{raiz}css/estilo.css?v={VER}"></head><body>'
            f'<a class="saltar" href="#contenido">Ir al contenido</a>{LAPIZ}<header class="top"><a class="brand" href="{raiz}index.html">'
            f'<img src="{raiz}img/icono.svg" alt="" width="38" height="38"><span class="brand-t">{MARCA}</span></a>'
            f'<button class="menu-btn" type="button" aria-label="Abrir el menú">☰</button><nav class="topnav">{top}</nav>'
            f'<a class="marcador" href="{raiz}insignias.html">{ico("trofeo", 20)}<b>0</b></a></header>{layout}{body}</main></div>'
            f'<footer class="foot"><p>© Pablo Moraga · Contenidos con licencia <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a> · '
            f'<a href="https://github.com/pablomoraga" target="_blank" rel="noopener">github.com/pablomoraga</a></p>'
            f'<p class="small">Material educativo independiente, sin vínculo con Kidsbits, Keyestudio ni MicroBlocks. Las instrucciones de montaje proceden de los proyectos de Innovadidactic/Keyestudio y del manual de ardutaller/franciscojose.es. '
            f'Las bibliotecas de MicroBlocks incluidas en los programas tienen licencia MPL 2.0.</p></footer>'
            + "".join(f'<script src="{raiz}js/{s}.js?v={VER}"></script>' for s in scripts) + "</body></html>")


def write(path, title, desc, body, side_on=True):
    raiz = "../" if "/" in path else ""
    cur = path[:-5]
    h = shell(path, title, desc, body + (pn(cur) if side_on else ""), raiz, side(cur) if side_on else None)
    os.makedirs(os.path.dirname(f"{ROOT}/{path}") or ROOT, exist_ok=True)
    open(f"{ROOT}/{path}", "w").write(h)


def crumbs(*items):
    return '<p class="crumbs">' + " › ".join(f'<a href="{h}">{t}</a>' for h, t in items) + "</p>"


def cab(icono, titulo):
    return f'<div class="cab">{ico(icono, 30)}<h1>{titulo}</h1></div>'


def caja(kind, titulo, cuerpo, icono=None):
    icono = icono or {"reto": "reto", "docente": "docente", "idea": "idea", "ojo": "ojo", "ciencia": "ciencia", "mejora": "llave", "error": "bicho"}.get(kind, "idea")
    return f'<div class="caja caja-{kind}"><p class="caja-t">{ico(icono, 20)}<span>{titulo}</span></p>{cuerpo}</div>'


def ul(xs, cls=None):
    return f'<ul{f" class=\"{cls}\"" if cls else ""}>' + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


def img(src, alt, w=None, cls="fig"):
    return f'<figure class="{cls}"><img src="{src}" alt="{html.escape(alt)}" loading="lazy"{f" style=\"max-width:{w}px\"" if w else ""}></figure>'


# ------------------------------------------------------------------ escenas
def escena_file(nombre, cont, alt, fondo):
    open(f"{ROOT}/img/escenas/{nombre}.svg", "w").write(E.svg(cont, alt, fondo))
    return f"img/escenas/{nombre}.svg"


def paso_i(kind, hl=()):
    """Iconito a la derecha de cada paso."""
    if kind == "m":
        inner = E.placa(64, 54, .72, "", hl=hl)
    elif kind == "j":
        inner = E.estrella(64, 54, 26)
    else:
        inner = (E.R(30, 28, 58, 18, "#D18C25", 4) + E.R(38, 48, 62, 16, "#1E997A", 4) + E.R(38, 66, 44, 16, "#4852BF", 4))
    return f'<span class="paso-i"><svg viewBox="0 0 128 108" aria-hidden="true">{inner}</svg></span>'


# ------------------------------------------------------------------ programas (.ubp)
LIBFILES = {"eng": ["KidsIOT Engineering.ubl", "Servo.ubl", "Tone.ubl", "IR Remote.ubl", "Distance (HC-SR04).ubl", "TFT.ubl", "LED Display.ubl"],
            "red": ["WiFi.ubl", "HTTP server.ubl"]}


def ubp(nombre, desc, prog):
    main = prog.gp_main(desc)
    libs = ["KidsIOT Engineering.ubl"]
    if "scroll_text" in main:
        libs.append("LED Display.ubl")
    if "'attach buzzer to pin'" in main or "'play frequency'" in main:
        libs.append("Tone.ubl")
    if prog.red:
        libs += LIBFILES["red"]
    txt = prog.gp_main(desc) + "".join("\n\n" + open(f"{LIBS}/{f}").read() for f in libs)
    open(f"{ROOT}/programas/{nombre}.ubp", "w").write(txt)
    return nombre


def acciones(nombre):
    return (f'<p class="acciones"><a class="btn-sec" href="https://microblocks.fun/run/microblocks.html?lang=es&amp;project={URL}programas/{nombre}.ubp" target="_blank" rel="noopener">{ico("abrir", 16)} Abrir en MicroBlocks</a> '
            f'<a class="btn-sec" href="../programas/{nombre}.ubp" download>{ico("descarga", 16)} Descargar .ubp</a></p>')


def arranca(raiz="../"):
    return (f'<div class="arranca"><a href="{raiz}empezar/conectar.html">{ico("cable", 26)}<span><b>Conecta la placa</b><small>Con el cable USB, en Chrome o Edge</small></span></a>'
            f'<a href="https://microblocks.fun/run/microblocks.html?lang=es&amp;project={URL}programas/inicio.ubp" target="_blank" rel="noopener">{ico("bloques", 26)}'
            f'<span><b>Abre MicroBlocks</b><small>Vacío, con la biblioteca KidsIOT ya cargada</small></span></a></div>')


def materiales(mods, personas, extra=()):
    it = [(ico("gente", 34), personas, None), (ico("placa", 34), "Placa kidsIOT", "y cable USB de datos"), (ico("ordenador", 34), "Ordenador", "MicroBlocks en Chrome o Edge")]
    for m in mods:
        it.append((f'<img src="../img/{MODIMG[m]}.png" alt="" width="40" height="28">', MODN[m], None))
    for e in extra:
        it.append((ico("caja", 34), e, None))
    return ('<section class="materiales" aria-label="Materiales necesarios"><p class="mat-t">' + ico("caja", 18) + " Materiales</p><ul>" +
            "".join(f'<li><span class="mat-i">{i}</span><span><b>{t}</b>{f"<small>{s}</small>" if s else ""}</span></li>' for i, t, s in it) + "</ul></section>")


def ficha_chips(num, edad, tipo, dif, minutos, personas, extra=""):
    t, ti = TIPO[tipo]
    return (f'<div class="ficha"><span class="chip chip-num">{num:02d}</span><span class="chip chip-ed">{EDAD[edad]}</span>'
            f'<span class="chip chip-tp tp-{tipo}">{ico(ti, 15)} {t}</span><span class="chip" title="Dificultad">{estrellas(dif)}</span>'
            f'<span class="chip">{ico("reloj", 15)} {minutos} min</span><span class="chip chip-g">{ico("gente", 15)} {personas}</span>{extra}</div>')


def portadilla(src, alt, objetivo, titulo="Objetivo"):
    return (f'<div class="portadilla"><img class="escena" src="../{src}" width="320" height="190" alt="{html.escape(alt)}">'
            f'<div class="objetivo">{ico("objetivo", 28)}<div><b>{titulo}</b><p>{objetivo}</p></div></div></div>')


def guia(pasos):
    h = ['<ol class="guia">']
    for i, (b, s, fr, k, hl) in enumerate(pasos, 1):
        small = {"m": "<small>Con las manos</small>", "j": "<small>Prueba y juega</small>"}.get(k, "")
        bl = f'<details class="paso-b"><summary>Bloques</summary>{fr}</details>' if fr else ""
        h.append(f'<li class="k-{k}"><button type="button" class="paso-n" aria-pressed="false" aria-label="Paso {i} hecho">{i}</button>'
                 f'<div class="paso-t">{small}<b>{b}</b>{f"<span>{s}</span>" if s else ""}{bl}</div>{paso_i(k, hl)}</li>')
    return "".join(h) + "</ol>"


def ayuda(titulo, cuerpo, icono="pistas", cls="ayuda"):
    return f'<details class="{cls}"><summary>{ico(icono, 18)} {titulo}</summary>{cuerpo}</details>'


def quiz(preguntas):
    h = '<ol class="quiz">'
    for q, ops, ok in preguntas:
        h += f'<li><p>{q}</p><div class="q-ops">' + "".join(
            f'<button type="button" class="q-op" data-ok="{1 if i == ok else 0}">{o}</button>' for i, o in enumerate(ops)) + "</div></li>"
    return h + "</ol>"


def ports_hl(mods):
    m = {"boton": 2, "tactil": 2, "ir": 2, "zumbador": 6, "pot": 7, "vapor": 7, "joy": 3, "ultra": 9, "s360": "S", "s270": "S"}
    return tuple(m[x] for x in mods if x in m)


# ------------------------------------------------------------------ página de actividad
def pag_actividad(a):
    src = escena_file(a["slug"], *a["escena"])
    ubp(a["slug"], f'{a["titulo"]} · {a["puertos"]}', a["prog"])
    hl = ports_hl(a["mods"])
    conecta = ("No hace falta conectar ningún módulo: la pantalla ya está en la placa." if not a["mods"] else a["puertos"].replace(" · ", "<br>"))
    pasos = [("Conecta la placa y abre MicroBlocks.", "Si es la primera vez, sigue «Conectar la placa».", None, "m", ())]
    pasos += [(b, s, fr, "p" if fr else ("m" if i == 0 and a["mods"] else "p"), hl if (i == 0 and a["mods"]) else ())
              for i, (b, s, fr) in enumerate(a["pasos"])]
    pasos.append(("Pruébalo y enséñaselo a otro equipo.", None, None, "j", ()))
    b = [crumbs(("../index.html", "Inicio"), ("index.html", "Comenzamos")), f'<h1>{a["titulo"]}</h1>',
         ficha_chips(a["n"], a["edad"], a["tipo"], a["dif"], a["min"], a["personas"], '<span class="chip chip-new">Nueva</span>' if a.get("nueva") else ""),
         portadilla(src, a["escena"][1], a["objetivo"]), materiales(a["mods"], a["personas"]),
         arranca(), '<h2>Conecta</h2>',
         f'<div class="conecta"><img src="../img/{a["conex"]}.png" alt="Esquema de conexión" loading="lazy"><p>{conecta}</p></div>']
    if a.get("ojo"):
        b.append(caja("ojo", "Cuidado", f'<p>{a["ojo"]}</p>'))
    if a.get("predice"):
        b.append(caja("predice", "Antes de empezar, predice", f'<p>{a["predice"]}</p>', "lupa"))
    b += ['<h2>Paso a paso</h2>', guia(pasos)]
    if a["pistas"]:
        b.append(ayuda("Pistas", ul(a["pistas"])))
    b.append(ayuda("Ayuda: el programa completo", a["prog"].html() + acciones(a["slug"]), "sol", "ayuda sol"))
    if a.get("sabias"):
        b.append(caja("idea", a["sabias"][0], f'<p>{a["sabias"][1]}</p>'))
    b.append(caja("reto", "Sube de nivel", ul(a["sube"])))
    tec = [f'<b>Contenidos:</b> {", ".join(a["contenidos"])}.', f'<b>Conexiones:</b> {a["puertos"]}.',
           f'<b>Bibliotecas:</b> KidsIOT Engineering{" + Tonos" if "tone" in a["prog"].libs else ""}{" + Pantalla LED" if "led" in a["prog"].libs else ""} (ya incluidas en el .ubp).']
    if a.get("docente"):
        tec.append(a["docente"])
    b.append(ayuda("Ficha técnica para el profesorado", ul(tec) + "<h4>Qué observar</h4>" + ul(a["observar"]), "docente", "ayuda tec"))
    write(f'comenzamos/{a["slug"]}.html', a["titulo"], a["objetivo"], "".join(b))


def card(href, src, tag, t, d, p=(), data=None, extra_cls=""):
    da = "".join(f' data-{k}="{v}"' for k, v in (data or {}).items())
    return (f'<a class="card{extra_cls}" href="{href}"{da}><img class="card-img" src="{src}" width="320" height="190" alt="" loading="lazy">'
            f'<span class="card-tag">{tag}</span><span class="card-t">{t}</span><span class="card-d">{d}</span>'
            + (f'<span class="card-p">{"".join(f"<i>{x}</i>" for x in p)}</span>' if p else "") + "</a>")


def card_act(a, raiz="../", pref=""):
    return card(f"{pref}{a['slug']}.html", f"{raiz}img/escenas/{a['slug']}.svg", f"{a['n']:02d} · {estrellas(a['dif'])} · {a['min']} min",
                a["titulo"] + (' <small class="nuevo">nueva</small>' if a.get("nueva") else ""), a["objetivo"],
                [EDAD[a["edad"]], TIPO[a["tipo"]][0]],
                {"edad": a["edad"], "tipo": a["tipo"], "min": a["min"], "mod": "-".join(a["mods"]) or "no"}, f" tp-{a['tipo']}")


# ------------------------------------------------------------------ página de reto
def carrusel(slug, n):
    fs = sorted(glob.glob(f"{ROOT}/img/pasos/{slug}-*.jpg"))
    sl = "".join(f'<div class="sl" id="{slug}-p{i}"><img src="../img/pasos/{os.path.basename(f)}" alt="{"Piezas que necesitas" if i == 0 else f"Paso {i} de {len(fs)-1}"}" loading="lazy"></div>'
                 for i, f in enumerate(fs))
    bt = "".join(f'<a href="#{slug}-p{i}" class="carr-n{" p" if i == 0 else ""}">{"P" if i == 0 else i}</a>' for i in range(len(fs)))
    return (f'<p>El montaje tiene <b>{len(fs)-1} pasos</b>. Usa las flechas, desliza o pulsa un número. Empieza por <b>P</b>: reúne todas las piezas antes de montar.</p>'
            f'<div class="carr"><button class="carr-b prev" type="button" aria-label="Paso anterior">‹</button><div class="carr-t">{sl}</div>'
            f'<button class="carr-b next" type="button" aria-label="Paso siguiente">›</button></div><p class="carr-ns">{bt}</p>'
            '<p class="hint">Los colores de algunas piezas pueden no coincidir con los de tu caja.</p>')


def pag_reto(r):
    src = escena_file("reto-" + r["slug"], *r["escena"])
    ubp("reto-" + r["slug"], f'Reto {r["n"]}: {r["titulo"]} · {r["puertos"]}', r["prog"])
    hl = ports_hl(r["mods"])
    b = [crumbs(("../index.html", "Inicio"), ("index.html", "Retos")), f'<h1>{r["titulo"]}</h1>',
         ficha_chips(r["n"], r["edad"], "maquina", r["dif"], r["min"], r["personas"], '<span class="chip chip-new">Nuevo</span>' if r.get("nueva") else ""),
         portadilla(src, r["escena"][1], r["mision"], "Tu misión"), materiales(r["mods"], r["personas"], ["Piezas del reto" if not r.get("transforma") else f"La máquina del reto {r['transforma']}"]),
         arranca()]
    b.append('<h2>1. Monta la máquina</h2>')
    if r.get("montaje_libre"):
        b.append(f'<p>Este reto no tiene instrucciones cerradas: <b>transforma</b> una máquina que ya conoces.</p>'
                 + '<ol class="lista-montaje">' + "".join(f"<li>{x}</li>" for x in r["montaje_libre"]) + "</ol>")
        if r["transforma"] in ("rompedor", "transportador"):
            b.append(f'<p><a class="btn-sec" href="{r["transforma"]}.html">{ico("engranaje", 16)} Ver el montaje del {r["transforma"]}</a></p>')
    else:
        b.append(carrusel(r["slug"], r["pasos_n"]))
    b.append(caja("mejora", "Mejora el montaje", ul(r["mejoras"]) + f'<p class="hint"><a href="mejoras.html">Más consejos de montaje para todas las máquinas</a></p>'))
    b.append('<h2>2. Conecta</h2>')
    b.append(f'<div class="conecta"><img src="../img/{r["conex"]}.png" alt="Esquema de conexión del reto" loading="lazy"><p>{r["puertos"].replace(" · ", "<br>")}</p></div>')
    b.append(caja("ciencia", "La ciencia de tu máquina: " + r["ciencia"][0], f'<p>{r["ciencia"][1]}</p>'))
    b.append('<h2>3. Programa</h2>')
    if r.get("predice"):
        b.append(caja("predice", "Antes de programar, predice", f'<p>{r["predice"]}</p>', "lupa"))
    pasos = [(x, s, fr, "p", ()) if fr else (x, s, None, "m", hl) for x, s, fr in r["programa"]]
    pasos.append(("Pruébalo con la máquina. ¿Hace lo que pedía la misión?", None, None, "j", ()))
    b.append(guia(pasos))
    if r.get("pistas"):
        b.append(ayuda("Pistas", ul(r["pistas"])))
    b.append(ayuda("Ayuda: el programa completo", r["prog"].html() + acciones("reto-" + r["slug"]), "sol", "ayuda sol"))
    if r.get("error"):
        bp, txt, preg, expl = r["error"]
        ubp(f'reto-{r["slug"]}-error', f'Reto {r["n"]}: caza el error', bp)
        b.append(caja("error", "Caza el error", f'<p>{txt}</p>' + bp.html() + f'<p><b>Pregunta:</b> {preg}</p>' + acciones(f'reto-{r["slug"]}-error')
                      + ayuda("Ver la explicación", f'<p>{expl}</p>', "pistas")))
    b.append('<h2>4. Sube de nivel</h2>')
    b.append('<ol class="niveles">' + "".join(f'<li class="nv-{k}"><b>{t}</b><span>{x}</span></li>' for k, t, x in zip(("b", "m", "e"), ("Básico", "Medio", "Experto"), r["niveles"])) + "</ol>")
    b.append(ayuda("Autoevaluación", '<p>Pulsa la respuesta que creas correcta.</p>' + quiz(r["test"]), "check"))
    b.append(ayuda("Ficha técnica para el profesorado", ul([f'<b>Contenidos:</b> {", ".join(r["contenidos"])}.', f'<b>Conexiones:</b> {r["puertos"]}.', r["docente"]]), "docente", "ayuda tec"))
    write(f'retos/{r["slug"]}.html', r["titulo"], r["mision"], "".join(b))


def card_reto(r):
    return card(f"{r['slug']}.html", f"../img/escenas/reto-{r['slug']}.svg", f"Reto {r['n']} · {estrellas(r['dif'])} · {r['min']} min",
                r["titulo"] + (' <small class="nuevo">nuevo</small>' if r.get("nueva") else ""), r["sub"], [EDAD[r["edad"]]] + [MODN[m] for m in r["mods"][:2]],
                {"edad": r["edad"], "tipo": "maquina", "min": r["min"], "mod": "-".join(r["mods"])}, " tp-maquina")


# ------------------------------------------------------------------ taller
def link_de(k, s):
    if k == "c":
        a = next(x for x in CA.ACT if x["slug"] == s); return f"../comenzamos/{s}.html", a["titulo"], f"../img/escenas/{s}.svg", a["objetivo"], f'Actividad {a["n"]}'
    if k == "r":
        r = next(x for x in CR.RETOS if x["slug"] == s); return f"../retos/{s}.html", r["titulo"], f"../img/escenas/reto-{s}.svg", r["sub"], f'Reto {r["n"]}'
    if k == "e":
        t = dict((p, t) for p, t in NAV[5][3])[s]; return f"../experto/{s}.html", t, f"../img/escenas/exp-{s}.svg", "Modo experto", "Experto"
    return "../" + s, s, None, "", ""


def pag_sesion(s):
    src = escena_file(s["slug"], *s["escena"])
    total = sum(m for m, *_ in s["agenda"])
    ag = '<ol class="agenda">'
    t0 = 0
    for m, t, d, l in s["agenda"]:
        enl = ""
        if l:
            h, tt, *_ = link_de(*l)
            enl = f' <a href="{h}">{tt if l[0] != "p" else "Ver página"} →</a>'
        ag += f'<li><span class="ag-t">{t0}–{t0+m} min</span><div><b>{t}</b><p>{d}{enl}</p></div></li>'
        t0 += m
    ag += "</ol>"
    cards = '<div class="cards">' + "".join(card(link_de(k, x)[0], link_de(k, x)[2], link_de(k, x)[4], link_de(k, x)[1], link_de(k, x)[3]) for k, x in s["acts"]) + "</div>"
    b = [crumbs(("../index.html", "Inicio"), ("index.html", "Taller")), f'<h1>Sesión {s["n"]} · {s["titulo"]}</h1>',
         f'<div class="ficha"><span class="chip chip-num">{s["n"]:02d}</span><span class="chip chip-ed">8–13 años</span><span class="chip">{ico("reloj", 15)} {total} min</span>'
         f'<span class="chip chip-g">{ico("gente", 15)} Equipos de 2 o 3</span></div>',
         portadilla(src, s["escena"][1], s["objetivo"]),
         '<h2>Antes de la sesión</h2>', ul(s["preparar"], "chk"),
         '<h2>La sesión, minuto a minuto</h2>', ag,
         '<h2>Actividades de hoy</h2>', cards,
         '<div class="dos">' + caja("idea", "Para quien necesita más apoyo", f'<p>{s["facil"]}</p>', "mano") + caja("reto", "Para quien termina antes", f'<p>{s["reto"]}</p>') + "</div>",
         caja("docente", "Qué observar", ul(s["evaluar"]) + f'<p><b>Pregunta para cerrar:</b> {s["cierre"]}</p>')]
    write(f'taller/{s["slug"]}.html', f'Sesión {s["n"]}: {s["titulo"]}', s["objetivo"], "".join(b))


# ------------------------------------------------------------------ montaje del sitio
def copiar_assets():
    if os.path.exists(ROOT):
        shutil.rmtree(ROOT)
    for d in ["css", "js", "img/escenas", "img/pasos", "img/piezas", "programas", "descargas", "taller", "comenzamos", "retos"]:
        os.makedirs(f"{ROOT}/{d}", exist_ok=True)
    for f in glob.glob(f"{OLD}/img/*.png"):
        if not os.path.basename(f).startswith("prog-"):
            shutil.copy(f, f"{ROOT}/img/")
    for sub in ["pasos", "piezas"]:
        for f in glob.glob(f"{OLD}/img/{sub}/*"):
            shutil.copy(f, f"{ROOT}/img/{sub}/")
    for f in glob.glob(f"{OLD}/descargas/*"):
        if not f.endswith(".zip"):
            shutil.copy(f, f"{ROOT}/descargas/")
    css = open(f"{CC}/css/estilo.css").read() + "\n" + open("/home/claude/kx/extra.css").read()
    open(f"{ROOT}/css/estilo.css", "w").write(css)
    js = open(f"{CC}/js/app.js").read()
    js = js.replace("descifrando-cocube-hechas", "robotica-kidsiot-hechas").replace("descifrando-cocube-editor", "robotica-kidsiot-editor")
    js = js.replace("cocube-ruta", "kidsiot-ruta").replace("descifrandoCoCube", "roboticaKidsIOT").replace("progreso-cocube.json", "progreso-kidsiot.json")
    js = js.replace("de Descifrando CoCube", "de Robótica con kidsIOT")
    js = js.replace("var RUTA = ['hola', 'dos-caras', 'primer-paseo', 'adivina-casilla', 've-a-casa']", "var RUTA = ['hola-placa', 'musica-maestro', 'el-timbre', 'dado', 'motor-en-marcha']")
    js = js.replace("setEditor(pref || 'microblocks', false);", "setEditor('microblocks', false);")
    js = js.replace("c.dataset[k] !== sel[k])", "(k === 'mod' ? (sel[k] === 'no' ? c.dataset.mod !== 'no' : (c.dataset.mod || '').split('-').indexOf(sel[k]) < 0) : c.dataset[k] !== sel[k]))")
    js += "\n" + open("/home/claude/kx/extra.js").read()
    open(f"{ROOT}/js/app.js", "w").write(js)
    shutil.copy("/home/claude/kx/icono.svg", f"{ROOT}/img/icono.svg")


def datos():
    act = {a["slug"]: [a["tipo"], 1] for a in CA.ACT}
    act.update({r["slug"]: ["maquina", 0] for r in CR.RETOS})
    act.update({s: ["experto", 0] for s in ["calibra", "noria-conectada", "maquina-feria"]})
    def badge(col, path):
        return (f'<svg class="ins" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="47" fill="{col}"/><circle cx="50" cy="50" r="33" fill="#fff"/>'
                f'<g transform="translate(29 29) scale(1.75)" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICO[path]}</g></svg>')
    ins = [dict(t="Primer programa", c="*", n=1, svg=badge("#c43a24", "bloques")),
           dict(t="Pantalla y sonido", c="sonido", n=1, svg=badge("#4852BF", "nota")),
           dict(t="Jugón", c="juego", n=2, svg=badge("#9F42A5", "juego")),
           dict(t="Rastreador de sensores", c="sensor", n=5, svg=badge("#0a6573", "sensor")),
           dict(t="Mecánica", c="motor", n=3, svg=badge("#D18C25", "motor")),
           dict(t="Kit dominado", c="kit", svg=badge("#2BB673", "placa")),
           dict(t="Primera máquina", c="maquina", n=1, svg=badge("#E5484D", "engranaje")),
           dict(t="Ingeniería", c="maquina", n=5, svg=badge("#1F2A44", "llave")),
           dict(t="Modo experto", c="experto", n=2, svg=badge("#b8860b", "trofeo")),
           dict(t="kidsIOT descifrado", c="*", svg=badge("#c43a24", "trofeo"))]
    open(f"{ROOT}/js/datos.js", "w").write("var DATOS=" + json.dumps({"act": act, "ins": ins}, ensure_ascii=False) + ";")
    return ins


def main():
    copiar_assets()
    ins = datos()
    # proyecto vacío con la biblioteca
    ubp("inicio", "Proyecto vacío con la biblioteca KidsIOT Engineering", Prog([]))
    for a in CA.ACT:
        pag_actividad(a)
    for r in CR.RETOS:
        pag_reto(r)
    for s in CT.S:
        pag_sesion(s)
    PG.build(globals(), ins)
    # zip de programas
    shutil.make_archive(f"{ROOT}/descargas/programas-microblocks", "zip", f"{ROOT}/programas")
    print("ok", len(glob.glob(f"{ROOT}/**/*.html", recursive=True)), "páginas")


if __name__ == "__main__":
    main()
