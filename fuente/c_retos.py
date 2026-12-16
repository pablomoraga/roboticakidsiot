"""Retos: máquinas con montaje paso a paso (8 del kit + 2 de transformación)."""
from blocks import *
from escenas import *

RETOS = []


def reto(**k):
    k.setdefault("personas", "Equipos de 2 o 3")
    RETOS.append(k)


GENERAL_MONTAJE = [
    "<b>Antes de montar un brazo en un servo, centra el servo con un programa</b> (270° → 135°; 360° → parado). Así el brazo no choca al arrancar.",
    "<b>Recoge los cables RJ11</b> con una goma o una brida en la base: que no rocen con nada que gire.",
    "<b>Fija la placa a la base</b> con dos vigas o pasadores para que no se mueva al vibrar la máquina.",
    "<b>Comprueba que los ejes giran sueltos</b> antes de conectar el motor: si cuesta moverlos con la mano, el servo se forzará.",
]

# ------------------------------------------------------------------ R1 balancín
p = Prog([[servo_vel(40)], [servo_para()],
          [al_empezar(), texto("¡Al balancín!"), siempre(servo_vel(40))]], libs=("led",))
reto(slug="balancin", n=1, titulo="Balancín", sub="Un balancín que sube y baja solo", edad="8", dif=1, min=50, pasos_n=20,
     mods=["s360"], conex="r-balancin", puertos="Servo de 360° → S2",
     mision="Construye un balancín que suba y baje sin que nadie lo empuje: así un niño solo también puede jugar.",
     escena=(maquina("balancin", 160, 110, 1.6) + persona(70, 120, .5, 0) + persona(250, 92, .5, 1) + R(0, 150, 320, 40, "#8fcb6b"), "Un balancín que se mueve solo", "parque"),
     ciencia=("La palanca", "El brazo del balancín es una <b>palanca</b>: una barra que gira sobre un punto de apoyo. Si un lado baja, el otro sube. Otras palancas: unas tijeras, un abridor o una carretilla."),
     programa=[("Prueba el motor haciendo clic en estos bloques.", "Comprueba que el balancín sube y baja antes de programar nada más.", p.html([0, 1])),
               ("Al empezar, que la pantalla salude.", None, frag(al_empezar(), texto("¡Al balancín!"))),
               ("Pon el motor a girar por siempre.", "El balancín se mueve mientras el motor gira.", frag(siempre(servo_vel(40))))],
     prog=p, predice="Si cambias la velocidad de 40 a 80, ¿el balancín subirá más alto o más rápido?",
     pistas=["¿Qué bloque repite algo para siempre?", "Dentro solo necesitas una orden: poner el servo a una velocidad."],
     niveles=["Sube y baja sin parar.", "Añade el botón (puerto 2) para ponerlo en marcha y pararlo.", "Que «descanse» de vez en cuando y que la pantalla cuente las subidas."],
     mejoras=["<b>Iguala los dos lados.</b> Pon el mismo número de piezas (o de figuras) en cada extremo: si un lado pesa más, el motor sufre al subirlo.",
              "<b>Pon topes.</b> Una viga vertical bajo cada extremo evita que el brazo golpee la base y hace el movimiento más suave.",
              "<b>Quita holgura del eje.</b> Usa casquillos a los dos lados del brazo para que no se desplace hacia los lados."],
     test=[("¿Qué máquina simple es el balancín?", ["Una polea", "Una palanca", "Un engranaje"], 1),
           ("¿A qué conector va el servo?", ["Puerto 2", "S1", "S2"], 2),
           ("Con velocidad 0, el servo…", ["gira muy deprisa", "se para", "cambia de sentido"], 1)],
     docente="En el documento original el servo aparece en «D13»: es una errata de la versión kidsUNO. Conéctalo a S2 (en los bloques, «1 (io33)»). Buen momento para trabajar la palanca: probar a mover el punto de apoyo.",
     contenidos=["bucle", "actuadores", "palanca"])

# ------------------------------------------------------------------ R2 mezclador
p = Prog([[al_empezar(), asigna("encendido", False),
           siempre(espera_hasta(tocando()), asigna("encendido", no(V("encendido"))),
                   si(V("encendido"), servo_vel(60), sino=[servo_para()]), espera_hasta(no(tocando())))]], ["encendido"])
bug = Prog([[al_empezar(), asigna("encendido", False),
             siempre(si(tocando(), asigna("encendido", no(V("encendido")))), si(V("encendido"), servo_vel(60), sino=[servo_para()]))]], ["encendido"])
