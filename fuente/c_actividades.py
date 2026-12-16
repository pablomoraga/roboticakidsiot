"""Comenzamos: 16 actividades cortas, sin montaje."""
from blocks import *
from escenas import *

E8, E10, E12 = "8", "10", "12"
GRUPOS = [("primeros", "Primeros pasos", "La placa habla y toca música."),
          ("botones", "Botones y juegos", "Pulsar, tocar y jugar con el azar y el tiempo."),
          ("sensores", "Sensores que miden", "Números que cambian: rueda, agua, palanca, distancia y mando."),
          ("motores", "Motores", "Los dos servos que moverán las máquinas de los retos.")]

ACT = []


def act(**k):
    k.setdefault("personas", "En parejas")
    k.setdefault("pistas", [])
    k.setdefault("sube", [])
    ACT.append(k)


# ------------------------------------------------------------------ 01
p = Prog([[al_empezar(), texto("Hola, me llamo Ana")],
          [al_empezar(), texto("Hola"), espera(1000), texto("Soy un robot")]], libs=("led",))
act(slug="hola-placa", n=1, grupo="primeros", titulo="¡Hola, placa!", edad=E8, tipo="pantalla", dif=1, min=10,
    mods=[], puertos="Ninguno: la pantalla ya está en la placa", conex="c-pantalla",
    objetivo="Escribir tu nombre en la pantalla de la placa.",
    escena=(placa(120, 92, 1.15, "Hola!") + persona(262, 72, .9, 0, "risa", brazo="arriba") + bocadillo(262, 22, "¡Hola!"), "La placa saluda con su pantalla", "aula"),
    pasos=[("Arrastra el bloque <b>al empezar</b> a la zona de programas.", "Está en la categoría Control. Todo lo que pongas debajo se hace al encender la placa.", frag(al_empezar())),
           ("Debajo, pon <b>anima el texto</b> y escribe tu nombre.", "Está en la biblioteca Pantalla LED.", frag(al_empezar(), texto("Hola, me llamo Ana"))),
           ("Haz clic en el programa.", "El texto pasa por la pantalla como en un cartel luminoso.", None),
           ("Ahora haz otro programa con dos mensajes y una espera entre ellos.", "1000 milisegundos son 1 segundo.", p.html([1]))],
    prog=p, pistas=["Si no ves la biblioteca Pantalla LED, pulsa «Añadir biblioteca»."],
    sube=["Escribe un mensaje para tu compañero o compañera.", "Pon el mensaje dentro de un bloque <b>por siempre</b>. ¿Qué pasa?",
          "Desconecta el cable USB, pon las pilas y enciende la placa. ¿Sigue funcionando?"],
    sabias=("La placa piensa muy rápido", "Por eso mide el tiempo en milésimas de segundo: 1000 milisegundos son 1 segundo."),
    contenidos=["secuencia", "evento «al empezar»"], observar=["Ordena las instrucciones y predice qué saldrá en la pantalla."])

# ------------------------------------------------------------------ 02
p = Prog([[al_empezar(), asigna("cuenta", 10), repite(10, texto(V("cuenta")), aumenta("cuenta", -1)), texto("¡Despegue!")]],
         ["cuenta"], libs=("led",))
act(slug="cuenta-atras", n=2, grupo="primeros", titulo="Cuenta atrás", edad=E8, tipo="pantalla", dif=1, min=15,
    mods=[], puertos="Ninguno", conex="c-pantalla", objetivo="Contar de 10 a 1 en la pantalla y despegar.",
    escena=(placa(110, 100, 1.05, "3, 2, 1...") + cohete(255, 92, 1.3) + nube(230, 160, .8), "Un cohete despega tras la cuenta atrás", "cielo"),
    pasos=[("Crea una variable llamada <b>cuenta</b>.", "En la categoría Variables, pulsa «Añadir variable». Una variable es una caja con nombre que guarda un número.", None),
           ("Al empezar, pon la cuenta a 10.", None, frag(al_empezar(), asigna("cuenta", 10))),
           ("Repite 10 veces: enseña la cuenta y réstale 1.", "Restar 1 es «aumentar en -1».", frag(repite(10, texto(V("cuenta")), aumenta("cuenta", -1)))),
           ("Al terminar, escribe «¡Despegue!».", "Ponlo fuera del bloque repite, debajo.", frag(texto("¡Despegue!")))],
    prog=p, predice="Si cambias el 10 de «repite» por 5, ¿en qué número terminará la cuenta?",
    pistas=["El bloque «aumenta» suma. Para restar, aumenta en un número negativo."],
    sube=["Haz que empiece en 5.", "Haz una cuenta hacia arriba, de 1 a 20.", "Que suene una nota en cada número (zumbador en el puerto 6)."],
    contenidos=["variables", "bucle repite"], observar=["Explica qué guarda la variable en cada vuelta del bucle."])

