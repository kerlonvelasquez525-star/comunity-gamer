from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "exposicion-nexus-community-tres-personas.docx"

SECTIONS = [
    (
        "0:00–1:20 | Apertura: una necesidad común",
        "Interfaz: portada pública de Nexus Community.",
        [
            (
                "PERSONA 1",
                "Buenos días. Para empezar, pensemos en una situación muy familiar: queremos jugar en equipo, encontrar personas con intereses parecidos o conocer una comunidad nueva, pero no siempre sabemos dónde buscar ni qué grupo se ajusta a lo que necesitamos. A veces encontramos un grupo, pero juega en otra plataforma; otras veces coincide el juego, pero no el idioma, la región o el horario. La búsqueda puede volverse dispersa y toma tiempo.",
            ),
            (
                "PERSONA 2",
                "Ese es el problema de diseño que nuestro proyecto busca atender: facilitar el descubrimiento y la organización de jugadores y comunidades desde una experiencia común. No afirmamos que todas las personas tengan exactamente la misma dificultad; presentamos una necesidad razonable para quienes quieren conectar alrededor de los videojuegos.",
            ),
            (
                "PERSONA 3",
                "Mientras hablamos, vemos la portada real de Nexus Community. Esta página funciona como punto de entrada: presenta el proyecto y permite orientarse hacia las áreas públicas. Durante esta exposición solo mostraremos las interfaces reales de la plataforma, para explicar lo que el sistema permite hacer.",
            ),
        ],
    ),
    (
        "1:20–2:30 | Navegación y catálogo público",
        "Interfaz: catálogo de comunidades públicas; mostrar filtros y tarjetas.",
        [
            (
                "PERSONA 1",
                "En el catálogo público podemos explorar comunidades sin tener que pertenecer previamente a un equipo. La pantalla permite buscar por nombre y filtrar por distintos criterios. Esto importa porque no todos los jugadores buscan lo mismo: alguien puede priorizar un juego; otra persona puede necesitar una plataforma específica o una región cercana.",
            ),
            (
                "PERSONA 2",
                "Aquí podemos ver opciones de juego, plataforma, región, idioma, modalidad, horario, tipo, nivel, rango y estado. Estos filtros convierten preferencias generales en criterios que se pueden seleccionar en la interfaz. Así, el usuario puede acotar los resultados y revisar las comunidades que se ajusten mejor a su búsqueda.",
            ),
            (
                "PERSONA 3",
                "Las tarjetas del catálogo ayudan a reconocer cada comunidad y explorar su información. La navegación también diferencia la consulta pública de las acciones que requieren autenticación. Si una persona encuentra un grupo de su interés, puede iniciar el flujo correspondiente para solicitar ingreso, sujeto a las reglas y disponibilidad de esa comunidad.",
            ),
        ],
    ),
    (
        "2:30–3:40 | Crear una comunidad propia",
        "Interfaz: acción «Crear comunidad» y formulario; recorrer los campos disponibles.",
        [
            (
                "PERSONA 2",
                "Si el catálogo no contiene el grupo que buscamos, Nexus permite crear una comunidad propia. En el formulario se define un nombre y se pueden agregar descripción, juego principal, plataforma, región, idioma, modalidad y horario. También existen campos para otros criterios, como nivel, rango, estado y máximo de miembros.",
            ),
            (
                "PERSONA 1",
                "Estos criterios son útiles porque hacen explícitas las expectativas desde el inicio. Por ejemplo, un grupo puede organizarse alrededor de un juego y una plataforma; otro puede preferir partidas casuales, una región determinada o encuentros durante los fines de semana. La interfaz permite configurar esos datos en vez de dejar toda la información implícita.",
            ),
            (
                "PERSONA 2",
                "También es importante distinguir dos conceptos del proyecto: crear una comunidad no es lo mismo que crear un equipo. La opción de comunidad está disponible desde el catálogo y requiere una cuenta autenticada con correo verificado. Después de guardarla, quien la creó queda registrado como administrador de esa comunidad.",
            ),
        ],
    ),
    (
        "3:40–4:50 | Encontrar jugadores y enviar solicitudes",
        "Interfaz: directorio /jugadores; enseñar búsqueda, estado y botón «Agregar».",
        [
            (
                "PERSONA 3",
                "Nexus no solo permite buscar grupos: también ofrece un directorio para encontrar jugadores. En esta pantalla podemos buscar por nombre y elegir si queremos revisar todos los resultados, los usuarios activos o los inactivos. La lista muestra el nombre y el estado, y desde cada resultado aparece la acción para enviar una solicitud de amistad.",
            ),
            (
                "PERSONA 1",
                "Esto complementa el catálogo. Una comunidad sirve para encontrar un espacio compartido; el directorio ayuda a descubrir personas con quienes iniciar una conexión. El usuario puede buscar a alguien que ya conoce o explorar perfiles con intereses relacionados, y después decidir si quiere enviarle una solicitud.",
            ),
            (
                "PERSONA 3",
                "Hay que interpretar correctamente la etiqueta de actividad: se basa en sesiones autenticadas recientes según la configuración del sitio. No garantiza que la persona esté mirando la página en ese instante. Para cuidar las relaciones, el listado excluye al usuario actual y a personas con una amistad o solicitud ya existente.",
            ),
        ],
    ),
    (
        "4:50–6:00 | Amistades y comunicación",
        "Interfaz: sección de amistades y solicitudes; luego mostrar chat o canales.",
        [
            (
                "PERSONA 3",
                "Después de enviar una solicitud, la sección de amistades permite gestionar las conexiones y revisar las solicitudes recibidas. El flujo contempla aceptar o rechazar una petición y administrar amistades ya existentes. De esta forma, la búsqueda no termina en una lista: puede convertirse en una relación social que el usuario controla.",
            ),
            (
                "PERSONA 2",
                "La plataforma también presenta herramientas para continuar la interacción: chat privado, canales de comunicación, publicaciones, foros y notificaciones. Cada interfaz responde a una forma distinta de participar. Un mensaje privado sirve para conversar directamente; un canal o una publicación puede ser útil para intercambiar información con un grupo.",
            ),
            (
                "PERSONA 1",
                "Al mostrar estas pantallas, se aprecia la idea central del proyecto: conectar descubrimiento y participación. El usuario puede explorar una comunidad, conocer jugadores, gestionar solicitudes y acceder a espacios de conversación, sin que cada actividad tenga que explicarse como una herramienta aislada.",
            ),
        ],
    ),
    (
        "6:00–7:10 | Dashboard y organización",
        "Interfaz: dashboard de equipo; señalar métricas y accesos rápidos.",
        [
            (
                "PERSONA 1",
                "Al entrar al espacio de un equipo, el dashboard reúne información y accesos rápidos. La interfaz muestra tarjetas para noticias, comunidades, casos abiertos y conversaciones, además de enlaces hacia módulos como soporte, notificaciones y asistente. Su propósito es ofrecer una vista de conjunto del contexto seleccionado.",
            ),
            (
                "PERSONA 2",
                "Esta organización facilita orientarse después de iniciar sesión. En vez de buscar cada opción desde cero, los accesos rápidos ayudan a llegar a las áreas principales. También se puede recorrer la actividad reciente y las noticias del equipo. Lo que cada usuario puede consultar o administrar depende de su pertenencia y permisos.",
            ),
            (
                "PERSONA 3",
                "El equipo y la comunidad cumplen funciones relacionadas, pero distintas. El equipo organiza el contexto de trabajo y sus miembros; la comunidad reúne jugadores alrededor de intereses o requisitos. Explicar esa diferencia ayuda a entender por qué Nexus ofrece flujos separados para gestionar un equipo y para crear una comunidad.",
            ),
        ],
    ),
    (
        "7:10–8:20 | Acceso responsable y valor para el usuario",
        "Interfaz: registro o inicio de sesión; luego volver al catálogo.",
        [
            (
                "PERSONA 2",
                "Algunas acciones sociales requieren una cuenta y el correo verificado. En la pantalla de registro, el usuario ingresa sus datos y recibe el proceso de verificación. Esto establece una diferencia entre explorar información pública y participar en funciones que modifican relaciones o contenido.",
            ),
            (
                "PERSONA 3",
                "El proyecto también valida las acciones en el servidor y aplica permisos según la ruta y el recurso. En una exposición breve no vemos el código, pero sí podemos mostrar la interfaz que corresponde a cada flujo y explicar que las funciones protegidas no están disponibles para cualquier visitante.",
            ),
            (
                "PERSONA 1",
                "El beneficio esperado es una experiencia más clara para descubrir comunidades, expresar qué tipo de grupo se busca y conectar con otras personas. Los filtros y formularios ayudan a comunicar preferencias; el directorio y las amistades dan un paso para establecer contacto; y los espacios de conversación permiten continuar la participación.",
            ),
        ],
    ),
    (
        "8:20–9:35 | Del prototipo inicial al proyecto actual",
        "Interfaz: portada pública, noticias y catálogo de comunidades; mostrar solo pantallas implementadas.",
        [
            (
                "PERSONA 1",
                "La matriz describe Nexus Community como una plataforma web gratuita para jugadores, pensada para reunir noticias e información gamer y ofrecer un lugar para compartir opiniones. Ese propósito sigue en el proyecto: facilitar el descubrimiento de comunidades y la interacción entre jugadores. Hoy, cualquier visitante puede explorar las noticias y comunidades públicas; para realizar acciones sociales se requiere una cuenta verificada.",
            ),
            (
                "PERSONA 2",
                "La propuesta visual original plantea una interfaz oscura, tarjetas y navegación por inicio, noticias, guías, reseñas y comunidad, adaptable a computador y celular. La aplicación que mostramos ya funciona con Laravel, Blade y Livewire. Las guías y reseñas aparecen en el planteamiento del prototipo, pero no hay módulos dedicados a ambas en el recorrido que mostramos; nos limitamos a las interfaces que existen en esta versión.",
            ),
            (
                "PERSONA 3",
                "El flujo previsto empieza en la página, continúa con noticias y categorías, y luego invita a registrarse para comentar o compartir contenido. En la versión actual podemos mostrar noticias, comunidades con filtros, solicitudes de ingreso, búsqueda de jugadores y amistades, además de publicaciones y espacios de conversación. De los próximos pasos de la matriz, el registro, la búsqueda, los filtros y los comentarios ya están en el proyecto; los torneos y las alianzas con creadores siguen como ideas futuras. Para recibir opiniones, preguntemos: «¿Encontraste fácilmente lo que buscabas?», «¿Qué sección usarías más?» y «¿Qué mejorarías?». El registro de respuestas sería retroalimentación, no un resultado ya medido.",
            ),
        ],
    ),
    (
        "9:35–10:55 | Cierre: recorrido completo",
        "Interfaz: recorrido corto desde portada hasta catálogo; terminar en la portada.",
        [
            (
                "PERSONA 1",
                "En este recorrido vimos primero la portada, luego el catálogo público y los criterios para explorar comunidades. También mostramos que un usuario puede crear su propia comunidad con requisitos seleccionados, sin confundir ese proceso con la creación de un equipo.",
            ),
            (
                "PERSONA 2",
                "Después recorrimos el directorio de jugadores, los estados de actividad, las solicitudes de amistad y las opciones de comunicación. Finalmente, el dashboard nos enseñó cómo se organizan los accesos y la actividad dentro de un equipo. Cada pantalla representa una parte del proceso de conectar y participar.",
            ),
            (
                "PERSONA 3",
                "Nexus Community es una plataforma social para jugadores que integra descubrimiento de comunidades, conexión entre usuarios y herramientas de participación. Nuestro árbol de problemas resume la necesidad que orienta este diseño: hacer más sencillo encontrar personas y grupos compatibles y organizar su actividad en un espacio coherente.",
            ),
            ("PERSONA 1", "Gracias por acompañarnos."),
            ("PERSONA 2", "Los invitamos a explorar sus interfaces y conocer sus funciones."),
            ("PERSONA 3", "Esto es Nexus Community."),
        ],
    ),
]