reto(slug="mezclador", n=2, titulo="Mezclador", sub="Una hormigonera que se enciende con el dedo", edad="8", dif=2, min=50, pasos_n=17,
     mods=["tactil", "s360"], conex="r-mezclador", puertos="Sensor táctil → puerto 2 · Servo de 360° → S2",
     mision="Haz que el mezclador se encienda con un toque y se apague con otro, para que se pueda usar con las manos llenas de cemento.",
     escena=(maquina("mezclador", 150, 100, 1.6) + persona(265, 100, .8, 2, "risa", brazo="señala"), "Una hormigonera que gira con un toque", "obra"),
     ciencia=("Girar para mezclar", "Al girar, los materiales suben por la pared, caen y se mezclan. Si gira demasiado rápido, todo se queda pegado a la pared. Por eso las hormigoneras giran despacio."),
     programa=[("Crea la variable <b>encendido</b> y empieza en falso.", "Sirve para que la placa <b>recuerde</b> si el mezclador está en marcha.", frag(al_empezar(), asigna("encendido", False))),
               ("Espera un toque y cambia la variable al contrario.", "El bloque <b>no</b> cambia verdadero por falso y al revés.", frag(espera_hasta(tocando()), asigna("encendido", no(V("encendido"))))),
               ("Si está encendido, gira; si no, para.", None, frag(si(V("encendido"), servo_vel(60), sino=[servo_para()]))),
               ("Espera a que quiten el dedo y mételo todo en «por siempre».", "Igual que en el contador de toques.", p.html())],
     prog=p, predice="Si solo escribes «si tocas, gira; si no, para», ¿seguirá girando al quitar el dedo?",
     error=(bug, "Este programa debería encender y apagar con cada toque, pero se vuelve loco.", "¿Cuántas vueltas da «por siempre» mientras tu dedo toca el sensor?",
            "Mientras el dedo está encima, el bucle da muchas vueltas y cambia la variable cada vez. Hay que esperar a que se toque y después a que se suelte."),
     pistas=["Para recordar se usan las variables.", "No olvides esperar a que quiten el dedo."],
     niveles=["Un toque enciende y otro apaga.", "Que la pantalla diga «MEZCLANDO» o «PARADO».", "Que cada toque cambie el sentido de giro: mezclar y descargar."],
     mejoras=["<b>Baja el centro de gravedad.</b> Añade un par de vigas pesadas en la base: el pórtico alto se tambalea cuando las palas giran.",
              "<b>Coloca un recipiente fijo</b> (un vaso de yogur pegado con masilla) debajo de las palas para mezclar de verdad arroz o legumbres.",
              "<b>Aleja el sensor táctil</b> del motor con una viga: así nadie mete la mano cerca de las palas al tocarlo."],
     test=[("¿Para qué sirve la variable «encendido»?", ["Para medir la velocidad", "Para recordar si está en marcha", "Para contar toques"], 1),
           ("¿Qué hace el bloque «no»?", ["Cambia verdadero por falso", "Para el programa", "Borra la variable"], 0),
           ("¿Por qué las hormigoneras giran despacio?", ["Para gastar menos", "Para que se mezcle bien", "Porque pesan"], 1)],
     docente="«Caza el error» muestra un fallo muy frecuente: cambiar de estado mientras se mantiene pulsado. Pide que lo expliquen con sus palabras antes de arreglarlo.",
     contenidos=["variables booleanas", "interruptor", "esperar hasta"])

# ------------------------------------------------------------------ R3 molino
p = Prog([[al_empezar(), siempre(asigna("velocidad", op(op(pot(), "*", 100), "/", 1023)), servo_vel(V("velocidad")), texto(V("velocidad")))]],
         ["velocidad"], libs=("led",))
