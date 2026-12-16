"""Páginas de texto: portada, buscador, insignias, Para empezar, Conoce, MicroBlocks, índices, Experto, Taller y Saber más."""
import re, os, html
from blocks import *


def build(g, ins):
    W, crumbs, cab, caja, ul, img, ico, card = g["write"], g["crumbs"], g["cab"], g["caja"], g["ul"], g["img"], g["ico"], g["card"]
    E, CA, CR, CT = g["E"], g["CA"], g["CR"], g["CT"]
    esc = g["escena_file"]
    IN = lambda sec, t: crumbs(("../index.html", "Inicio"), ("index.html", t))
    TOP = lambda: crumbs(("../index.html", "Inicio"))

    # ----------------------------------------------------------- escenas de sección
    S = {
        "empezar": esc("sec-empezar", E.placa(120, 95, 1.1, "Hola!") + E.cable(195, 80, 250, 60) + E.R(240, 30, 60, 42, "#dfe7ef", 4, f'stroke="{E.INK}" stroke-width="2"') + E.R(232, 74, 76, 6, "#9aa8b6", 2), "La placa conectada al ordenador", "aula"),
        "conoce": esc("sec-conoce", E.placa(110, 95, 1.0, "kidsIOT", hl=(2, 6, 7)) + E.modulo(240, 50, "boton") + E.modulo(285, 95, "pot") + E.modulo(240, 140, "zumbador") + E.servo(285, 160, .9), "La placa y sus módulos", "aula"),
        "microblocks": esc("sec-microblocks", "".join(E.R(40 + i * 12, 30 + i * 30, 170 - i * 20, 24, c, 6) for i, c in enumerate(["#D18C25", "#D18C25", "#1E997A", "#4852BF"])) + E.placa(255, 100, .6, "♪"), "Bloques de MicroBlocks", "aula"),
        "comenzamos": esc("sec-comenzamos", E.placa(110, 100, 1.0, "5", hl=(2, 6)) + E.dado(240, 70, 5, 1.4) + E.nota_m(270, 130, 1.4), "Primeras actividades", "aula"),
        "retos": esc("sec-retos", E.maquina("noria", 90, 90, 1.0) + E.maquina("grua", 230, 90, 1.0), "Máquinas de los retos", "feria"),
        "experto": esc("sec-experto", E.maquina("noria", 110, 90, 1.0) + E.wifi(220, 60, 1.6) + E.movil(270, 110, 1.4), "La noria conectada", "noche"),
        "taller": esc("sec-taller", E.persona(80, 100, .9, 0, "risa", brazo="arriba") + E.persona(160, 108, .9, 2, "sonrisa", "coleta") + E.persona(240, 100, .9, 4, "risa") + E.T(160, 36, "10 sesiones", 22, "#c43a24"), "Un equipo en el taller", "aula"),
        "saber": esc("sec-saber", E.placa(120, 100, 1.0, "?") + E.T(250, 80, "{ }", 40, "#0a6573") + E.T(250, 140, "io33", 16, "#1F2A44"), "La placa por dentro", "aula"),
    }

    # ----------------------------------------------------------- portada
    hero = E.svg(E.placa(160, 100, 1.55, "Hola!", hl=(2, 6)) + E.modulo(48, 40, "boton", .9) + E.modulo(272, 40, "zumbador", .9) + E.ondas(286, 32, 2)
                 + E.servo(46, 160, .9, "360", 20) + E.modulo(272, 166, "ultra", .6), "La placa kidsIOT con sus módulos", "aula")
    open(f'{g["ROOT"]}/img/hero.svg', "w").write(hero)
    nact, nret = len(CA.ACT), len(CR.RETOS)
    secs = [("empezar/index.html", "Para empezar", "Qué necesitas, cómo preparar la sesión y cómo conectar la placa.", "empezar"),
            ("conoce/index.html", "Conoce kidsIOT", "La placa, sus puertos de colores, los sensores, los servos y las piezas del kit.", "conoce"),
            ("microblocks/index.html", "Conoce MicroBlocks", "La biblioteca KidsIOT, el truco del espía y los bloques que más se usan.", "microblocks"),
            ("comenzamos/index.html", "Comenzamos", f"{nact} actividades cortas sin montaje: pantalla, sonido, sensores y motores.", "comenzamos"),
            ("retos/index.html", "Retos", f"{nret} máquinas con montaje paso a paso, ciencia, «caza el error» y mejoras de montaje.", "retos"),
            ("experto/index.html", "Modo experto", "Calibra tus sensores, conecta la noria a la wifi y diseña tu máquina de feria.", "experto"),
            ("taller/index.html", "Taller de 10 sesiones", "Una ruta de diez horas, minuto a minuto, con pasaporte e insignias.", "taller"),
            ("saber/index.html", "Para saber más", "Revisión de programas, la placa por dentro, problemas frecuentes y metodología.", "saber")]
    body = (f'<section class="hero"><div class="hero-txt"><p class="kicker">Robótica para talleres y aula</p><h1>{g["MARCA"]}</h1>'
            '<p class="lead">Construye máquinas de LEGO Technic y dales vida con una placa de colores.</p>'
            '<p>Material para talleres y aula, de 8 a 13 años, con el kit <b>Kidsbits STEAM Engineering IoT</b> y <b>MicroBlocks</b>. '
            'Cada actividad trae su programa listo para abrir.</p>'
            '<p><a class="btn" href="taller/index.html">Ver el taller de 10 sesiones</a> <a class="btn btn2" href="actividades.html">Buscar actividades</a></p>'
            f'<div class="stats"><span><b>{nact}</b> actividades</span><span><b>{nret}</b> máquinas</span><span><b>10</b> sesiones</span><span><b>{len(CA.ACT) + 2 * nret + 6}</b> programas</span></div></div>'
            '<div class="hero-img"><img src="img/hero.svg" alt="La placa kidsIOT con sus módulos" width="320" height="190"></div></section>'
            '<section class="home-sec"><h2>Elige por edad</h2><div class="edades">'
            '<a href="actividades.html?edad=8"><b>8–10 años</b><small>3.º y 4.º de Primaria</small><span>Secuencias, botones, sonido y primeras máquinas.</span></a>'
            '<a href="actividades.html?edad=10"><b>10–12 años</b><small>5.º y 6.º de Primaria</small><span>Variables, sensores con umbral, ángulos y máquinas con sensor.</span></a>'
            '<a href="actividades.html?edad=12"><b>12–13 años</b><small>6.º de Primaria y 1.º de ESO</small><span>Dos motores, mando a distancia, conteo y wifi.</span></a></div></section>'
            '<section class="home-sec"><h2>Contenidos</h2><div class="cards">' +
            "".join(f'<a class="card big" href="{h}"><img class="card-img" src="{S[k]}" width="320" height="190" alt="" loading="lazy"><span class="card-tag">{i+1:02d}</span><span class="card-t">{t}</span><span class="card-d">{d}</span></a>'
                    for i, (h, t, d, k) in enumerate(secs)) + "</div></section>")
    open(f'{g["ROOT"]}/index.html', "w").write(g["shell"]("index.html", "Robótica con kidsIOT", "Actividades, retos y un taller de 10 sesiones con el kit kidsIOT y MicroBlocks.", body, ""))

    # ----------------------------------------------------------- buscador
    cards = "".join(g["card_act"](a, "", "comenzamos/") for a in CA.ACT)
    cards += "".join(card(f"retos/{r['slug']}.html", f"img/escenas/reto-{r['slug']}.svg", f"Reto {r['n']} · {'★' * r['dif'] + '☆' * (3 - r['dif'])} · {r['min']} min",
                          r["titulo"], r["sub"], [g["EDAD"][r["edad"]], "Máquinas"], {"edad": r["edad"], "tipo": "maquina", "min": r["min"], "mod": "-".join(r["mods"])}, " tp-maquina") for r in CR.RETOS)
    tb = lambda v, t, i: f'<button type="button" data-f="tipo" data-v="{v}" aria-pressed="false">{ico(i, 16)} {t}</button>'
    body = (f'<section class="home-sec">{cab("lupa", "Buscar actividades")}<p>Elige una edad, un tipo o un módulo. Las edades son orientativas.</p>'
            '<div class="filtros"><p class="f-t">Edad</p><div class="f-b">' +
            "".join(f'<button type="button" data-f="edad" data-v="{k}" aria-pressed="false">{v}</button>' for k, v in g["EDAD"].items()) +
            '</div><p class="f-t">Tipo</p><div class="f-b">' + tb("pantalla", "Pantalla", "pantalla") + tb("sonido", "Sonido", "nota") + tb("sensor", "Sensores", "sensor")
            + tb("juego", "Juegos", "juego") + tb("motor", "Motores", "motor") + tb("maquina", "Máquinas", "engranaje") +
            '</div><div class="f-s"><label>Palabra <input type="search" placeholder="dado, grúa, lluvia…"></label><label>Módulo <select name="mod"><option value="">Cualquiera</option>'
            '<option value="no">Sin módulos</option>' + "".join(f'<option value="{k}">{v}</option>' for k, v in g["MODN"].items()) +
            '</select></label><label>Duración <select name="min"><option value="">Cualquiera</option><option value="15">Hasta 15 min</option><option value="20">Hasta 20 min</option><option value="60">Hasta 1 hora</option></select></label>'
            '<label>Progreso <select name="hecha"><option value="">Cualquiera</option><option value="no">Sin hacer</option><option value="si">Hechas</option></select></label></div>'
            '<p class="f-r"><b class="cuantas" aria-live="polite"></b> <button type="button" class="limpia">Quitar filtros</button></p></div>'
            f'<div class="cards lista-act">{cards}</div><p class="ninguna" hidden>No hay actividades con esos filtros.</p></section>')
    open(f'{g["ROOT"]}/actividades.html', "w").write(g["shell"]("actividades.html", "Buscar actividades", "Buscador de actividades y retos por edad, tipo y módulo.", body, ""))
    # el filtro de módulo compara con data-mod: usamos "contiene"
    # ----------------------------------------------------------- insignias
    body = (f'<section class="home-sec no-imp">{cab("trofeo", "Mis insignias")}<p>Pulsa <b>Marcar como hecha</b> al terminar una actividad o un reto. '
            'El progreso se guarda solo en este navegador: no hay cuentas ni se envía ningún dato.</p><p class="ins-n"></p><div class="ins-b"><i></i></div><ul class="ins-g">' +
            "".join(f'<li>{b["svg"]}<b>{b["t"]}</b><span>{("Todas las actividades del kit" if b["c"] == "kit" else ("Todo" if b["c"] == "*" and "n" not in b else str(b.get("n", "")) + " " + {"*": "hecha", "sonido": "de sonido", "juego": "juegos", "sensor": "de sensores", "motor": "de motores", "maquina": "máquinas", "experto": "del modo experto"}[b["c"]]))}</span><small></small></li>' for b in ins) +
            f'</ul><p class="acciones"><button class="btn-sec" type="button" data-i="baja">{ico("descarga", 16)} Guardar progreso</button> <label class="btn-sec">{ico("abrir", 16)} Recuperar progreso<input class="vh" id="ins-sube" type="file" accept=".json,application/json"></label> '
            '<button class="btn-sec" type="button" data-i="cero">Empezar de cero</button></p><p class="hint ins-m" role="status">En un ordenador compartido, guarda tu progreso en un archivo y recupéralo el próximo día.</p></section>'
            '<section class="home-sec dip"><h2 class="no-imp">Diploma</h2><p class="no-imp"><label>Nombre o equipo <input id="dip-nombre" maxlength="40" autocomplete="off"></label> <button class="btn" type="button" data-i="imp">Imprimir</button></p>'
            f'<div class="dip-h"><p class="dip-k">{g["MARCA"]}</p><p class="dip-n">Nombre</p><p class="dip-t"></p><div class="dip-i"></div></div></section>')
    open(f'{g["ROOT"]}/insignias.html', "w").write(g["shell"]("insignias.html", "Mis insignias", "Progreso e insignias.", body, ""))

    # ----------------------------------------------------------- PARA EMPEZAR
    W("empezar/index.html", "Para empezar", "Qué necesitas para usar este material.", TOP() + cab("placa", "Para empezar") +
      '<p>Este material sirve para un <b>taller</b> o para el <b>aula</b>, con chicos y chicas de 8 a 13 años. Se hace con el kit <b>Kidsbits STEAM Engineering IoT</b>: '
      'una placa con puertos de colores, sensores, dos servos y piezas compatibles con LEGO Technic.</p>' +
      img(f"../{S['empezar']}", "La placa conectada al ordenador", 520) +
      '<h2>Qué necesitas</h2>' + ul(["Un <b>kit kidsIOT</b> por equipo de 2 o 3 personas.", "Un <b>ordenador</b> con <b>Chrome</b> o <b>Edge</b> (también vale un Chromebook).",
                                    "Un <b>cable USB de datos</b> (algunos cables solo cargan: si el ordenador no ve la placa, prueba otro).", "Pilas para los retos con motores."], "chk") +
      '<h2>Por dónde empezar</h2><div class="cards">' +
      card("preparar.html", f"../{S['taller']}", "Antes de la sesión", "Preparar la sesión", "Lista de comprobación para que todo funcione el primer día.") +
      card("conectar.html", f"../{S['empezar']}", "5 minutos", "Conectar la placa", "MicroBlocks en el navegador, el cable y la biblioteca KidsIOT.") +
      card("como-usar.html", f"../{S['comenzamos']}", "Cómo leer las fichas", "Cómo están hechas las actividades", "Objetivo, materiales, paso a paso, pistas y solución.") + "</div>")
    W("empezar/preparar.html", "Preparar la sesión", "Lista de comprobación antes del taller.", IN("empezar", "Para empezar") + "<h1>Preparar la sesión</h1>" +
      '<h2>Una semana antes</h2>' + ul(["Abre <b>microblocks.fun</b> en cada ordenador y conecta una placa: si el navegador no la ve, puede hacer falta el controlador <b>CH340</b> (Windows).",
                                        "Instala el firmware de MicroBlocks en cada placa (una sola vez). Mira «Conectar la placa».", "Revisa cada kit con la lista de <a href=\"../conoce/el-kit.html\">piezas del kit</a>.",
                                        "Numera las cajas y las placas: cada equipo usará siempre la misma."], "chk") +
      '<h2>El día de la sesión</h2>' + ul(["Pilas cargadas o nuevas para los motores.", "Un vaso con poca agua y papel si usáis el sensor de vapor.", "Bandejas para las piezas pequeñas.",
                                          "La página de la sesión proyectada (botón <b>Proyectar</b>)."], "chk") +
      caja("docente", "Roles en el equipo", ul(["<b>Ingeniería</b>: conecta cables y monta piezas.", "<b>Programación</b>: maneja el ratón.", "<b>Comunicación</b>: lee los pasos en voz alta y explica lo aprendido."]) + "<p>Cambiad de rol en cada actividad.</p>") +
      caja("ojo", "Cuidados", ul(["No mojes la placa. El sensor de vapor solo se moja en sus rayas, con poca agua.", "Saca los cables RJ11 apretando la pestaña, sin tirar del cable.", "Apaga y desconecta antes de cambiar módulos de puerto."])))
    W("empezar/conectar.html", "Conectar la placa", "Cómo conectar la placa kidsIOT con MicroBlocks.", IN("empezar", "Para empezar") + "<h1>Conectar la placa</h1>" +
      g["guia"]([("Conecta la placa al ordenador con el cable USB.", "Enciende el interruptor de la placa.", None, "m", ()),
                 ("Abre MicroBlocks en Chrome o Edge.", 'Entra en <a href="https://microblocks.fun/run/microblocks.html?lang=es" target="_blank" rel="noopener">microblocks.fun</a>. No hace falta instalar nada.', None, "p", ()),
                 ("Pulsa el icono del cable USB y elige el puerto de la placa.", "El icono se pone verde cuando está conectada.", None, "p", ()),
                 ("La primera vez, instala el firmware.", "Menú de la rueda dentada → «actualizar el firmware en la placa» (elige ESP32). Si falla, mantén pulsado BOOT al empezar.", None, "p", ()),
                 ("Añade la biblioteca <b>KidsIOT Engineering</b>.", "«Añadir biblioteca» → carpeta de kits y placas. O usa el botón «Abre MicroBlocks» de cualquier actividad: ya la trae cargada.", None, "p", ()),
                 ("Prueba un bloque: haz clic en «di Hola».", "Si la placa contesta, ¡todo listo!", None, "j", ())]) +
      caja("idea", "Atajo", f'<p>El botón <b>Abre MicroBlocks</b> de cada actividad abre un proyecto vacío con la biblioteca ya cargada. El botón <b>Abrir en MicroBlocks</b> de la solución abre el programa completo.</p>'))
    W("empezar/como-usar.html", "Cómo están hechas las actividades", "Partes de cada ficha.", IN("empezar", "Para empezar") + "<h1>Cómo están hechas las actividades</h1>" +
      '<p>Todas las fichas siguen el mismo orden, para que el alumnado sepa siempre dónde mirar:</p>' +
      ul(["<b>Objetivo</b> con un dibujo: qué vamos a conseguir.", "<b>Materiales</b>: módulos y en qué puerto van.", "<b>Conecta</b>: esquema de conexión.",
          "<b>Predice</b>: una pregunta para pensar antes de programar.", "<b>Paso a paso</b>: cada paso tiene sus bloques, plegados. Pulsa el número del paso para marcarlo como hecho.",
          "<b>Pistas</b> y <b>Ayuda: el programa completo</b>, con botón para abrirlo en MicroBlocks.", "<b>Sube de nivel</b>: ideas para quien termina antes.",
          "<b>Ficha técnica</b> para el profesorado: contenidos, conexiones y qué observar."]) +
      '<h2>Accesibilidad</h2>' + ul(["Frases cortas y una idea por paso.", "Todos los programas se ven como bloques en español, igual que en MicroBlocks, y se pueden ampliar.",
                                     "Botón <b>Proyectar</b> para la pizarra digital, con código QR para abrir la página en las tabletas.", "Se puede navegar con teclado y al imprimir los bloques salen desplegados.",
                                     "Los colores de los puertos siempre van acompañados del número."]) +
      caja("docente", "Atención a la diversidad", "<p>Cada sesión del taller propone una versión con más apoyo y otra con más reto. Los niveles básico, medio y experto de los retos permiten que todos los equipos terminen algo.</p>"))

    # ----------------------------------------------------------- CONOCE
    W("conoce/index.html", "Conoce kidsIOT", "La placa, los módulos, los servos y las piezas.", TOP() + cab("placa", "Conoce kidsIOT") +
      '<p>La <b>placa kidsIOT</b> es el «cerebro»: lleva un ESP32, una pantalla y nueve puertos de colores. A los puertos se conectan los <b>sensores</b> (sienten) y los <b>actuadores</b> (hacen).</p>' +
      img("../img/entradas-salidas.png", "Entradas, placa y salidas", 640) + '<div class="cards">' +
      card("la-placa.html", f"../{S['conoce']}", "Puertos y colores", "La placa y sus puertos", "Qué hay en la placa y qué módulo va en cada puerto.") +
      card("modulos.html", f"../{S['comenzamos']}", "Sensores y actuadores", "Los módulos", "Qué hace cada módulo y en qué actividad se usa.") +
      card("servos.html", f"../{S['retos']}", "Dos motores", "Los dos servos", "Velocidad o posición: cuándo usar cada uno.") +
      card("el-kit.html", f"../{S['retos']}", "Inventario", "Las piezas del kit", "Todas las piezas, con foto y cantidad.") + "</div>")
    puertos = [("1", "Rojo, naranja y amarillo", "Varios usos"), ("2", "Rojo y azul", "<b>Botón</b>, <b>sensor táctil</b> o <b>receptor IR</b>"),
               ("3", "Verde (I2C)", "<b>Joystick</b>"), ("4", "Verde, rojo, azul y amarillo", "Otros sensores analógicos"), ("5", "Azul y blanco", "Comunicación serie"),
               ("6", "Amarillo, azul, rojo y verde", "<b>Zumbador</b>"), ("7", "Amarillo, azul, rojo y verde", "<b>Potenciómetro</b> o <b>sensor de vapor</b>"),
               ("8", "Amarillo, azul, rojo y verde", "Otro sensor analógico"), ("9", "Amarillo, naranja y rojo", "<b>Ultrasonidos</b> (con su adaptador)"),
               ("S1 y S2", "Pines amarillos", "<b>Servos</b>: marrón a G, rojo a V y naranja a S")]
    W("conoce/la-placa.html", "La placa y sus puertos", "Puertos de colores de la placa kidsIOT.", IN("conoce", "Conoce kidsIOT") + "<h1>La placa y sus puertos</h1>" +
      img("../img/placa-kidsiot.png", "La placa kidsIOT con sus partes señaladas", 760) +
      '<p>Cada puerto tiene <b>colores</b>. Un módulo se puede conectar en un puerto que tenga su mismo color. En las actividades usamos siempre estos puertos:</p>'
      '<div class="tw"><table class="tabla puertos-t"><thead><tr><th>Puerto</th><th>Colores</th><th>Qué conectamos</th></tr></thead><tbody>' +
      "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in puertos) + "</tbody></table></div>" +
      caja("idea", "Qué significa cada color", ul(["<b>Azul</b>: señal digital (sí o no).", "<b>Rojo</b>: señal analógica (un número).", "<b>Verde</b>: I2C, para módulos «listos» como el joystick.", "<b>Amarillo y blanco</b>: otros usos."])) +
      caja("docente", "Puertos y pines", "<p>Los bloques de la biblioteca KidsIOT Engineering usan el <b>número de puerto</b>. Por dentro, cada puerto es un pin del ESP32: por ejemplo, el puerto 6 es el pin 23 y el puerto 7 el pin 35. Más detalles en <a href=\"../saber/placa-por-dentro.html\">La placa por dentro</a>.</p>"))
    mods = [("boton", "mod-boton", "Botón", "Entrada digital · puerto 2", "el-timbre"), ("tactil", "mod-tactil", "Sensor táctil", "Entrada digital · puerto 2", "contador-toques"),
            ("ir", "mod-receptor-ir", "Receptor IR y mando", "Entrada · puerto 2", "mando-magico"), ("pot", "mod-potenciometro", "Potenciómetro", "Entrada analógica · puerto 7", "sirena-loca"),
            ("vapor", "mod-vapor", "Sensor de vapor (lluvia)", "Entrada analógica · puerto 7", "alarma-lluvia"), ("joy", "mod-joystick", "Joystick", "Entrada I2C · puerto 3", "cuatro-direcciones"),
            ("ultra", "mod-ultrasonidos", "Ultrasonidos", "Entrada · puerto 9 con adaptador", "sensor-aparcamiento"), ("zumbador", "mod-zumbador", "Zumbador", "Salida · puerto 6", "musica-maestro"),
            ("s360", "mod-servo360", "Servo de 360°", "Salida · S2 (velocidad)", "motor-en-marcha"), ("s270", "mod-servo270", "Servo de 270°", "Salida · S2 o S1 (posición)", "la-barrera")]
    W("conoce/modulos.html", "Sensores y actuadores", "Módulos del kit kidsIOT.", IN("conoce", "Conoce kidsIOT") + "<h1>Sensores y actuadores</h1>" +
      '<p>Los <b>sensores</b> le cuentan cosas a la placa: si pulsas, cuánto has girado, si llueve, a qué distancia hay algo. Los <b>actuadores</b> hacen cosas: sonar o moverse.</p><div class="mods">' +
      "".join(f'<div><img src="../img/{im}.png" alt="{t}" loading="lazy"><b>{t}</b><small>{d}</small><p><a href="../comenzamos/{a}.html">Actividad →</a></p></div>' for _, im, t, d, a in mods) + "</div>" +
      caja("idea", "Digital o analógico", "<p>Un sensor <b>digital</b> solo dice dos cosas: verdadero o falso (el botón). Uno <b>analógico</b> da un número que cambia poco a poco (el potenciómetro, de 0 a 1023).</p>"))
    p1 = Prog([[servo_vel(50)], [servo_para()]]); p2 = Prog([[servo_grados(0)], [servo_grados(135)], [servo_grados(270)]])
    W("conoce/servos.html", "Los dos servos", "Servo de 360° y de 270°.", IN("conoce", "Conoce kidsIOT") + "<h1>Los dos servos</h1>" +
      img(f"../{esc('servos', E.servo(100, 100, 2.4, '360', 0, False) + E.flecha_giro(81, 95, 32) + E.servo(235, 100, 2.4, '270', 50), 'Servo de 360 y de 270 grados', 'aula')}", "Los dos servos", 520) +
      '<div class="dos"><div><h3>Servo de 360° (azul)</h3><p>Gira sin parar, como una rueda. Le decimos la <b>velocidad</b> (0 a 100) y el <b>sentido</b>. Mueve el balancín, la noria, la cinta…</p>' + p1.html() +
      '</div><div><h3>Servo de 270° (gris)</h3><p>Va a una <b>posición</b> y se queda quieto. Le decimos el <b>ángulo</b> (0 a 270). Mueve barreras, martillos y la pluma de la grúa.</p>' + p2.html() + "</div></div>" +
      caja("ojo", "Antes de montar un brazo", "<p>Centra el servo con un programa (270° → 135°) y después coloca el brazo. Si no, al arrancar puede chocar con la estructura y forzarse.</p>") +
      caja("docente", "Nombres de los conectores", "<p>En la placa pone <b>S1</b> y <b>S2</b>. En los bloques de la biblioteca, S2 se llama <b>«1 (io33)»</b> y S1, <b>«2 (io32)»</b>. Casi todos los retos usan S2; solo la grúa usa los dos.</p>"))
    port_old(g, "empezar/el-kit.html", "conoce/el-kit.html", "Las piezas del kit", "Inventario de piezas con foto.", IN("conoce", "Conoce kidsIOT"))

    # ----------------------------------------------------------- MICROBLOCKS
    W("microblocks/index.html", "Conoce MicroBlocks", "El programa de bloques.", TOP() + cab("bloques", "Conoce MicroBlocks") +
      '<p><b>MicroBlocks</b> es un programa de bloques, como Scratch, pero los programas se ejecutan <b>dentro de la placa</b>. Haz clic en un bloque y la placa lo hace al momento: no hay que esperar a «subir» el programa.</p>' +
      img("../img/microblocks-pantalla.png", "La ventana de MicroBlocks", 720) + '<div class="cards">' +
      card("biblioteca.html", f"../{S['microblocks']}", "Imprescindible", "La biblioteca KidsIOT", "Los bloques que entienden los puertos de colores.") +
      card("espia.html", f"../{S['comenzamos']}", "Truco", "El truco del espía", "Mira lo que lee un sensor antes de programar.") +
      card("bloques.html", f"../{S['microblocks']}", "Chuleta", "Los bloques que más se usan", "Control, variables, operadores, pantalla y sonido.") +
      card("guardar.html", f"../{S['empezar']}", "Al terminar", "Guardar y compartir", "Guardar el proyecto y llevarlo a otro ordenador.") + "</div>")
    kblocks = [frag(nota("do", 0, 500, 6)), frag(B("eng servoToDegrees", SERVO1, 90)), frag(servo_vel(100)), frag(servo_para())]
    reps = [boton(), tocando(), ir(), pot(), vapor(), joy("X"), distancia()]
    W("microblocks/biblioteca.html", "La biblioteca KidsIOT", "Biblioteca KidsIOT Engineering.", IN("microblocks", "Conoce MicroBlocks") + "<h1>La biblioteca KidsIOT Engineering</h1>" +
      '<p>Es la biblioteca oficial del kit. Sus bloques llevan un <b>cuadradito de color</b> y piden el <b>número de puerto</b>: no hace falta saber pines.</p>'
      '<h2>Cómo añadirla</h2>' + ul(["Pulsa <b>Añadir biblioteca</b> (abajo en la lista de categorías).", "Busca <b>KidsIOT Engineering</b> (en kits y placas o en «En desarrollo», según la versión).",
                                     "O usa el botón <b>Abre MicroBlocks</b> de cualquier actividad: ya la trae."]) +
      '<h2>Bloques de sensores</h2><div class="mb-prog">' + "".join(f'<div class="mb-script">{r.html()}</div>' for r in reps) + "</div>" +
      '<h2>Bloques de acción</h2>' + "".join(kblocks) +
      caja("idea", "Al revés no", "<p>El bloque «¿botón presionado?» ya corrige que el botón del kit funcione al revés por dentro. Si usas bloques de pines (Entrada/Salida), tendrás que poner «no» delante.</p>"))
    pesp = Prog([[al_empezar(), siempre(di(pot()))]])
    W("microblocks/espia.html", "El truco del espía", "Ver los valores de un sensor.", IN("microblocks", "Conoce MicroBlocks") + "<h1>El truco del espía</h1>" +
      '<p>Antes de programar con un sensor, <b>espíalo</b>: haz que la placa diga lo que lee, sin parar. Así sabes qué números da y eliges bien el umbral.</p>' + pesp.html() +
      ul(["El bocadillo sale junto al programa, en MicroBlocks.", "Para ver una gráfica, cambia «di» por «gráfica» y abre la ventana del gráfico (menú del programa).", "Apunta los números en la hoja <a href=\"../experto/calibra.html\">Calibra</a>."]) +
      caja("docente", "Por qué espiar", "<p>Medir antes de decidir es la base del trabajo científico. Además, evita el error más frecuente: elegir un umbral al azar.</p>"))
    W("microblocks/bloques.html", "Los bloques que más se usan", "Chuleta de bloques.", IN("microblocks", "Conoce MicroBlocks") + "<h1>Los bloques que más se usan</h1>" +
      '<div class="tw"><table class="tabla"><thead><tr><th>Bloque</th><th>Para qué sirve</th></tr></thead><tbody>' +
      "".join(f"<tr><td>{frag(b)}</td><td>{t}</td></tr>" for b, t in [
          (al_empezar(), "Lo de debajo se hace al encender la placa."), (siempre(), "Repite lo de dentro sin parar."), (repite(10), "Repite un número de veces."),
          (si(boton()), "Hace lo de dentro solo si se cumple la condición."), (espera(1000), "Espera. 1000 milisegundos = 1 segundo."), (espera_hasta(boton()), "Espera hasta que algo pase."),
          (asigna("cuenta", 0), "Guarda un valor en una variable."), (aumenta("cuenta", 1), "Suma (o resta, con número negativo) a una variable."),
          (texto("Hola"), "Pasa un texto por la pantalla."), (di("Hola"), "Muestra un bocadillo en MicroBlocks: ideal para espiar.")]) + "</tbody></table></div>")
    W("microblocks/guardar.html", "Guardar y compartir", "Guardar proyectos de MicroBlocks.", IN("microblocks", "Conoce MicroBlocks") + "<h1>Guardar y compartir</h1>" +
      ul(["<b>Guardar</b>: menú del archivo → «guardar». Se descarga un archivo <b>.ubp</b> con el programa y sus bibliotecas.", "<b>Abrir</b>: arrastra el .ubp a la ventana de MicroBlocks o usa «abrir».",
          "El programa también queda <b>dentro de la placa</b>: aunque desconectes el ordenador, sigue funcionando con pilas.",
          f'Todos los programas de esta web: <a href="../descargas/programas-microblocks.zip">programas-microblocks.zip</a>.']) +
      caja("idea", "Nombres claros", "<p>Guarda con el número de equipo y la actividad, por ejemplo <b>equipo3-noria.ubp</b>.</p>"))

    # ----------------------------------------------------------- COMENZAMOS índice
    b = TOP() + cab("bloques", "Comenzamos") + f'<p>{len(CA.ACT)} actividades cortas, de menos a más. Solo necesitas la placa, el cable USB y algún módulo: no hay que montar nada. ' \
        'Todas siguen el mismo orden: <b>objetivo</b>, <b>conecta</b>, <b>paso a paso</b>, <b>pistas</b> y <b>programa completo</b>.</p>'
    for gk, gt, gd in CA.GRUPOS:
        b += f"<h2>{gt}</h2><p>{gd}</p><div class=\"cards\">" + "".join(g["card_act"](a, "../", "") for a in CA.ACT if a["grupo"] == gk) + "</div>"
    b += caja("docente", "Novedades de esta versión", "<p>Hay cuatro actividades nuevas (Dado electrónico, Juego de reflejos, Theremin invisible y Ventilador con joystick) y todos los programas usan los bloques por puertos de la biblioteca KidsIOT Engineering.</p>")
    W("comenzamos/index.html", "Comenzamos", "Actividades cortas sin montaje.", b)

    # ----------------------------------------------------------- RETOS índice y mejoras
    b = TOP() + cab("engranaje", "Retos") + '<p>Ahora toca construir. Cada reto es una <b>máquina</b> de piezas tipo LEGO Technic con un motor y, casi siempre, un sensor. ' \
        'Tiene cuatro partes: <b>monta</b>, <b>conecta</b>, <b>programa</b> y <b>sube de nivel</b>.</p>' \
        '<h2>Máquinas del kit</h2><p>Con instrucciones de montaje paso a paso.</p><div class="cards">' + "".join(g["card_reto"](r) for r in CR.RETOS if not r.get("nueva")) + "</div>" \
        '<h2>Transforma tu máquina</h2><p>Retos nuevos sin instrucciones cerradas: se parte de una máquina que ya conoces.</p><div class="cards">' + "".join(g["card_reto"](r) for r in CR.RETOS if r.get("nueva")) + "</div>" + \
        caja("idea", "Antes de programar", "<p>Rellena la hoja <a href=\"../experto/calibra.html\">Calibra</a> con los números de tus sensores: la usarás en casi todos los retos.</p>")
    W("retos/index.html", "Retos", "Máquinas con montaje paso a paso.", b)
    W("retos/mejoras.html", "Mejoras de montaje", "Consejos para que las máquinas funcionen mejor.", IN("retos", "Retos") + "<h1>Mejoras de montaje</h1>" +
      '<p>Consejos que sirven para todas las máquinas. Cada reto tiene además sus propias mejoras.</p>' + caja("mejora", "Para todas las máquinas", ul(CR.GENERAL_MONTAJE)) +
      "<h2>Máquina a máquina</h2>" + "".join(f'<h3><a href="{r["slug"]}.html">{r["titulo"]}</a></h3>' + ul(r["mejoras"]) for r in CR.RETOS) +
      caja("docente", "Problemas de montaje más frecuentes", ul(["<b>El servo hace ruido pero no mueve nada</b>: un engranaje no encaja o el eje roza. Afloja y vuelve a montar.",
                                                                   "<b>La máquina se desmonta al girar</b>: faltan pasadores en algún paso. Revisa los pasos con el carrusel.",
                                                                   "<b>La placa se reinicia al arrancar el motor</b>: pilas gastadas. El USB no siempre da bastante corriente para los servos.",
                                                                   "<b>Las piezas no coinciden en color</b>: es normal. Fíjate en la forma y el número de agujeros."])))

    # ----------------------------------------------------------- EXPERTO
    pr10 = Prog([[al_empezar(), B("wifiConnect", "nombre de la red", "clave"), texto(R("getIPAddress"))],
                 [al_empezar(), siempre(asigna("peticion", R("[net:httpServerGetRequest]", False, 80)),
                                        si(op(R("size", V("peticion")), ">", 0),
                                           si(op(vapor(), ">", 300), B("[net:respondToHttpRequest]", "200 OK", "La noria está PARADA: llueve"),
                                              sino=[B("[net:respondToHttpRequest]", "200 OK", "La noria está GIRANDO")])))]], ["peticion"], libs=("led",), red=True)
    g["ubp"]("experto-noria-conectada", "La noria conectada: cambia la red y la clave", pr10)
    esc("exp-calibra", E.placa(110, 100, 1.0, "512", hl=(2, 7, 9)) + E.R(210, 40, 90, 110, "#fff", 6, f'stroke="{E.INK}" stroke-width="2"') + "".join(E.P(f"M222 {62+i*20} h66", stroke="#c9d3de", w=2) for i in range(4)) + E.T(255, 56, "Calibra", 12), "Hoja de calibración", "aula")
    esc("exp-noria-conectada", E.maquina("noria", 110, 92, 1.1) + E.wifi(215, 50, 1.5) + E.movil(272, 110, 1.5, "GIRA"), "La noria conectada a la wifi", "noche")
    esc("exp-maquina-feria", E.maquina("noria", 80, 90, .8) + E.maquina("balancin", 210, 120, .8) + E.estrella(270, 40, 12) + E.estrella(40, 40, 9), "Máquinas de feria", "feria")
    W("experto/index.html", "Modo experto", "Retos avanzados.", TOP() + cab("trofeo", "Modo experto") + '<p>Para equipos que ya han hecho varias máquinas.</p><div class="cards">' +
      card("calibra.html", "../img/escenas/exp-calibra.svg", "Antes de los retos", "Calibra tus sensores", "La hoja con los números de tu kit.") +
      card("noria-conectada.html", "../img/escenas/exp-noria-conectada.svg", "Wifi · 12–13 años", "La noria conectada", "Mira desde el móvil si la noria gira.") +
      card("maquina-feria.html", "../img/escenas/exp-maquina-feria.svg", "Proyecto final", "Tu máquina de feria", "Diseña, construye y presenta tu propia atracción.") + "</div>")
    W("experto/calibra.html", "Calibra tus sensores", "Hoja de calibración.", IN("experto", "Modo experto") + "<h1>Calibra tus sensores</h1>" +
      '<p>Cada sensor es un poco distinto. Antes de programar una máquina, <b>espía</b> tus sensores y apunta sus números. Imprime esta tabla o cópiala en el diario.</p>' + pesp.html() +
      '<div class="tw"><table class="tabla"><thead><tr><th>Sensor</th><th>Qué medir</th><th>Mis números</th></tr></thead><tbody>' +
      "".join(f"<tr><td>{a}</td><td>{b}</td><td></td></tr>" for a, b in [("Potenciómetro (puerto 7)", "Mínimo y máximo"), ("Vapor (puerto 7)", "Seco y con una gota → umbral"),
                                                                          ("Joystick (puerto 3)", "X e Y en reposo, a tope a cada lado"), ("Ultrasonidos (puerto 9)", "Sin nada delante y con un objeto"),
                                                                          ("Mando IR (puerto 2)", "Códigos de ← → ↑ ↓ y OK"), ("Servo de 270°", "Ángulo «arriba» y «abajo» de tu máquina")]) +
      "</tbody></table></div>" + caja("idea", "El umbral", "<p>El umbral es un número entre los dos que mediste: por ejemplo, entre «seco» (20) y «mojado» (600), un buen umbral es 300.</p>"))
    W("experto/noria-conectada.html", "La noria conectada", "Noria con wifi.", IN("experto", "Modo experto") + "<h1>La noria conectada</h1>" +
      g["portadilla"]("img/escenas/exp-noria-conectada.svg", "La noria conectada a la wifi", "Ver desde el móvil si la noria está girando o parada por la lluvia.", "Tu misión") +
      '<p>La placa kidsIOT lleva <b>wifi</b>. Con dos programas, se conecta a la red y contesta como una página web. Esto se llama <b>Internet de las cosas</b> (IoT).</p>' +
      g["guia"]([("Monta la noria del reto 4 con el sensor de vapor.", None, None, "m", (7, "S")),
                 ("Conéctate a la wifi y enseña la dirección IP.", "Cambia el nombre de la red y la clave por las del centro.", pr10.html([0]), "p", ()),
                 ("Contesta a cada visita con el estado de la noria.", None, pr10.html([1]), "p", ()),
                 ("Escribe la IP en el navegador del móvil (en la misma wifi).", "¡La noria te contesta!", None, "j", ())]) +
      g["acciones"]("experto-noria-conectada").replace("../programas", "../programas") +
      caja("docente", "Antes de la sesión", ul(["Prueba con la red del centro: algunas redes educativas bloquean la comunicación entre dispositivos. Un punto de acceso del móvil suele funcionar.",
                                                 "El programa usa las bibliotecas WiFi y HTTP server de MicroBlocks."])))
    rub = [("Funciona", "No se mueve", "Se mueve a veces", "Hace lo previsto", "Hace lo previsto y algo más"),
           ("Sensor y motor", "Sin sensor", "Usa sensor o motor", "Usa los dos", "Usa varios y los combina"),
           ("Montaje", "Se desmonta", "Aguanta con ayuda", "Es firme", "Es firme y está bien acabado"),
           ("Presentación", "No la explica", "Explica qué hace", "Explica qué hace y cómo", "Explica cómo y qué mejoraría"),
           ("Equipo", "Una persona lo hace todo", "Se reparten a veces", "Todos tienen un rol", "Se ayudan y cambian de rol")]
    W("experto/maquina-feria.html", "Tu máquina de feria", "Proyecto final.", IN("experto", "Modo experto") + "<h1>Tu máquina de feria</h1>" +
      g["portadilla"]("img/escenas/exp-maquina-feria.svg", "Máquinas de feria", "Inventa una atracción para la feria de robótica del cole, con al menos un sensor y un motor.", "Tu misión") +
      "<h2>Pasos del proyecto</h2>" + g["guia"]([("Idea", "Dibuja tu atracción y escribe qué hace, qué sensor y qué motor usa.", None, "m", ()),
                                                ("Construye", "Parte de un reto o inventa algo nuevo.", None, "m", ()),
                                                ("Programa", "Primero que se mueva; después, que reaccione al sensor.", None, "p", ()),
                                                ("Prueba y mejora", "Pide a otro equipo que la pruebe.", None, "j", ()),
                                                ("Presenta", "En un minuto: qué hace, cómo funciona, qué fue difícil.", None, "j", ())]) +
      "<h2>Ideas</h2>" + ul(["Tiovivo que gira más rápido cuantas más palmadas (toques) le das.", "Barca vikinga con el servo de 270° que va y viene.", "Puesto de tiro: si aciertas al sensor táctil, suena una música.",
                            "Tren de la bruja con ultrasonidos que asusta cuando pasas."]) +
      "<h2>Rúbrica</h2>" + '<div class="tw"><table class="tabla"><thead><tr><th></th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead><tbody>' +
      "".join("<tr>" + "".join(f"<td>{'<b>' + c + '</b>' if i == 0 else c}</td>" for i, c in enumerate(r)) + "</tr>" for r in rub) + "</tbody></table></div>")

    # ----------------------------------------------------------- TALLER
    ruta = '<ol class="ruta">'
    bloques = {1: "Bloque 1 · Programar la placa (sesiones 1–6)", 7: "Bloque 2 · Construir máquinas (sesiones 7–8)", 9: "Bloque 3 · Proyecto y feria (sesiones 9–10)"}
    for s in CT.S:
        if s["n"] in bloques:
            ruta += f'<li class="bloque">{bloques[s["n"]]}</li>'
        ruta += f'<li><a href="{s["slug"]}.html"><span class="rn">Sesión {s["n"]}</span><b>{s["titulo"]}</b><small>{s["sub"]}</small></a></li>'
    ruta += "</ol>"
    tabla = '<div class="tw"><table class="tabla"><thead><tr><th>Sesión</th><th>Qué aprenden</th><th>Actividades</th></tr></thead><tbody>' + "".join(
        f'<tr><td><a href="{s["slug"]}.html">{s["n"]}. {s["titulo"]}</a></td><td>{s["objetivo"]}</td><td>{", ".join(g["link_de"](k, x)[1] for k, x in s["acts"])}</td></tr>' for s in CT.S) + "</tbody></table></div>"
    W("taller/index.html", "Taller de 10 sesiones", "Ruta de 10 sesiones de 1 hora con el kit kidsIOT.", TOP() + cab("calendario", "Taller de 10 sesiones") +
      '<p>Una ruta de <b>10 sesiones de 1 hora</b> para chicos y chicas de <b>8 a 13 años</b>, en equipos de 2 o 3. Empieza programando la placa, sigue construyendo máquinas y termina con una <b>feria de robótica</b>.</p>' +
      img(f"../{S['taller']}", "Un equipo en el taller", 520) + ruta +
      '<div class="dos"><div><h3>Para quien dinamiza</h3><p>Organización, materiales, roles y evaluación.</p><p><a class="btn-sec" href="guia.html">Guía del taller →</a></p></div>'
      '<div><h3>Para el alumnado</h3><p>Un pasaporte con una casilla por sesión y las insignias de la web.</p><p><a class="btn-sec" href="pasaporte.html">Pasaporte →</a></p></div></div>' +
      "<h2>Resumen</h2>" + tabla +
      caja("idea", "¿Menos tiempo?", ul(["<b>5 sesiones</b>: 1, 2, 4, 6 y 7 (programar y una máquina).", "<b>Taller de 1 día (3 h)</b>: sesiones 1 y 6 por la mañana y la 7 después del recreo.", "<b>Más tiempo</b>: dedicad dos sesiones a la grúa y añadid la noria conectada."])))
    W("taller/guia.html", "Guía del taller", "Organización del taller de 10 sesiones.", IN("taller", "Taller") + "<h1>Guía para quien dinamiza</h1>" +
      "<h2>Organización</h2>" + ul(["Equipos de <b>2 o 3</b> que se mantienen todo el taller. Cada equipo, su kit numerado.", "Roles que <b>rotan</b> en cada actividad: ingeniería, programación y comunicación.",
                                     "Empieza siempre con 5 minutos de repaso y termina con 5–10 minutos de puesta en común.", "Proyecta la página de la sesión: tiene la agenda minuto a minuto."]) +
      "<h2>Material por equipo</h2>" + ul(["Kit kidsIOT completo y revisado.", "Ordenador con Chrome o Edge y cable USB de datos.", "Pilas para los motores (desde la sesión 6).",
                                           "Diario de ingeniería (impreso) y hoja Calibra."], "chk") +
      "<h2>Rutina de cada sesión</h2>" + ul(["<b>Engancha</b> (5–10 min): una pregunta o una demostración.", "<b>Haz</b> (35–40 min): las actividades, con pistas antes que soluciones.",
                                             "<b>Cuenta</b> (10 min): cada equipo enseña algo y responde a la pregunta de cierre.", "<b>Recoge</b> (5 min): piezas a su caja y foto para el diario."]) +
      "<h2>Evaluación</h2>" + ul(["Observación con la lista «Qué observar» de cada sesión.", "Autoevaluación de cada reto (preguntas con respuesta inmediata).", "Rúbrica de la feria en la sesión 10.",
                                  "Diario de ingeniería y pasaporte con insignias."]) +
      caja("docente", "Atención a la diversidad", ul(["Cada sesión tiene una propuesta con <b>más apoyo</b> y otra con <b>más reto</b>.", "Los programas completos se abren con un botón: quien se atasca puede partir de ahí y modificar.",
                                                       "Rol de comunicación para quien prefiere no manipular; rol de ingeniería para quien aprende con las manos.", "Al imprimir, los bloques salen desplegados (fichas en papel)."])) +
      caja("ojo", "Seguridad", ul(["Nada de agua cerca de la placa.", "Pelo largo recogido cerca de las máquinas que giran.", "Piezas pequeñas: cuidado con menores de 8 años."])))
    W("taller/pasaporte.html", "Pasaporte del taller", "Pasaporte imprimible del taller.", IN("taller", "Taller") + "<h1>Pasaporte del taller</h1>" +
      '<p>Imprime una hoja por persona o por equipo. Al terminar cada sesión, se pega una pegatina o se dibuja la insignia en su casilla.</p>'
      '<p class="no-imp"><button class="btn" type="button" onclick="window.print()">Imprimir</button></p>'
      '<p><b>Nombre o equipo:</b> ______________________________</p><div class="pasaporte">' +
      "".join(f'<div><small>Sesión {i+1}</small><span></span>{t}</div>' for i, (t, _) in enumerate(CT.PASAPORTE)) + "</div>" +
      '<p>Además, la web guarda las actividades hechas en este navegador: mira <a href="../insignias.html">Mis insignias</a> e imprime el diploma.</p>')

    # ----------------------------------------------------------- SABER MÁS
    W("saber/index.html", "Para saber más", "Información técnica para el profesorado.", TOP() + cab("libro", "Para saber más") +
      '<p>Información técnica y pedagógica para el profesorado.</p>' + ul([f'<a href="{p}.html">{t}</a>' for p, t in g["NAV"][7][3][1:]]))
    revision(g)
    for old, new, t, d in [("saber/placa-por-dentro", "placa-por-dentro", "La placa por dentro", "Pines, chip y alimentación."),
                           ("saber/software", "software", "Software y bibliotecas", "MicroBlocks, firmware y bibliotecas."),
                           ("saber/conexiones-retos", "conexiones-retos", "Conexiones de los retos", "Qué va en cada puerto en cada reto."),
                           ("saber/problemas", "problemas", "Problemas frecuentes", "Qué revisar cuando algo no funciona."),
                           ("saber/metodologia", "metodologia", "Metodología y evaluación", "Enfoque didáctico y evaluación."),
                           ("saber/diario", "diario", "Diario de ingeniería", "Plantilla imprimible."),
                           ("saber/recursos", "recursos", "Recursos y créditos", "Enlaces y créditos.")]:
        port_old(g, old + ".html", f"saber/{new}.html", t, d, IN("saber", "Para saber más"))