# ------------------------------------------------------------------ 03
fray = [nota("do", 0, 400), nota("re", 0, 400), nota("mi", 0, 400), nota("do", 0, 400)]
p = Prog([[al_empezar(), repite(2, *fray), repite(2, nota("mi", 0, 400), nota("fa", 0, 400), nota("sol", 0, 800))]])
act(slug="musica-maestro", n=3, grupo="primeros", titulo="Música, maestro", edad=E8, tipo="sonido", dif=1, min=15,
    mods=["zumbador"], puertos="Zumbador → puerto 6", conex="c-zumbador",
    objetivo="Tocar el principio de «Fray Santiago» con el zumbador.",
    escena=(placa(105, 100, 1.0, "♪ ♪", hl=(6,)) + modulo(225, 132, "zumbador", 1.4) + ondas(247, 118, 3) + nota_m(220, 48, 1.4) + nota_m(255, 36, 1.1) + nota_m(285, 58, 1.2) + cable(180, 122, 192, 132), "El zumbador toca una canción", "aula"),
    pasos=[("Conecta el <b>zumbador</b> al <b>puerto 6</b>.", "El cable hace «clic» cuando entra bien.", None),
           ("Pon <b>toca la nota</b> y prueba distintas notas.", "Haz clic en el bloque para oírlo. «durante» son milisegundos.", frag(nota("do", 0, 400))),
           ("Coloca las cuatro primeras notas: do, re, mi, do.", "Los bloques se tocan en orden, de arriba abajo. Eso es una secuencia.", frag(*fray)),
           ("Repite esa parte 2 veces y añade la segunda: mi, fa, sol.", "La nota sol dura el doble: 800.", p.html())],
    prog=p, predice="Si cambias la octava de 0 a 1, ¿sonará más agudo o más grave?",
    sube=["Termina la canción.", "Inventa la sintonía de tu propio videojuego.", "Haz que la pantalla diga el nombre de la nota que suena."],
    contenidos=["secuencia", "bucle repite"], observar=["Encuentra el patrón que se repite y lo resume con «repite»."])

# ------------------------------------------------------------------ 04
p = Prog([[al_empezar(), siempre(di(boton()))],
          [al_empezar(), siempre(si(boton(), nota("la", 0, 200)))]])
act(slug="el-timbre", n=4, grupo="botones", titulo="El timbre", edad=E8, tipo="sensor", dif=1, min=15,
    mods=["boton", "zumbador"], puertos="Botón → puerto 2 · Zumbador → puerto 6", conex="c-boton-zumbador",
    objetivo="Que el zumbador suene solo mientras pulsas el botón.",
    escena=(R(170, 30, 120, 108, "#f7e3c6", 4, f'stroke="{INK}" stroke-width="2"') + R(214, 70, 34, 68, "#a8714a", 3, f'stroke="{INK}" stroke-width="2"') + C(240, 104, 2.5, INK)
            + placa(90, 100, .9, "Ding!", hl=(2, 6)) + modulo(195, 160, "boton", 1.1) + persona(285, 120, .8, 2, "o") + nota_m(160, 40) + ondas(205, 150, 2),
            "Alguien llama al timbre", "aula"),
    pasos=[("Conecta el <b>botón</b> al <b>puerto 2</b> y el <b>zumbador</b> al <b>puerto 6</b>.", None, None),
           ("Espía el botón: haz que la placa diga lo que lee.", "Pulsa y suelta. ¿Cuándo sale verdadero y cuándo falso?", p.html([0])),
           ("Usa <b>si</b>: si el botón está pulsado, toca una nota.", "Pon el «si» dentro de un «por siempre» para que lo mire todo el rato.", p.html([1]))],
    prog=p, predice="¿Qué pasa si quitas el bloque «por siempre»?",
    pistas=["«¿botón presionado?» es un sensor que contesta verdadero o falso.", "El bloque «si» solo hace lo de dentro cuando la respuesta es verdadera."],
    sube=["Que además salga «¡Ding dong!» en la pantalla.", "Que suenen dos notas, como un timbre de verdad.", "Con «si… si no»: cuando no pulses, que diga «Esperando visita…»."],
    contenidos=["sensor digital", "condicional"], observar=["Comprueba el valor del sensor antes de programar (truco del espía)."])