reto(slug="molino", n=3, titulo="Molino de viento", sub="Tú decides cuánto viento sopla", edad="10", dif=2, min=50, pasos_n=25,
     mods=["pot", "s360"], conex="r-molino", puertos="Potenciómetro → puerto 7 · Servo de 360° → S2",
     mision="Controla la velocidad de las aspas con el potenciómetro: cuanto más gires la rueda, más rápido.",
     escena=(maquina("molino", 150, 100, 1.5) + modulo(262, 140, "pot", 1.3) + flecha_giro(254, 140, 20) + "".join(P(f"M{30+i*14} {60+i*20} q 20 -8 40 0", stroke="#9aa8b6", w=2.4) for i in range(3)), "Un molino con viento a medida", "cielo"),
     ciencia=("Transmisión", "El motor no mueve las aspas directamente: hace girar una rueda y la <b>transmisión</b> lleva ese giro hasta arriba, como la cadena de una bici. Si la rueda de arriba es más pequeña, las aspas giran más rápido que el motor."),
     programa=[("Espía el potenciómetro y apunta el mínimo y el máximo.", "Usa el programa de «La sirena loca».", None),
               ("Convierte el número a velocidad (de 0 a 100).", "Multiplica por 100 y divide entre 1023.", frag(asigna("velocidad", op(op(pot(), "*", 100), "/", 1023)))),
               ("Usa la velocidad en el motor y enséñala en la pantalla, por siempre.", None, p.html())],
     prog=p, predice="Si el potenciómetro marca 512, ¿qué velocidad tendrá el motor?",
     pistas=["El potenciómetro da de 0 a 1023, pero la velocidad va de 0 a 100.", "Repite la lectura por siempre para que responda al girar."],
     niveles=["Más rueda, más viento.", "Que con la rueda en el centro se pare y a cada lado gire en un sentido.", "Que suene una nota más aguda cuanto más rápido gire."],
     mejoras=["<b>Aspas ligeras y simétricas.</b> Si una aspa pesa más, el molino da tirones. Usa las mismas piezas en las cuatro.",
              "<b>Refuerza la torre</b> con dos vigas en diagonal (triángulos): una torre alta y estrecha vibra mucho.",
              "<b>Tensa la transmisión.</b> Si la goma o la cadena patina, aleja un poco los ejes o añade una rueda tensora."],
     test=[("¿Qué lleva el giro del motor hasta las aspas?", ["La transmisión", "El sensor", "La pantalla"], 0),
           ("El potenciómetro marca 1023. ¿Qué velocidad sale?", ["10", "100", "1023"], 1),
           ("¿A qué puerto va el potenciómetro?", ["2", "7", "S2"], 1)],
     docente="Cambio respecto a la versión anterior: antes se dividía entre 10 y la velocidad podía pasar de 100. Ahora se convierte con una regla de tres, como en «La barrera». Ocasión para contar dientes y predecir vueltas.",
     contenidos=["sensor analógico", "proporcionalidad", "transmisión"])

# ------------------------------------------------------------------ R4 noria
p = Prog([[al_empezar(), siempre(si(op(vapor(), ">", 300), servo_para(), texto("¡LLUEVE!"), nota("la", 1, 300), sino=[servo_vel(30)]))]], libs=("led",))
bug = Prog([[al_empezar(), siempre(si(op(vapor(), "<", 300), servo_para(), sino=[servo_vel(30)]))]])
reto(slug="noria", n=4, titulo="Noria", sub="Una noria que se para cuando llueve", edad="10", dif=2, min=50, pasos_n=24,
     mods=["vapor", "zumbador", "s360"], conex="r-noria", puertos="Vapor → puerto 7 · Zumbador → puerto 6 · Servo de 360° → S2",
     mision="Haz que la noria gire y que, si empieza a llover, se pare y suene una alarma.",
     escena=(maquina("noria", 140, 92, 1.3) + "".join(gota(x, y) for x, y in [(240, 40), (270, 70), (300, 30), (250, 110)]) + nube(240, 20, 1.1, "#9aa8b6") + modulo(270, 160, "vapor", 1.1), "Una noria que se para con la lluvia", "feria"),
     ciencia=("Los engranajes", "Dos engranajes encajados giran <b>en sentido contrario</b>. Si el pequeño mueve al grande, el grande gira más despacio pero con más fuerza. Por eso la noria gira lenta y puede con su peso."),
     programa=[("Busca tu umbral: número en seco y con una gota.", "Como en «Alarma de lluvia» y en «Calibra».", None),
               ("Si el vapor pasa del umbral: para, avisa y pita.", None, frag(si(op(vapor(), ">", 300), servo_para(), texto("¡LLUEVE!"), nota("la", 1, 300)))),
               ("Si no, la noria gira despacio. Todo dentro de «por siempre».", None, p.html())],
     prog=p, predice="Si el engranaje del motor tiene 8 dientes y el de la rueda 40, ¿cuántas vueltas da el motor por cada vuelta de la noria?",
     error=(bug, "Esta noria debería pararse con lluvia, pero no se para nunca.", "¿El número del sensor sube o baja al mojarlo?",
            "El signo está al revés: al mojarse, el número <b>sube</b>, así que hay que usar «&gt; 300»."),
     pistas=["La noria tiene dos estados: lluvia y sin lluvia. ¿Qué bloque elige entre dos opciones?"],
     niveles=["Se para y avisa con lluvia; gira sin lluvia.", "Cuando deje de llover, que espere 5 segundos antes de arrancar.", "Que toque una melodía de feria mientras gira, con dos programas a la vez."],
     mejoras=["<b>Equilibra las cabinas.</b> Pon cabinas iguales y enfrentadas: una noria descompensada se para en el mismo sitio y fuerza el motor.",
              "<b>Saca el sensor fuera de la noria</b> con una viga, más alto que la placa: así la lluvia le llega antes y nunca moja la placa.",
              "<b>Tapa la placa</b> con un tejadillo de piezas planas. Una buena idea si vais a probar con agua de verdad."],
     test=[("Dos engranajes encajados giran…", ["en el mismo sentido", "en sentido contrario", "siempre igual de rápido"], 1),
           ("¿Qué es el umbral?", ["El número que separa seco de mojado", "La velocidad", "El volumen"], 0),
           ("Al mojar el sensor, su número…", ["baja", "sube", "no cambia"], 1)],
     docente="El documento original dice «placa kidsuno»: es la kidsIOT. «Caza el error» trabaja la confusión entre «&gt;» y «&lt;». Moja solo las rayas del sensor.",
     contenidos=["umbral", "si… si no", "engranajes"])

