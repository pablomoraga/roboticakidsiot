"""Taller de 10 sesiones de 1 hora (8–13 años)."""
from escenas import *

# enlaces: ("c", slug) comenzamos · ("r", slug) retos · ("e", slug) experto · ("p", ruta) página
S = []


def ses(**k):
    S.append(k)


ses(n=1, slug="sesion-01", titulo="¡Hola, kidsIOT!", sub="Conocemos la placa y hacemos el primer programa",
    objetivo="Conectar la placa a MicroBlocks y que la pantalla diga nuestro nombre.",
    escena=(placa(110, 95, 1.1, "Hola!") + persona(245, 85, .8, 0, "risa", brazo="arriba") + persona(290, 110, .7, 3, "sonrisa", "coleta"), "Primer encuentro con la placa", "aula"),
    preparar=["Probar antes cada ordenador: Chrome o Edge abre <b>microblocks.fun</b> y reconoce la placa por USB.",
              "Cargar la biblioteca <b>KidsIOT Engineering</b> una vez para comprobar que aparece.",
              "Un kit por equipo, revisado con la lista de piezas. Etiquetar las cajas con el número de equipo."],
    agenda=[(10, "Bienvenida y equipos", "Equipos de 2 o 3 con roles que rotan cada sesión: <b>ingeniería</b> (cables y piezas), <b>programación</b> (ratón) y <b>comunicación</b> (lee los pasos y cuenta lo aprendido).", None),
            (10, "Conoce la placa", "Proyecta la placa y jugad a «¿dónde está…?»: el puerto 6, la pantalla, el cable USB, los conectores de los servos.", ("p", "conoce/la-placa.html")),
            (10, "Conectar con MicroBlocks", "Todos a la vez, paso a paso: abrir MicroBlocks, conectar por USB y añadir la biblioteca.", ("p", "empezar/conectar.html")),
            (20, "Actividad 1 y 2", "¡Hola, placa! y, quien termine, Cuenta atrás.", ("c", "hola-placa")),
            (10, "Cierre", "Cada equipo enseña su mensaje. Pregunta: ¿qué es un programa?", None)],
    acts=[("c", "hola-placa"), ("c", "cuenta-atras")],
    facil="Dar el programa ya montado (botón «Abrir en MicroBlocks») y que solo cambien el texto.",
    reto="Que el mensaje se repita para siempre y aparezca otro al terminar la cuenta atrás.",
    evaluar=["Conecta la placa y la reconoce MicroBlocks.", "Ordena bloques en secuencia."],
    cierre="¿Qué orden le darías a la placa si fuera tu ayudante?")

ses(n=2, slug="sesion-02", titulo="Música y botones", sub="La placa suena y responde",
    objetivo="Usar el zumbador y el botón: salidas y entradas.",
    escena=(placa(100, 100, 1.0, "Ding!", hl=(2, 6)) + modulo(230, 140, "boton", 1.3) + nota_m(230, 50, 1.4) + nota_m(265, 40), "La placa suena al pulsar", "aula"),
    preparar=["Zumbador y botón a mano en cada kit.", "Tener proyectada la tabla de puertos por colores."],
    agenda=[(5, "Repaso", "¿Qué hicimos? Cambio de roles.", None),
            (10, "Entradas y salidas", "¿Qué módulos «sienten» y cuáles «hacen»? Clasificad los módulos del kit en dos montones.", ("p", "conoce/modulos.html")),
            (15, "Música, maestro", "Secuencias y repeticiones con «Fray Santiago».", ("c", "musica-maestro")),
            (20, "El timbre", "El truco del espía y el bloque «si».", ("c", "el-timbre")),
            (10, "Cierre", "Concierto de timbres: cada equipo inventa su sonido.", None)],
    acts=[("c", "musica-maestro"), ("c", "el-timbre")],
    facil="Empezar por el timbre con una sola nota.", reto="Contador de toques (actividad 5).",
    evaluar=["Distingue entrada y salida.", "Usa «si» para tomar una decisión."],
    cierre="¿Qué aparatos de casa tienen entradas y salidas?")