# ------------------------------------------------------------------ 05
p = Prog([[al_empezar(), asigna("toques", 0), siempre(espera_hasta(tocando()), aumenta("toques", 1), nota("do", 1, 80),
                                                     texto(V("toques")), espera_hasta(no(tocando())))]], ["toques"], libs=("led",))
act(slug="contador-toques", n=5, grupo="botones", titulo="Contador de toques", edad=E8, tipo="sensor", dif=2, min=20,
    mods=["tactil", "zumbador"], puertos="Sensor táctil → puerto 2 · Zumbador → puerto 6", conex="c-tactil",
    objetivo="Contar cuántas veces tocas el sensor.",
    escena=(placa(110, 96, 1.0, "7", hl=(2, 6)) + modulo(232, 140, "tactil", 1.5) + persona(270, 66, .85, 3, "risa", brazo="señala") + T(60, 30, "1 2 3 4 5 6 7", 14, "#2D7FF9"), "Contamos toques con el dedo", "aula"),
    pasos=[("Conecta el <b>sensor táctil</b> al <b>puerto 2</b> y el <b>zumbador</b> al <b>puerto 6</b>.", "Tócalo con la yema del dedo, sin apretar.", None),
           ("Crea la variable <b>toques</b> y ponla a 0 al empezar.", None, frag(al_empezar(), asigna("toques", 0))),
           ("Por siempre: espera a que lo toquen, suma 1 y enseña el número.", None, frag(espera_hasta(tocando()), aumenta("toques", 1), texto(V("toques")))),
           ("Espera también a que quiten el dedo.", "Si no, contaría cientos de toques en un segundo.", frag(espera_hasta(no(tocando()))))],
    prog=p, predice="Si quitas la última espera, ¿cuántos toques contará con un solo toque largo?",
    sube=["Cuando llegues a 10, que suene una melodía de premio.", "Juego: ¿quién da más toques en 10 segundos?", "Que el contador vuelva a 0 al llegar a 20."],
    contenidos=["variables", "esperar hasta"], observar=["Explica por qué hacen falta dos esperas."])

# ------------------------------------------------------------------ 06 NUEVA
p = Prog([[al_empezar(), texto("Pulsa"), siempre(espera_hasta(boton()), repite(5, nota("do", 1, 40), espera(60)),
                                                   asigna("dado", azar(1, 6)), texto(V("dado")), espera_hasta(no(boton())))]], ["dado"], libs=("led",))
act(slug="dado", n=6, grupo="botones", titulo="Dado electrónico", edad=E8, tipo="juego", dif=1, min=15, nueva=True,
    mods=["boton", "zumbador"], puertos="Botón → puerto 2 · Zumbador → puerto 6", conex="c-boton-zumbador",
    objetivo="Convertir la placa en un dado: pulsas y sale un número del 1 al 6.",
    escena=(placa(110, 98, 1.0, "5", hl=(2,)) + dado(240, 70, 5, 1.6) + dado(280, 130, 3, 1.2) + dado(215, 145, 1, 1.0), "La placa es un dado", "aula"),
    pasos=[("Conecta el <b>botón</b> al <b>puerto 2</b> y el <b>zumbador</b> al <b>puerto 6</b>.", None, None),
           ("Crea la variable <b>dado</b>.", None, None),
           ("Cuando pulsen, haz un redoble con 5 notas muy cortas.", None, frag(espera_hasta(boton()), repite(5, nota("do", 1, 40), espera(60)))),
           ("Guarda en <b>dado</b> un número al azar entre 1 y 6 y enséñalo.", "«número al azar» está en Operadores.", frag(asigna("dado", azar(1, 6)), texto(V("dado")))),
           ("Espera a que suelten el botón y mételo todo en «por siempre».", None, p.html())],
    prog=p, predice="Si tiras el dado 30 veces, ¿cuántas veces crees que saldrá el 6?",
    pistas=["El azar está en «número al azar entre 1 y 6»."],
    sube=["Lanza 30 veces y apunta cuántas sale cada número. ¿Salen todos más o menos igual?", "Haz un dado de 10 caras o de 20.", "Juego de la oca: el número de la pantalla son las casillas que avanzas."],
    sabias=("¿Azar de verdad?", "La placa no tira un dado: hace una cuenta muy rápida que parece azar. Por eso se llama número «pseudoaleatorio»."),
    contenidos=["azar", "variables"], observar=["Recoge datos de 30 tiradas y compara frecuencias (Matemáticas: probabilidad)."])