# ------------------------------------------------------------------ R5 comba
p = Prog([[al_empezar(), siempre(asigna("v", joy("X")),
                                 si(op(op(V("v"), ">", -15), "y", op(V("v"), "<", 15)), servo_para(), sino=[servo_vel(V("v"))]),
                                 si(op(V("v"), ">", 60), nota("do", 1, 50, 2)))]], ["v"])
reto(slug="comba", n=5, titulo="Máquina de saltar a la comba", sub="Tú controlas la cuerda", edad="10", dif=3, min=55, pasos_n=24,
     mods=["joy", "zumbador", "s360"], conex="r-comba", puertos="Joystick → puerto 3 · Zumbador → puerto 2 · Servo de 360° → S2",
     mision="Controla la velocidad y el sentido de la cuerda con el joystick, para que nadie tenga que dar a la comba.",
     escena=(maquina("comba", 160, 100, 1.6) + persona(160, 92, .7, 3, "risa", "coleta"), "Una máquina que da a la comba", "parque"),
     ciencia=("La manivela", "La cuerda está sujeta a una pieza que gira descentrada: una <b>manivela</b>. Al dar vueltas, la cuerda describe un círculo grande. Es el mecanismo de los pedales de una bici."),
     programa=[("Guarda la X del joystick en la variable <b>v</b>.", "En el centro da 0; a los lados, de -100 a 100.", frag(asigna("v", joy("X")))),
               ("Con zona muerta: si está casi en el centro, para; si no, gira a la velocidad v.", "Igual que en «Ventilador con joystick».",
                frag(si(op(op(V("v"), ">", -15), "y", op(V("v"), "<", 15)), servo_para(), sino=[servo_vel(V("v"))]))),
               ("Si va muy rápido, pita en el zumbador del puerto 2.", "Ojo: en este reto el zumbador va al puerto 2.", p.html())],
     prog=p, predice="Con la palanca a tope a la izquierda, ¿hacia dónde girará la cuerda?",
     pistas=["Un número negativo de velocidad hace girar al revés.", "La zona muerta evita que el motor tiemble al soltar la palanca."],
     niveles=["La cuerda gira, se para en el centro y cambia de sentido.", "Que el zumbador marque el ritmo como un metrónomo.", "Modo «difícil»: acelera poco a poco y cuenta los saltos."],
     mejoras=["<b>Cuerda ligera.</b> Usa un cordón fino o una goma de pelo larga: una cuerda pesada frena el motor y hace que el servo tiemble.",
              "<b>Ancla la máquina.</b> Pon peso sobre la base (un libro) o sujétala con un compañero: al girar, la manivela la hace bailar.",
              "<b>Dos máquinas enfrentadas.</b> Si tenéis dos kits, montad una a cada lado y manejadlas con el mismo joystick, como una comba de verdad."],
     test=[("¿Qué hace la manivela?", ["Hace un círculo amplio con la cuerda", "Frena el motor", "Mide la velocidad"], 0),
           ("Con el joystick en reposo, la velocidad es…", ["100", "0", "-100"], 1),
           ("¿Por qué el joystick va al puerto 3 verde?", ["Usa I2C", "Está roto", "Usa pilas"], 0)],
     docente="Revisión del programa: la versión anterior mezclaba bloques de tres bibliotecas (Servo, Tonos y KidsIOT). Ahora todo es KidsIOT Engineering, con zona muerta incluida. Si el joystick no responde, la pantalla dirá «Joystick not detected»: revisa el cable del puerto 3.",
     contenidos=["números negativos", "zona muerta", "manivela"])