LINKMAP = [("../empezar/la-placa-kidsiot.html", "../conoce/la-placa.html"), ("../empezar/sensores-y-actuadores.html", "../conoce/modulos.html"),
           ("../empezar/microblocks.html", "../microblocks/index.html"), ("../empezar/el-kit.html", "../conoce/el-kit.html"),
           ("../retos/calibra.html", "../experto/calibra.html"), ("../retos/noria-conectada.html", "../experto/noria-conectada.html"),
           ("../retos/maquina-feria.html", "../experto/maquina-feria.html")]


def port_old(g, old, new, titulo, desc, cr):
    s = open(f'{g["OLD"]}/{old}').read()
    m = re.search(r"<main[^>]*>(.*)</main>", s, re.S)
    body = m.group(1)
    body = re.sub(r'<p class="crumbs">.*?</p>', "", body, 1, re.S)
    body = re.sub(r"<h1>.*?</h1>", "", body, 1, re.S)
    body = re.sub(r'<div class="pn">.*?</div>\s*$', "", body.strip(), 1, re.S)
    body = re.sub(r'<div class="pn">.*?</div>', "", body, 0, re.S)
    for a, b in LINKMAP:
        body = body.replace(a, b)
    body = body.replace("Para el docente", "Para el profesorado")
    # el diario y el kit con iconos emoji antiguos fuera
    body = re.sub(r"[\U0001F300-\U0001FAFF]\ufe0f?\s?", "", body)
    g["write"](new, titulo, desc, cr + f"<h1>{titulo}</h1>" + body)