# ------------------------------------------------------------------ 07 NUEVA
p = Prog([[al_empezar(), siempre(texto("Atento..."), espera(azar(2000, 5000)), nota("la", 1, 100), B("resetTimer"),
                                 espera_hasta(boton()), asigna("tiempo", crono()), texto(V("tiempo")), espera(2000))]], ["tiempo"], libs=("led",))
act(slug="reflejos", n=7, grupo="botones", titulo="Juego de reflejos", edad=E10, tipo="juego", dif=2, min=20, nueva=True,
    mods=["boton", "zumbador"], puertos="Botón → puerto 2 · Zumbador → puerto 6", conex="c-boton-zumbador",
    objetivo="Medir en milésimas de segundo lo rápido que pulsas al oír el pitido.",
    escena=(placa(100, 100, .95, "287 ms", hl=(2, 6)) + cronometro(220, 60, 1.6) + persona(272, 112, .85, 4, "o", brazo="arriba") + modulo(205, 150, "boton", 1.1), "¿Quién pulsa más rápido?", "aula"),
    pasos=[("Conecta el <b>botón</b> al <b>puerto 2</b> y el <b>zumbador</b> al <b>puerto 6</b>.", None, None),
           ("Espera un tiempo al azar, entre 2 y 5 segundos, y pita.", "Así nadie puede adivinar cuándo va a sonar.", frag(espera(azar(2000, 5000)), nota("la", 1, 100))),
           ("Pon el cronómetro a cero justo al pitar y espera a que pulsen.", "El cronómetro cuenta milisegundos.", frag(B("resetTimer"), espera_hasta(boton()))),
           ("Guarda el tiempo en una variable y enséñalo.", None, frag(asigna("tiempo", crono()), texto(V("tiempo"))))],
    prog=p, predice="¿Tardarás más con los ojos cerrados (solo oyendo) o mirando la placa?",
    pistas=["El cronómetro está en la categoría Control (o Tiempo, según la versión)."],
    sube=["Si pulsas antes del pitido, que diga «¡Trampa!».", "Guarda el mejor tiempo de la clase en una variable «récord».", "Haz 5 intentos y calcula la media."],
    sabias=("Tus reflejos", "Una persona tarda entre 200 y 300 milisegundos en reaccionar a un sonido. Menos de un tercio de segundo."),
    contenidos=["tiempo", "azar", "variables"], observar=["Recoge y compara datos de la clase (Matemáticas: media)."])

# ------------------------------------------------------------------ 08
p = Prog([[al_empezar(), siempre(di(pot()))],
          [al_empezar(), B("attach buzzer to pin", 23), siempre(B("play frequency", op(pot(), "+", 200), 100))]], libs=("tone",))
act(slug="sirena-loca", n=8, grupo="sensores", titulo="La sirena loca", edad=E8, tipo="sensor", dif=2, min=15,
    mods=["pot", "zumbador"], puertos="Potenciómetro → puerto 7 · Zumbador → puerto 6", conex="c-pot-zumbador",
    objetivo="Cambiar el tono del zumbador girando el potenciómetro.",
    escena=(placa(105, 98, 1.0, "512", hl=(6, 7)) + modulo(235, 70, "pot", 1.6) + flecha_giro(224, 70, 26) + modulo(240, 150, "zumbador", 1.2) + ondas(262, 140, 3), "Una rueda que cambia el sonido", "aula"),
    pasos=[("Conecta el <b>potenciómetro</b> al <b>puerto 7</b> y el <b>zumbador</b> al <b>puerto 6</b>.", None, None),
           ("Espía la rueda.", "Gírala despacio: el número va de 0 a unos 1023.", p.html([0])),
           ("Prepara el zumbador del puerto 6.", "Este bloque es de la biblioteca Tonos. El puerto 6 es el pin 23 por dentro. Si MicroBlocks pregunta si quieres usar una versión nueva de Tone, pulsa Sí.", frag(B("attach buzzer to pin", 23))),
           ("Toca la frecuencia del potenciómetro más 200.", "Sumamos 200 para que nunca sea demasiado grave.", frag(siempre(B("play frequency", op(pot(), "+", 200), 100))))],
    prog=p, predice="¿Hacia qué lado tienes que girar para que suene más agudo?",
    sube=["Multiplica por 2 en vez de sumar 200. ¿Qué cambia?", "Que la pantalla muestre el número mientras suena.", "Inventa un instrumento: según la posición, que toque do, re, mi o fa."],
    contenidos=["sensor analógico", "operadores"], observar=["Relaciona el número que da el sensor con lo agudo del sonido."])