# ------------------------------------------------------------------ R6 rompedor
golpe = [servo_grados(90), espera(300), servo_grados(180), espera(300)]
p = Prog([[servo_grados(180)], [al_empezar(), servo_grados(180), siempre(si(boton(), repite(5, *golpe)))]])
bug = Prog([[al_empezar(), siempre(si(boton(), repite(5, servo_grados(90), servo_grados(180))))]])
reto(slug="rompedor", n=6, titulo="Rompedor", sub="Un martillo para arreglar el asfalto", edad="10", dif=2, min=55, pasos_n=29,
     mods=["boton", "s270"], conex="r-rompedor", puertos="Botón → puerto 2 · Servo de 270° → S2",
     mision="Al pulsar el botón, el martillo golpea el suelo cinco veces y vuelve arriba.",
     escena=(maquina("rompedor", 150, 100, 1.4) + T(250, 60, "¡PAM!", 18, "#E5484D") + estrella(240, 130, 10), "Un vehículo con martillo", "obra"),
     ciencia=("Energía e impacto", "Cuando el martillo sube, gana <b>energía</b>; al bajar, la suelta de golpe. Cuanto más alto sube, más fuerte golpea. Así funcionan los martillos neumáticos de las obras."),
     programa=[("Busca tus ángulos: martillo arriba y martillo abajo.", "Haz clic con distintos números. Apúntalos: aquí usamos 180 (arriba) y 90 (abajo).", p.html([0])),
               ("Un golpe son dos movimientos con esperas.", "El servo tarda un poco en llegar.", frag(*golpe)),
               ("Si pulsan el botón, repite el golpe 5 veces.", None, p.html([1]))],
     prog=p, predice="Si quitas los bloques «espera», ¿golpeará más rápido o no llegará a golpear?",
     error=(bug, "Debería dar 5 golpes, pero el martillo solo tiembla.", "¿Cuánto tiempo tiene el servo para llegar abajo antes de la orden de subir?",
            "Faltan las esperas: la placa manda bajar y subir casi a la vez y el servo no tiene tiempo de moverse."),
     pistas=["Para golpear varias veces, usa «repite».", "Todo eso solo debe pasar si el botón está pulsado."],
     niveles=["Da 5 golpes y vuelve arriba.", "Que la pantalla cuente los golpes totales.", "Que cada pulsación dé un golpe más que la anterior."],
     mejoras=["<b>Centra el servo antes de montar el brazo</b> (180° = arriba). El documento original avisa de que falta este paso: sin él, el martillo puede chocar con la carrocería.",
              "<b>Brazo corto, golpe fuerte.</b> Cuanto más largo el brazo, más le cuesta al servo. Si tiembla, acorta la viga una o dos posiciones.",
              "<b>Pon una «zona de obras»</b>: una tira de plastilina en el suelo para ver las marcas de los golpes y medir la fuerza."],
     test=[("¿Qué servo usa el rompedor?", ["El de 360°", "El de 270°", "Los dos"], 1),
           ("¿Por qué hace falta esperar entre bajar y subir?", ["Para ahorrar pilas", "Para que el servo llegue", "No hace falta"], 1),
           ("¿Cuándo golpea más fuerte?", ["Si sube más alto", "Si es de colores", "Si va despacio"], 0)],
     docente="Los ángulos 90 y 180 son orientativos: dependen de cómo se haya montado el brazo. Por eso el primer paso es buscarlos.",
     contenidos=["posiciones del servo", "repetir", "tiempos de espera"])