def build_document() -> int:
    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

    normal = document.styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)

    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.add_run("EXPOSICIÓN DEL PROYECTO\nNEXUS COMMUNITY")
    title_run.bold = True
    title_run.font.size = Pt(24)
    title_run.font.color.rgb = RGBColor(31, 78, 121)

    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.add_run(
        "Guion para tres personas | Duración estimada: 11 a 12 minutos "
        "(supera el mínimo de 6 minutos)"
    )
    subtitle_run.italic = True
    subtitle_run.font.size = Pt(12)

    document.add_heading("Roles y organización", level=1)
    roles = [
        "Persona 1: presenta la necesidad, el propósito del prototipo y la propuesta de valor.",
        "Persona 2: guía el recorrido por las interfaces y demuestra las funciones visibles.",
        "Persona 3: atiende preguntas, recoge sugerencias y cierra la exposición.",
        "El reparto sigue la descripción del prototipo: explicar la idea, mostrar el recorrido y recoger opiniones para futuras mejoras.",
        "El único apoyo visual permitido son las interfaces reales de Nexus Community. No se requieren diapositivas, fotografías, ilustraciones ni clips externos.",
    ]
    for role in roles:
        document.add_paragraph(role, style="List Bullet")

    document.add_heading("Recorrido visual", level=1)
    table = document.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Light Shading Accent 1"
    for cell, text in zip(table.rows[0].cells, ["Tiempo", "Sección", "Interfaz a mostrar"]):
        cell.text = text
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

    for heading, interface, _ in SECTIONS:
        cells = table.add_row().cells
        interval, section_title = heading.split(" | ", 1)
        cells[0].text = interval
        cells[1].text = section_title
        cells[2].text = interface.removeprefix("Interfaz: ").rstrip(".")

    document.add_heading("Guion dialogado", level=1)
    spoken_words = 0
    for heading, visual, lines in SECTIONS:
        document.add_heading(heading, level=2)
        cue = document.add_paragraph()
        cue_run = cue.add_run(visual)
        cue_run.italic = True
        cue_run.font.color.rgb = RGBColor(89, 89, 89)

        for speaker, text in lines:
            spoken_words += len(text.split())
            paragraph = document.add_paragraph()
            paragraph.paragraph_format.keep_together = True
            speaker_run = paragraph.add_run(f"{speaker}: ")
            speaker_run.bold = True
            speaker_run.font.color.rgb = RGBColor(31, 78, 121)
            paragraph.add_run(text)

    document.add_heading("Recomendaciones para la presentación", level=1)
    recommendations = [
        "Ensayen con cronómetro y respeten las transiciones; la duración depende del ritmo de habla y las pausas de navegación.",
        "Dejen abiertas o preparadas las rutas que mostrarán: portada, comunidades, creación, jugadores, amistades y dashboard.",
        "Mientras habla una persona, otra puede navegar a la siguiente interfaz sin tapar el contenido ni interrumpir el diálogo.",
        "Usen cuentas de prueba y revisen que no aparezcan correos, mensajes o información personal en pantalla.",
        "No presenten el estado activo como conexión en tiempo real: se calcula con sesiones recientes.",
        "El guion describe funciones visibles y documentadas del proyecto; eviten afirmar resultados de encuestas, cifras de usuarios o beneficios medidos que no hayan sido comprobados.",
        "Distingan las ideas iniciales de la matriz de las funciones ya implementadas: guías y reseñas se mencionan como propuesta, no como módulos dedicados de esta versión.",
    ]
    for recommendation in recommendations:
        document.add_paragraph(recommendation, style="List Bullet")

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Nexus Community | Exposición del proyecto").font.size = Pt(9)

    document.save(OUTPUT)
    return spoken_words


if __name__ == "__main__":
    words = build_document()
    print(f"Exposición generada: {OUTPUT}")
    print(f"Palabras habladas aproximadas: {words}")
    print(f"Duración estimada a 125 palabras por minuto: {words / 125:.1f} minutos, sin contar pausas.")