# ------------------------------------------------------------------ 09
p = Prog([[al_empezar(), siempre(di(vapor()))],
          [al_empezar(), siempre(si(op(vapor(), ">", 300), texto("¡LLUEVE!"), nota("la", 1, 200)))]], libs=("led",))
act(slug="alarma-lluvia", n=9, grupo="sensores", titulo="Alarma de lluvia", edad=E8, tipo="sensor", dif=2, min=20,
    mods=["vapor", "zumbador"], puertos="Sensor de vapor → puerto 7 · Zumbador → puerto 6", conex="c-vapor",
    objetivo="Avisar con la pantalla y el zumbador cuando el sensor se moja.",
    escena=(placa(110, 108, 1.0, "LLUEVE!", hl=(6, 7), tcol="#ffcf33") + modulo(240, 128, "vapor", 1.5) + "".join(gota(x, y) for x, y in [(70, 30), (120, 50), (180, 28), (230, 60), (280, 40), (250, 90)]), "La alarma avisa cuando llueve", "lluvia"),
    pasos=[("Conecta el <b>sensor de vapor</b> al <b>puerto 7</b> y el <b>zumbador</b> al <b>puerto 6</b>.", None, None),
           ("Espía el sensor seco y con una gota de agua. Apunta los dos números.", "Moja solo la punta del dedo y toca las rayas.", p.html([0])),
           ("Si el número pasa de 300, avisa.", "300 es el <b>umbral</b>: el número que separa seco de mojado. Pon el tuyo, entre los dos que apuntaste.", p.html([1]))],
    prog=p, predice="Si el umbral fuera 900, ¿avisaría con una sola gota?",
    sube=["Cuando esté seco, que diga «Hace sol».", "Haz tres niveles: seco, unas gotas y tormenta.", "¿Dónde pondrías esta alarma en casa o en el cole?"],
    ojo="No mojes nunca la placa: solo las rayas del sensor, con poca agua. Sécalo al terminar.",
    contenidos=["sensor analógico", "umbral", "comparar"], observar=["Elige un umbral a partir de dos medidas."])

# ------------------------------------------------------------------ 10
dirs = [si(op(joy("X"), ">", 50), texto("→")), si(op(joy("X"), "<", -50), texto("←")),
        si(op(joy("Y"), ">", 50), texto("↑")), si(op(joy("Y"), "<", -50), texto("↓"))]
p = Prog([[al_empezar(), siempre(di(joy("X"), joy("Y")))], [al_empezar(), siempre(*dirs)]], libs=("led",))
act(slug="cuatro-direcciones", n=10, grupo="sensores", titulo="Las cuatro direcciones", edad=E10, tipo="sensor", dif=2, min=20,
    mods=["joy"], puertos="Joystick → puerto 3 (verde)", conex="c-joystick",
    objetivo="Mostrar en la pantalla hacia dónde mueves el joystick.",
    escena=(placa(105, 100, 1.0, "→", hl=(3,)) + modulo(240, 100, "joy", 1.9) + "".join(P(d, stroke="#2BB673", w=3) for d in ["M228 52 l0 -14 m-5 5 l5 -5 l5 5", "M228 148 l0 14 m-5 -5 l5 5 l5 -5", "M192 100 l-14 0 m5 -5 l-5 5 l5 5", "M280 100 l14 0 m-5 -5 l5 5 l-5 5"]), "Un joystick con cuatro direcciones", "aula"),
    pasos=[("Conecta el <b>joystick</b> al <b>puerto 3</b>.", "Es el módulo verde: habla con la placa por un canal especial (I2C).", None),
           ("Espía X e Y a la vez y mueve la palanca.", "En el centro los dos dan 0. Van de -100 a 100.", p.html([0])),
           ("Si X pasa de 50, enseña una flecha a la derecha.", None, frag(dirs[0])),
           ("Añade las otras tres direcciones.", "Copia el bloque «si» con el botón derecho y cambia lo necesario.", p.html([1]))],
    prog=p, predice="¿Qué número dará X si empujas la palanca a tope hacia la izquierda?",
    sube=["Que cada dirección tenga su nota.", "Que en el centro no salga nada.", "Inventa un «Simón dice» con las direcciones."],
    contenidos=["coordenadas", "condicionales"], observar=["Interpreta valores positivos y negativos."])