# ------------------------------------------------------------------ R7 transportador
p = Prog([[al_empezar(), siempre(si(op(distancia(), "<", 10), servo_vel(50), espera(3000), sino=[servo_para()]))]])
bug = Prog([[al_empezar(), siempre(si(op(distancia(), "<", 100), servo_vel(50), sino=[servo_para()]))]])
reto(slug="transportador", n=7, titulo="Transportador", sub="Una cinta que arranca sola", edad="10", dif=2, min=50, pasos_n=16,
     mods=["ultra", "s360"], conex="r-transportador", puertos="Ultrasonidos (con adaptador) → puerto 9 · Servo de 360° → S2",
     mision="La cinta solo debe moverse cuando llega un objeto, para no gastar energía con la cinta vacía.",
     escena=(maquina("cinta", 150, 100, 1.5) + modulo(270, 80, "ultra", .8) + ondas(250, 80, 3, 180, "#2D7FF9"), "Una cinta que arranca al ver un objeto", "aula"),
     ciencia=("Sonido y eco", "El sensor lanza un sonido que no oímos y espera el rebote. Como el sonido viaja a unos 340 metros por segundo, con el tiempo del eco calcula la distancia."),
     programa=[("Espía la distancia con la cinta vacía y con un objeto delante.", "Usa el programa de «Sensor de aparcamiento».", None),
               ("Si hay un objeto a menos de 10 cm, mueve la cinta 3 segundos; si no, para.", "10 es tu umbral: elígelo con lo que mediste.", p.html())],
     prog=p, predice="¿Medirá lo mismo un peluche que una caja de cartón?",
     error=(bug, "Esta cinta debería moverse solo con un objeto, pero no para nunca.", "Compara el umbral con la distancia que mediste con la cinta vacía.",
            "El umbral de 100 cm es demasiado grande: la pared o la propia cinta ya están más cerca. Usa un umbral menor que la distancia con la cinta vacía."),
     pistas=["Hay dos situaciones: con objeto (distancia pequeña) y sin objeto (grande)."],
     niveles=["Se mueve con un objeto y se para sin él.", "Que la pantalla cuente los objetos (mira el reto 10).", "Que pite si un objeto se queda atascado mucho tiempo."],
     mejoras=["<b>Tensa la cinta.</b> Si las orugas patinan, separa un poco los ejes o añade un eslabón menos.",
              "<b>Pon guías laterales</b> con vigas finas para que los objetos no se caigan por los lados.",
              "<b>Sensor a la altura del objeto</b> y un poco inclinado hacia abajo: los objetos bajos pasan por debajo del «grito» del sensor si está muy alto."],
     test=[("¿Qué mide el ultrasonidos?", ["La luz", "La distancia", "El peso"], 1),
           ("¿Qué animal usa el eco?", ["El murciélago", "La gallina", "El caracol"], 0),
           ("Si el umbral es más grande que la distancia con la cinta vacía…", ["no se mueve nunca", "se mueve siempre", "funciona bien"], 1)],
     docente="Revisión: cuando no hay eco, la biblioteca devuelve 400 (no 0). Los objetos blandos o inclinados devuelven peor el eco: buena pregunta de investigación.",
     contenidos=["sensor de distancia", "umbral", "eco"])

# ------------------------------------------------------------------ R8 grúa
p = Prog([[al_empezar(), asigna("altura", 135), servo_grados(V("altura"), SERVO2),
           siempre(asigna("tecla", ir()),
                   si(op(V("tecla"), "=", 68), servo_vel(40, ANTI, 0.2)),
                   si(op(V("tecla"), "=", 67), servo_vel(40, HOR, 0.2)),
                   si(op(op(V("tecla"), "=", 70), "y", op(V("altura"), "<", 260)), aumenta("altura", 10)),
                   si(op(op(V("tecla"), "=", 21), "y", op(V("altura"), ">", 10)), aumenta("altura", -10)),
                   servo_grados(V("altura"), SERVO2))]], ["tecla", "altura"])