def revision(g):
    caja, ul = g["caja"], g["ul"]
    filas = [("Comba (reto 5)", "Mezclaba bloques de tres bibliotecas (Servo, Tonos y KidsIOT) y no tenía zona muerta: el motor temblaba al soltar el joystick.", "Todo con KidsIOT Engineering, zona muerta de ±15 y zumbador por puerto."),
             ("Molino (reto 3)", "Velocidad = potenciómetro ÷ 10: podía pasar de 100.", "Regla de tres: × 100 ÷ 1023, siempre de 0 a 100."),
             ("Grúa (reto 8)", "La altura de la pluma no tenía límites y podía pedir ángulos imposibles.", "Límites 10–260 y la pluma empieza centrada (135°)."),
             ("Sensor de aparcamiento y Transportador", "La ayuda decía que sin eco el sensor da 0.", "La biblioteca devuelve 400 cuando no ve nada: corregido en textos y umbrales."),
             ("Mando mágico y Grúa", "No se avisaba de que «recibe el código IR» espera hasta que se pulse una tecla.", "Aviso en las pistas: no se puede leer el mando y hacer otra cosa en el mismo programa."),
             ("La barrera y Rompedor", "Ángulos de -90 a 90 de la versión antigua.", "La biblioteca trabaja de 0 a 270 grados: textos y fórmulas actualizados."),
             ("Todas", "Textos con pines (23, 35, 33…).", "Bloques por número de puerto y nombres de servo de la biblioteca («1 (io33)» = S2).")]
    b = ('<p>Al preparar esta versión se revisaron los programas con el editor web de MicroBlocks en español y la biblioteca <b>KidsIOT Engineering</b>. Estos son los cambios.</p>'
         '<h2>Programas</h2><div class="tw"><table class="tabla"><thead><tr><th>Dónde</th><th>Qué pasaba</th><th>Ahora</th></tr></thead><tbody>' +
         "".join(f"<tr><td><b>{a}</b></td><td>{b_}</td><td>{c}</td></tr>" for a, b_, c in filas) + "</tbody></table></div>" +
         "<h2>Montajes</h2>" + ul(["<b>Rompedor</b>: el documento original no centra el servo antes de colocar el brazo. Añadido como primer consejo.",
                                    "<b>Balancín</b>: el documento original pone el servo en «D13» (errata de la versión kidsUNO). Va a S2.",
                                    "<b>Grúa</b>: 38 pasos; se recomienda repartirla en dos sesiones.", "Cada reto tiene ahora una caja <b>Mejora el montaje</b> y hay una página de <a href=\"../retos/mejoras.html\">mejoras de montaje</a>."]) +
         caja("ojo", "Pendiente de probar con el kit", "<p>Los programas se han comprobado en el editor (los bloques se cargan y se reconocen), pero no con el hardware. Conviene probar cada uno antes de la sesión, sobre todo los valores de umbral y los ángulos.</p>"))
    g["write"]("saber/revision.html", "Revisión de programas y montajes", "Cambios y correcciones de esta versión.", g["crumbs"](("../index.html", "Inicio"), ("index.html", "Para saber más")) + "<h1>Revisión de programas y montajes</h1>" + b)