ses(n=3, slug="sesion-03", titulo="Juegos con la placa", sub="Variables, azar y tiempo",
    objetivo="Guardar datos en variables para hacer un dado y un juego de reflejos.",
    escena=(placa(100, 100, 1.0, "5", hl=(2,)) + dado(225, 70, 5, 1.4) + cronometro(270, 130, 1.3), "Dado y reflejos", "aula"),
    preparar=["Hoja para apuntar 30 tiradas del dado (tabla de frecuencias).", "Cronometrad una pareja en la pizarra digital para el ejemplo."],
    agenda=[(10, "Contador de toques", "Qué es una variable: una caja con nombre que guarda un número.", ("c", "contador-toques")),
            (20, "Dado electrónico", "Tirad 30 veces y apuntad cuántas veces sale cada número.", ("c", "dado")),
            (20, "Juego de reflejos", "¿Quién reacciona antes? Cada pareja hace 3 intentos.", ("c", "reflejos")),
            (10, "Cierre", "Gráfico de la clase con las tiradas del dado y los tiempos de reacción.", None)],
    acts=[("c", "contador-toques"), ("c", "dado"), ("c", "reflejos")],
    facil="Dado sin redoble.", reto="Récord de la clase guardado en una variable.",
    evaluar=["Crea y usa una variable.", "Recoge datos y los compara."],
    cierre="¿El dado es justo? ¿Cómo lo sabéis?")

ses(n=4, slug="sesion-04", titulo="Sensores que miden", sub="Números que cambian",
    objetivo="Leer sensores analógicos y elegir un umbral.",
    escena=(placa(95, 100, .95, "512", hl=(6, 7)) + modulo(220, 70, "pot", 1.3) + modulo(225, 140, "vapor", 1.3) + gota(275, 125) + gota(290, 150), "Rueda y lluvia", "aula"),
    preparar=["Vaso con un poco de agua y papel para secar por equipo.", "Explicar antes: <b>nunca</b> se moja la placa."],
    agenda=[(10, "Digital o analógico", "El botón dice sí o no; la rueda dice un número. Proyecta la ficha de sensores.", ("p", "conoce/modulos.html")),
            (20, "La sirena loca", "Del número al sonido.", ("c", "sirena-loca")),
            (20, "Alarma de lluvia", "Medir seco y mojado y elegir el umbral.", ("c", "alarma-lluvia")),
            (10, "Cierre", "Rellenad la hoja «Calibra» con los números de vuestro kit: la usaréis en los retos.", ("e", "calibra"))],
    acts=[("c", "sirena-loca"), ("c", "alarma-lluvia")],
    facil="Dar el umbral ya calculado.", reto="Theremin invisible o Las cuatro direcciones.",
    evaluar=["Distingue sensor digital y analógico.", "Elige un umbral a partir de medidas."],
    cierre="¿Dónde hay sensores en el colegio?")

ses(n=5, slug="sesion-05", titulo="Distancia y mando", sub="Sentir sin tocar",
    objetivo="Medir distancias con ultrasonidos y dar órdenes con el mando.",
    escena=(coche(100, 150, 1.2) + modulo(175, 132, "ultra", .7) + ondas(200, 132, 3, 0, "#2D7FF9") + mando_ir(275, 80, 1.4), "Ultrasonidos y mando", "aula"),
    preparar=["Revisar adaptadores del ultrasonidos (VCC, Trig, Echo, GND).", "Pilas del mando sin el plástico."],
    agenda=[(5, "Repaso", "¿Qué es un umbral?", None),
            (20, "Sensor de aparcamiento", "Como los murciélagos.", ("c", "sensor-aparcamiento")),
            (25, "El mando mágico", "Apuntad los códigos de las teclas en la hoja «Calibra».", ("c", "mando-magico")),
            (10, "Cierre", "Mira el mando con la cámara del móvil: ¿ves la luz?", None)],
    acts=[("c", "sensor-aparcamiento"), ("c", "mando-magico"), ("c", "theremin")],
    facil="Solo espiar la distancia y decir «cerca» o «lejos».", reto="Theremin invisible.",
    evaluar=["Usa una variable para guardar una medida.", "Relaciona códigos y acciones."],
    cierre="¿Qué otros aparatos usan luz que no vemos?")