reto(slug="grua", n=8, titulo="Grúa de obra", sub="Manéjala con el mando a distancia", edad="12", dif=3, min=100, pasos_n=38,
     mods=["ir", "s360", "s270"], conex="r-grua", puertos="Receptor IR → puerto 2 · Servo de 270° → S1 · Servo de 360° → S2",
     mision="La grúa gira con ← y →, y sube y baja la pluma con ↑ y ↓, para trabajar en sitios peligrosos desde lejos.",
     escena=(maquina("grua", 140, 90, 1.4) + mando_ir(270, 110, 1.5) + ondas(240, 100, 3, 180, "#E5484D"), "Una grúa con mando a distancia", "obra"),
     ciencia=("Contrapeso", "Para no volcar, las grúas llevan un <b>contrapeso</b> al otro lado de la pluma, como un balancín. ¿Dónde está el de tu grúa?"),
     programa=[("Apunta los códigos de ← → ↑ ↓ de tu mando.", "Con el programa de «El mando mágico».", None),
               ("Al empezar, pon la altura en 135 (la mitad).", "En este reto hay dos servos: el de la pluma es el «2 (io32)», conector S1.", frag(al_empezar(), asigna("altura", 135), servo_grados(V("altura"), SERVO2))),
               ("← y → hacen girar la grúa un momento.", "«durante 0.2 segundos» y se para solo.", frag(si(op(V("tecla"), "=", 68), servo_vel(40, ANTI, 0.2)))),
               ("↑ y ↓ suben o bajan la altura de 10 en 10, sin pasarse de los límites.", "Cambia 68, 67, 70 y 21 por tus códigos.", p.html())],
     prog=p, predice="Si pulsas ↑ veinte veces seguidas, ¿hasta qué ángulo subirá la pluma?",
     pistas=["El servo de 360° (S2) gira la grúa y el de 270° (S1) mueve la pluma.", "«recibe el código IR» espera hasta que pulses."],
     niveles=["Gira y sube y baja la pluma con las flechas.", "Que la tecla OK vuelva a la posición inicial.", "Carrera de transporte: ¿qué equipo mueve 5 piezas antes?"],
     mejoras=["<b>Añade contrapeso</b> detrás de la pluma (piezas pesadas o la caja de pilas): la grúa deja de cabecear al subir.",
              "<b>Gancho que no se suelta:</b> dobla un clip como gancho y átalo con hilo a la pluma para levantar cargas ligeras.",
              "<b>Reparte en dos sesiones:</b> son 38 pasos. Primero la torre y la base; después la pluma y los motores."],
     test=[("¿Para qué sirve el contrapeso?", ["Para que no vuelque", "Para que gire rápido", "Para decorar"], 0),
           ("¿Qué motor mueve la pluma?", ["El de 360° (S2)", "El de 270° (S1)", "El zumbador"], 1),
           ("¿Cómo sabe la placa qué tecla pulsas?", ["Por el color", "Por el código", "Por el ruido"], 1)],
     docente="Revisión del programa: ahora la altura tiene límites (10–260) y la grúa empieza centrada. Del manual de ardutaller/franciscojose.es.",
     contenidos=["códigos", "dos motores", "límites"])

# ------------------------------------------------------------------ R9 NUEVO barrera de parking
p = Prog([[servo_grados(135)],
          [al_empezar(), servo_grados(135), siempre(si(op(distancia(), "<", 15), nota("do", 1, 100), servo_grados(45), espera(3000), servo_grados(135)))]])
reto(slug="barrera-parking", n=9, titulo="Barrera de parking", sub="Se abre sola cuando llega un coche", edad="10", dif=2, min=50, pasos_n=0, nueva=True,
     transforma="rompedor",
     mods=["ultra", "zumbador", "s270"], conex="c-servo270", puertos="Ultrasonidos → puerto 9 · Zumbador → puerto 6 · Servo de 270° → S2",
     mision="Inventa la barrera de un aparcamiento: cuando un coche se acerca, pita, sube, espera 3 segundos y baja.",
     escena=(maquina("barrera", 190, 112, 1.3, 1) + coche(90, 150, 1.1) + modulo(160, 165, "ultra", .6) + ondas(140, 160, 3, 180, "#2D7FF9"), "Una barrera que se abre sola", "aula"),
     ciencia=("Sensores en la calle", "Las barreras de los aparcamientos detectan los coches con sensores en el suelo o en el poste. Algunos usan ultrasonidos, como el tuyo."),
     montaje_libre=["Monta un <b>poste</b> con dos vigas verticales sobre una placa base.",
                    "Fija el <b>servo de 270°</b> en lo alto del poste con el eje hacia fuera. Antes, céntralo en 135°.",
                    "Pon una <b>viga larga</b> (la barrera) en el eje del servo, horizontal.",
                    "Coloca el <b>ultrasonidos</b> en la base, mirando hacia donde llegan los coches.",
                    "Puedes aprovechar el brazo del <b>Rompedor</b> como barrera."],
     programa=[("Busca los ángulos de barrera bajada y barrera subida.", "Aquí usamos 135 (bajada) y 45 (subida).", p.html([0])),
               ("Si un coche está a menos de 15 cm: pita, sube, espera 3 segundos y baja.", None, p.html([1]))],
     prog=p, predice="¿Qué pasa si el coche se queda parado debajo de la barrera?",
     pistas=["Usa el programa de «La barrera» para encontrar los ángulos.", "El ultrasonidos da 400 si no ve nada."],
     niveles=["Sube al llegar un coche y baja sola.", "Que no baje mientras haya un coche delante.", "Que cuente los coches y diga «COMPLETO» al llegar a 5."],
     mejoras=["<b>Barrera ligera:</b> usa vigas finas, o una pajita con pegatinas rojas y blancas.",
              "<b>Pon un tope</b> en el poste para que la barrera descanse en horizontal sin forzar el servo.",
              "<b>Señal de tráfico:</b> añade la pantalla de la placa con «LIBRE» u «OCUPADO»."],
     test=[("¿Qué servo usa la barrera?", ["El de 270°", "El de 360°"], 0),
           ("¿Qué hace la barrera si no ve nada?", ["Sube", "Se queda bajada", "Pita"], 1)],
     docente="Reto de transformación: no tiene instrucciones cerradas. Es ideal para la sesión 8 del taller o para equipos que terminan pronto.",
     contenidos=["diseño", "sensor de distancia", "posiciones del servo"])