# ------------------------------------------------------------------ 11
p = Prog([[al_empezar(), siempre(di(distancia()))],
          [al_empezar(), siempre(asigna("d", distancia()), si(op(V("d"), "<", 40), nota("la", 1, 60), espera(op(V("d"), "*", 10))))]],
         ["d"])
act(slug="sensor-aparcamiento", n=11, grupo="sensores", titulo="Sensor de aparcamiento", edad=E10, tipo="sensor", dif=2, min=20,
    mods=["ultra", "zumbador"], puertos="Ultrasonidos (con su adaptador) → puerto 9 · Zumbador → puerto 6", conex="c-ultrasonidos",
    objetivo="Pitar más rápido cuanto más cerca está algo, como en los coches.",
    escena=(coche(110, 140, 1.5) + R(268, 60, 30, 100, "#9aa8b6", 2, f'stroke="{INK}" stroke-width="2"') + modulo(185, 120, "ultra", .8) + ondas(210, 120, 3, 0, "#2D7FF9") + T(240, 52, "¡Pi, pi, pi!", 13, "#E5484D"), "Un coche que aparca con sensor", "aula"),
    pasos=[("Pincha el <b>ultrasonidos</b> en su <b>adaptador</b> y conéctalo al <b>puerto 9</b>. El zumbador, al 6.", "VCC con VCC, Trig con Trig, Echo con Echo y GND con GND.", None),
           ("Espía la distancia y acerca la mano.", "El número son centímetros. Si no ve nada, da 400.", p.html([0])),
           ("Guarda la distancia en la variable <b>d</b>.", None, frag(asigna("d", distancia()))),
           ("Si está a menos de 40 cm, pita y espera <b>d × 10</b> milisegundos.", "Cuanto más cerca, más corta la espera y más seguidos los pitidos.", p.html([1]))],
    prog=p, predice="Si pones la mano a 10 cm, ¿cuántos milisegundos esperará entre pitidos?",
    sube=["A menos de 5 cm, que pite sin parar y diga «¡STOP!».", "Haz una regla que diga lo que mide una caja.", "Pon el sensor en la puerta y cuenta cuántas personas pasan."],
    sabias=("Como los murciélagos", "El sensor lanza un grito que no oímos (ultrasonido) y mide cuánto tarda el eco en volver."),
    contenidos=["sensor de distancia", "operadores", "variables"], observar=["Relaciona dos magnitudes: distancia y tiempo de espera."])

# ------------------------------------------------------------------ 12 NUEVA
p = Prog([[al_empezar(), B("attach buzzer to pin", 23),
           siempre(asigna("d", distancia()), si(op(V("d"), "<", 50), B("play frequency", op(op(V("d"), "*", 20), "+", 200), 80)))]],
         ["d"], libs=("tone",))
act(slug="theremin", n=12, grupo="sensores", titulo="Theremin invisible", edad=E10, tipo="sonido", dif=2, min=20, nueva=True,
    mods=["ultra", "zumbador"], puertos="Ultrasonidos → puerto 9 · Zumbador → puerto 6", conex="c-ultrasonidos",
    objetivo="Tocar música moviendo la mano en el aire, sin tocar nada.",
    escena=(placa(95, 105, .9, "♪", hl=(6, 9)) + modulo(200, 130, "ultra", .9) + ondas(226, 120, 3, -90, "#2D7FF9") + persona(272, 98, .95, 1, "risa", brazo="arriba") + nota_m(220, 40, 1.3) + nota_m(250, 26), "Música moviendo la mano en el aire", "noche"),
    pasos=[("Conecta el <b>ultrasonidos</b> al <b>puerto 9</b> y el <b>zumbador</b> al <b>puerto 6</b>.", "Pon el sensor mirando hacia arriba.", None),
           ("Prepara el zumbador del puerto 6 (pin 23).", "Si MicroBlocks pregunta si quieres usar una versión nueva de Tone, pulsa Sí.", frag(al_empezar(), B("attach buzzer to pin", 23))),
           ("Si la mano está a menos de 50 cm, toca una frecuencia que dependa de la distancia.", "Multiplicamos por 20 para que la diferencia se note y sumamos 200 para que no sea muy grave.", p.html())],
    prog=p, predice="Al acercar la mano, ¿el sonido será más agudo o más grave?",
    sube=["Que en vez de frecuencias suene una escala: do, re, mi… según la altura de la mano.", "Haz un dúo: una pareja con el theremin y otra con la sirena loca.", "Busca en internet cómo suena un theremin de verdad."],
    sabias=("Un instrumento que no se toca", "El theremin se inventó hace unos cien años. Quien lo toca mueve las manos en el aire, cerca de dos antenas."),
    contenidos=["sensor de distancia", "operadores"], observar=["Construye una expresión con dos operaciones."])