ses(n=6, slug="sesion-06", titulo="Motores", sub="Los dos servos del kit",
    objetivo="Mover el servo de 360° (velocidad) y el de 270° (ángulo).",
    escena=(servo(110, 100, 2.2, "360", 0, False) + flecha_giro(92, 96, 30) + servo(235, 100, 2.2, "270", 45), "Los dos servos", "aula"),
    preparar=["Explicar el conector del servo: marrón a G, rojo a V, naranja a S.", "Pilas cargadas: los servos gastan mucho."],
    agenda=[(10, "Dos servos, dos trabajos", "Uno gira sin parar (ruedas, cintas) y otro va a una posición (barreras, brazos).", ("p", "conoce/servos.html")),
            (15, "Motor en marcha", "Velocidad y sentido.", ("c", "motor-en-marcha")),
            (15, "La barrera", "Ángulos y regla de tres.", ("c", "la-barrera")),
            (15, "Ventilador con joystick", "Números negativos y zona muerta.", ("c", "ventilador")),
            (5, "Cierre", "Elegid el reto de las próximas sesiones.", ("p", "retos/index.html"))],
    acts=[("c", "motor-en-marcha"), ("c", "la-barrera"), ("c", "ventilador")],
    facil="Solo los bloques sueltos de prueba.", reto="Barrera que sube 3 segundos al pulsar.",
    evaluar=["Diferencia velocidad y posición.", "Centra el servo antes de montar."],
    cierre="¿Qué máquinas de la calle usan cada tipo de motor?")

ses(n=7, slug="sesion-07", titulo="Nuestra primera máquina", sub="Montar y programar un reto sencillo",
    objetivo="Montar una máquina siguiendo instrucciones y programarla.",
    escena=(maquina("balancin", 110, 110, 1.2) + maquina("mezclador", 240, 100, 1.1), "Balancín y mezclador", "parque"),
    preparar=["Asignar retos: <b>Balancín</b> (más fácil) o <b>Mezclador</b>.", "Imprimir o proyectar el carrusel de montaje.", "Bandeja para las piezas pequeñas."],
    agenda=[(5, "Organizamos", "Quien hace de ingeniería reúne las piezas de la diapositiva P.", None),
            (35, "Montaje", "Paso a paso. Comunicación lee y comprueba cada paso.", ("r", "balancin")),
            (15, "Programa", "Primero el programa de prueba, después el reto.", ("r", "mezclador")),
            (5, "Cierre", "Foto de cada máquina para el diario de ingeniería.", ("p", "saber/diario.html"))],
    acts=[("r", "balancin"), ("r", "mezclador")],
    facil="Balancín con el programa ya hecho.", reto="Nivel experto del reto o la mejora del montaje.",
    evaluar=["Sigue instrucciones de montaje.", "Prueba antes de programar."],
    cierre="¿Qué paso del montaje fue más difícil? ¿Cómo lo resolvisteis?")