# ------------------------------------------------------------------ R10 NUEVO cinta contadora
p = Prog([[al_empezar(), asigna("cajas", 0), texto(V("cajas")),
           siempre(servo_vel(40), espera_hasta(op(distancia(), "<", 10)), aumenta("cajas", 1), nota("mi", 1, 100), texto(V("cajas")),
                   espera_hasta(op(distancia(), ">", 15)))]], ["cajas"], libs=("led",))
reto(slug="cinta-contadora", n=10, titulo="Cinta contadora", sub="Cuenta los paquetes de la fábrica", edad="12", dif=3, min=45, pasos_n=0, nueva=True,
     transforma="transportador",
     mods=["ultra", "zumbador", "s360"], conex="r-transportador", puertos="Ultrasonidos → puerto 9 · Zumbador → puerto 6 · Servo de 360° → S2",
     mision="Con el transportador del reto 7, cuenta los paquetes que pasan y enseña el total en la pantalla.",
     escena=(maquina("cinta", 140, 110, 1.4) + placa(270, 50, .55, "12") + modulo(250, 130, "ultra", .7), "Una cinta que cuenta paquetes", "aula"),
     ciencia=("Contar en las fábricas", "Las fábricas cuentan lo que producen con sensores en las cintas. Si una caja tapa el sensor mucho rato, la cuentan una sola vez: por eso hay que esperar a que pase."),
     montaje_libre=["Usa el <b>Transportador</b> del reto 7 tal cual.", "Gira el ultrasonidos para que mire <b>a través</b> de la cinta, a la altura de los paquetes."],
     programa=[("Crea la variable <b>cajas</b> y empieza en 0.", None, frag(al_empezar(), asigna("cajas", 0))),
               ("La cinta gira. Espera a que llegue un paquete, suma 1 y pita.", None, frag(servo_vel(40), espera_hasta(op(distancia(), "<", 10)), aumenta("cajas", 1), nota("mi", 1, 100))),
               ("Enséñalo y espera a que el paquete se aleje.", "Si no, contaría el mismo paquete muchas veces, como en el contador de toques.", p.html())],
     prog=p, predice="Si dos paquetes pasan pegados, ¿cuántos contará?",
     pistas=["Es el mismo truco de las dos esperas del contador de toques."],
     niveles=["Cuenta los paquetes que pasan.", "Que al llegar a 10 pare la cinta y diga «LOTE LISTO».", "Que mida cuánto tarda cada paquete (cronómetro) y avise si la cinta va lenta."],
     mejoras=["<b>Separa los paquetes</b> con una rampa o una puerta antes del sensor, para que lleguen de uno en uno.",
              "<b>Pon un fondo</b> (una pared de cartón) al otro lado de la cinta, a unos 20 cm: el sensor mide mejor contra algo fijo."],
     test=[("¿Por qué esperamos a que el paquete se aleje?", ["Para contarlo una sola vez", "Para que la cinta pare"], 0),
           ("¿Qué distancia da el sensor sin paquete?", ["Grande", "Cero"], 0)],
     docente="Reto de ampliación para quien termina el Transportador. Conecta con Matemáticas (recuento, tablas) y con la industria 4.0.",
     contenidos=["variables", "esperar hasta", "detección de flancos"])

# ------------------------------------------------------------------ errores frecuentes de montaje (página aparte)