# ------------------------------------------------------------------ 13
p = Prog([[al_empezar(), siempre(di(ir()))],
          [al_empezar(), siempre(asigna("tecla", ir()), si(op(V("tecla"), "=", 69), nota("do", 0, 300)), si(op(V("tecla"), "=", 70), nota("re", 0, 300)))]],
         ["tecla"])
act(slug="mando-magico", n=13, grupo="sensores", titulo="El mando mágico", edad=E10, tipo="sensor", dif=2, min=20,
    mods=["ir", "zumbador"], puertos="Receptor IR → puerto 2 · Zumbador → puerto 6", conex="c-ir",
    objetivo="Tocar notas distintas con las teclas del mando a distancia.",
    escena=(placa(100, 100, .95, "69", hl=(2, 6)) + mando_ir(260, 100, 1.6) + ondas(225, 92, 3, 180, "#E5484D") + modulo(200, 160, "ir", .9), "La placa obedece al mando", "aula"),
    pasos=[("Conecta el <b>receptor IR</b> al <b>puerto 2</b> y el <b>zumbador</b> al <b>puerto 6</b>.", "Quita el plástico de la pila del mando.", None),
           ("Espía el mando: apunta y pulsa teclas.", "Cada tecla tiene un código, un número secreto. Apunta los de 1, 2, 3 y OK.", p.html([0])),
           ("Guarda la tecla en una variable y compara con tus códigos.", "Cambia 69 y 70 por los códigos de tu mando.", p.html([1]))],
    prog=p, predice="¿Funcionará el mando si tapas el receptor con la mano?",
    pistas=["«recibe el código IR» se queda esperando hasta que pulses una tecla."],
    sube=["Convierte el mando en un piano de 9 notas.", "Que la tecla OK escriba un mensaje secreto.", "Combínalo con el motor y manéjalo con el mando."],
    sabias=("Luz que no vemos", "El mando envía luz infrarroja. Mírala con la cámara del móvil: al pulsar, verás parpadear el piloto."),
    contenidos=["códigos", "comparar", "variables"], observar=["Registra datos en una tabla y los usa en el programa."])

# ------------------------------------------------------------------ 14
p = Prog([[servo_vel(50)], [servo_para()],
          [al_empezar(), siempre(si(boton(), servo_vel(50), sino=[servo_para()]))]])
act(slug="motor-en-marcha", n=14, grupo="motores", titulo="Motor en marcha", edad=E8, tipo="motor", dif=1, min=15,
    mods=["boton", "s360"], puertos="Botón → puerto 2 · Servo de 360° → S2", conex="c-servo360",
    objetivo="Hacer girar el servo de 360° mientras pulsas el botón.",
    escena=(placa(100, 100, .95, "GIRA", hl=(2, "S")) + servo(235, 105, 2.0, "360", 0, False) + flecha_giro(219, 101, 26) + modulo(200, 165, "boton", .9), "Un motor que gira con el botón", "aula"),
    pasos=[("Conecta el <b>botón</b> al <b>puerto 2</b> y el <b>servo de 360°</b> a <b>S2</b>.", "Marrón a G, rojo a V y naranja a S. En los bloques, S2 se llama «1 (io33)».", None),
           ("Haz clic en estos dos bloques sueltos.", "Prueba velocidades de 0 a 100 y los dos sentidos.", p.html([0, 1])),
           ("Si pulsas, gira; si no, para.", None, p.html([2]))],
    prog=p, predice="¿Qué crees que pasa con velocidad 0?",
    sube=["Que cada pulsación cambie el sentido.", "Que gire 3 segundos y se pare solo (usa «durante»).", "Pega una flecha de papel en el eje y tendrás una ruleta."],
    docente="Este es el motor de casi todos los retos. Si el servo «se arrastra» con velocidad 0, usa siempre «deten servo».",
    contenidos=["actuadores", "si… si no"], observar=["Distingue entrada (botón) y salida (motor)."])