ses(n=8, slug="sesion-08", titulo="Máquinas con sensores", sub="La máquina decide sola",
    objetivo="Montar una máquina que reacciona a un sensor.",
    escena=(maquina("noria", 100, 90, 1.0) + maquina("cinta", 240, 120, .9) + modulo(250, 70, "ultra", .6), "Noria y transportador", "feria"),
    preparar=["Retos: Noria, Molino, Transportador o Barrera de parking (uno por equipo).", "Hoja «Calibra» de la sesión 4 a mano."],
    agenda=[(5, "Repaso", "Qué sensor usa cada máquina.", None),
            (35, "Montaje", "Recordad: centrar los servos antes de poner brazos.", ("r", "noria")),
            (15, "Programa y Caza el error", "Si vuestro reto tiene «Caza el error», buscad el fallo antes de mirar la solución.", ("r", "transportador")),
            (5, "Cierre", "Cada equipo cuenta una mejora que haría a su máquina.", None)],
    acts=[("r", "molino"), ("r", "noria"), ("r", "transportador"), ("r", "barrera-parking")],
    facil="Molino.", reto="Cinta contadora o Barrera de parking (sin instrucciones cerradas).",
    evaluar=["Usa el umbral calibrado.", "Encuentra y explica un error."],
    cierre="¿Qué haría vuestra máquina si el sensor se rompiera?")

ses(n=9, slug="sesion-09", titulo="Diseña tu atracción", sub="Proyecto: la feria de robótica",
    objetivo="Diseñar y construir una máquina propia con al menos un sensor y un motor.",
    escena=(maquina("noria", 80, 90, .8) + maquina("balancin", 200, 120, .8) + persona(285, 100, .8, 4, "risa", brazo="arriba"), "Diseñamos una atracción de feria", "feria"),
    preparar=["Hoja de diseño (dibujo, sensor, motor, qué hace).", "Las máquinas de las sesiones 7 y 8 se pueden transformar."],
    agenda=[(10, "Idea", "Lluvia de ideas y dibujo en la hoja de diseño.", ("e", "maquina-feria")),
            (35, "Construir", "Partid de una máquina anterior o inventad una nueva.", None),
            (10, "Primer programa", "Que se mueva. Lo demás, en la sesión 10.", None),
            (5, "Cierre", "Pedid una pieza o una ayuda para la próxima sesión.", None)],
    acts=[("e", "maquina-feria"), ("r", "comba"), ("r", "rompedor"), ("r", "grua")],
    facil="Transformar una máquina hecha (cambiar sensor o comportamiento).", reto="Grúa o Comba completas.",
    evaluar=["Planifica antes de construir.", "Combina sensor y motor."],
    cierre="¿Qué hará la gente en vuestra atracción?")

ses(n=10, slug="sesion-10", titulo="Feria de robótica", sub="Terminamos, presentamos y celebramos",
    objetivo="Terminar la máquina, presentarla y valorar lo aprendido.",
    escena=(maquina("noria", 70, 90, .7) + maquina("molino", 160, 100, .7) + maquina("grua", 250, 95, .6) + estrella(30, 30) + estrella(290, 30), "Feria de robótica", "feria"),
    preparar=["Mesas como «puestos de feria» con un cartel por equipo.", "Pasaporte e insignias impresas.", "Invitar a otra clase o a las familias (opcional)."],
    agenda=[(20, "Últimos ajustes", "Programa final y ensayo de la presentación (1 minuto).", None),
            (25, "Feria", "Cada equipo presenta: qué hace, qué sensor y motor usa, qué fue difícil.", None),
            (10, "Valoración", "Autoevaluación del equipo y rúbrica de la feria.", ("e", "maquina-feria")),
            (5, "Diplomas", "Entrega del pasaporte con las insignias conseguidas.", ("p", "taller/pasaporte.html"))],
    acts=[("e", "maquina-feria")],
    facil="Presentar una máquina de los retos con un cambio propio.", reto="Noria conectada (wifi) para equipos expertos.",
    evaluar=["Explica su máquina con vocabulario técnico.", "Valora el trabajo en equipo."],
    cierre="¿Qué os gustaría construir ahora?")

PASAPORTE = [("Primer programa", "sesion-01"), ("Música y botones", "sesion-02"), ("Variables", "sesion-03"),
             ("Sensores", "sesion-04"), ("Distancia y mando", "sesion-05"), ("Motores", "sesion-06"),
             ("Primera máquina", "sesion-07"), ("Máquina con sensor", "sesion-08"), ("Diseño", "sesion-09"), ("Feria", "sesion-10")]