# ------------------------------------------------------------------ 15
p = Prog([[servo_grados(0)],
          [al_empezar(), siempre(asigna("angulo", op(op(pot(), "*", 270), "/", 1023)), servo_grados(V("angulo")), espera(20))]], ["angulo"])
act(slug="la-barrera", n=15, grupo="motores", titulo="La barrera", edad=E10, tipo="motor", dif=2, min=20,
    mods=["pot", "s270"], puertos="Potenciómetro → puerto 7 · Servo de 270° → S2", conex="c-servo270",
    objetivo="Mover el servo de 270° a la posición que marque la rueda.",
    escena=(maquina("barrera", 175, 120, 1.2, 1) + coche(80, 150, 1.0, "#E5484D") + modulo(270, 60, "pot", 1.3) + flecha_giro(261, 60, 20), "Una barrera que sube y baja", "aula"),
    pasos=[("Conecta el <b>potenciómetro</b> al <b>puerto 7</b> y el <b>servo de 270°</b> a <b>S2</b>.", None, None),
           ("Haz clic con distintos ángulos: 0, 135 y 270.", "Este servo no da vueltas: va a una posición y se queda quieto.", p.html([0])),
           ("Crea la variable <b>angulo</b> (sin tilde) y conviértela.", "La rueda da de 0 a 1023 y el servo quiere de 0 a 270: multiplica por 270 y divide entre 1023.", p.html([1]))],
    prog=p, predice="Con la rueda a la mitad (unos 512), ¿en qué ángulo se pondrá?",
    sube=["Barrera de parking: con el botón, que suba, espere 3 segundos y baje.", "Que la pantalla muestre el ángulo.", "Cambia 270 por 90. ¿Cuánto se mueve ahora?"],
    docente="Este es el motor del reto Rompedor y de la Barrera de parking. Antes de montar un brazo, pon el servo en 135° para centrarlo.",
    contenidos=["ángulos", "proporcionalidad"], observar=["Transforma un rango de números en otro (regla de tres)."])

# ------------------------------------------------------------------ 16 NUEVA
p = Prog([[al_empezar(), siempre(asigna("v", joy("X")),
                                 si(op(op(V("v"), ">", -15), "y", op(V("v"), "<", 15)), servo_para(), sino=[servo_vel(V("v"))]))]], ["v"])
act(slug="ventilador", n=16, grupo="motores", titulo="Ventilador con joystick", edad=E10, tipo="motor", dif=3, min=20, nueva=True,
    mods=["joy", "s360"], puertos="Joystick → puerto 3 · Servo de 360° → S2", conex="c-servo360",
    objetivo="Controlar la velocidad y el sentido del motor con el joystick.",
    escena=(placa(95, 100, .9, "-80", hl=(3, "S")) + G(240, 85, "".join(G(0, 0, P("M0 0 C 10 -10 10 -34 0 -38 C -10 -34 -10 -10 0 0z", fill="#7FD3FF", w=2), 1, a) for a in (0, 120, 240)) + C(0, 0, 6, "#fff", f'stroke="{INK}" stroke-width="1.5"'), 1.3, 15) + modulo(205, 160, "joy", 1.0) + "".join(P(f"M{270+i*8} {60+i*12} q 10 -4 18 2", stroke="#9aa8b6", w=2) for i in range(3)), "Un ventilador que manejas con la palanca", "aula"),
    pasos=[("Conecta el <b>joystick</b> al <b>puerto 3</b> y el <b>servo de 360°</b> a <b>S2</b>.", None, None),
           ("Guarda la posición X del joystick en la variable <b>v</b>.", "Va de -100 (izquierda) a 100 (derecha).", frag(asigna("v", joy("X")))),
           ("Usa <b>v</b> como velocidad.", "Un número negativo hace girar al revés.", frag(servo_vel(V("v")))),
           ("Si la palanca está casi en el centro, para el motor.", "Es la «zona muerta»: evita que el motor tiemble cuando sueltas la palanca.", p.html())],
    prog=p, predice="¿Qué pasa si quitas la zona muerta y sueltas la palanca?",
    sube=["Que el eje Y cambie el sentido y el X la velocidad.", "Que la pantalla diga «IZQUIERDA», «PARADO» o «DERECHA».", "Prepara el programa del reto Comba: es casi el mismo."],
    contenidos=["números negativos", "operador «y»", "zona muerta"], observar=["Usa números negativos para expresar sentido."])
