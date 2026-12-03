from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


PROJECT_NAME = "Nexus Community"
OUTPUT = "matriz-casos-prueba-nexus-community.docx"
ROOT = Path(__file__).resolve().parent


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_cell_margins(cell):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for edge in ("top", "start", "bottom", "end"):
        node = tc_mar.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            tc_mar.append(node)
        node.set(qn("w:w"), "80")
        node.set(qn("w:type"), "dxa")


def set_table_borders(table, color="C9D5D2", size="4"):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = borders.find(qn(f"w:{edge}"))
        if tag is None:
            tag = OxmlElement(f"w:{edge}")
            borders.append(tag)
        tag.set(qn("w:val"), "single")
        tag.set(qn("w:sz"), size)
        tag.set(qn("w:color"), color)


def add_table(document, headers, rows, widths):
    table = document.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    set_table_borders(table)

    for index, text in enumerate(headers):
        cell = table.rows[0].cells[index]
        cell.text = text
        cell.width = widths[index]
        set_cell_shading(cell, "287E73")
        set_cell_margins(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in paragraph.runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(8)
    set_repeat_table_header(table.rows[0])

    for row_index, row in enumerate(rows):
        cells = table.add_row().cells
        for index, value in enumerate(row):
            cells[index].text = str(value)
            cells[index].width = widths[index]
            set_cell_margins(cells[index])
            cells[index].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if row_index % 2 == 1:
                set_cell_shading(cells[index], "F1F6F5")
            for paragraph in cells[index].paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(7)
    return table


cases = [
    ("TC-01", "RF-04, RF-05, RF-07, RF-13, RF-14, RNF-03, RNF-05",
     "Validar registro, formato de correo, política de contraseña y solicitudes a comunidades públicas.",
     "Comunidades públicas, privadas y llenas disponibles.",
     "Nombre, correo RFC válido/inválido, contraseña válida/inválida y IDs públicos.",
     "1. Abrir registro y revisar requisitos visibles. 2. Rechazar correo mal formado y contraseñas sin 8 caracteres, letra o símbolo. 3. Registrar con datos válidos. 4. Solicitar ingreso. 5. Intentar comunidad privada o llena."),
    ("TC-02", "RF-04, RF-05, RF-06, RF-07, RNF-03, RNF-04, RNF-14",
     "Validar acceso por contraseña, 2FA/passkey y cierre de sesión.",
     "Usuario registrado; 2FA disponible.",
     "Correo, contraseña válida/inválida y código o passkey.",
     "1. Iniciar sesión válida. 2. Validar dashboard. 3. Repetir con contraseña inválida. 4. Validar 2FA/passkey. 5. Cerrar sesión."),
    ("TC-03", "RF-08, RF-09, RF-10, RNF-03, RNF-07",
     "Crear equipo, asignar roles y controlar administración.",
     "Propietario y usuario miembro.",
     "Nombre inicial, nombre actualizado y rol.",
     "1. Crear equipo. 2. Verificar slug. 3. Agregar miembro. 4. Cambiar rol. 5. Intentar operación no autorizada. 6. Editar/eliminar."),
    ("TC-04", "RF-10, RF-11, RF-25, RNF-08",
     "Validar información e aislamiento del dashboard.",
     "Dos equipos con datos propios.",
     "Slug del equipo seleccionado.",
     "1. Entrar al dashboard. 2. Consultar noticias/comunidades/incidencias. 3. Comparar con otro equipo. 4. Verificar ocultación y totales."),
    ("TC-05", "RF-02, RF-03, RF-11, RF-29, RNF-08, RNF-13",
     "Integrar portada, noticias oficiales, comentarios e imágenes.",
     "Noticia oficial y fuente RSS disponible.",
     "Título, contenido, imagen y comentario.",
     "1. Abrir portada. 2. Consultar JSON. 3. Sincronizar. 4. Verificar deduplicación. 5. Crear noticia. 6. Comentar/editar/eliminar."),
    ("TC-06", "RF-13, RF-14, RF-09, RNF-03, RNF-05, RNF-12",
     "Gestionar comunidad completa dentro de un equipo.",
     "Propietario o administrador y solicitante.",
     "Datos de comunidad, imagen, rol y solicitud.",
     "1. Crear comunidad. 2. Verificar creador administrador. 3. Filtrar. 4. Solicitar ingreso. 5. Aceptar/rechazar. 6. Cambiar rol y eliminar."),
    ("TC-07", "RF-12, RF-15, RF-16, RNF-03, RNF-05",
     "Publicar contenido social y reaccionar.",
     "Usuario autenticado, miembro y verificado.",
     "Título, contenido y reacción.",
     "1. Crear publicación. 2. Consultarla. 3. Crear comentario. 4. Verificar autor autenticado. 5. Alternar reacción. 6. Consultar otro equipo."),
    ("TC-08", "RF-17, RF-18, RF-19, RF-20, RNF-03, RNF-07",
     "Gestionar foros, hilos, aportes y canales.",
     "Usuario con permisos en el equipo.",
     "Contenido de foro, hilo, aporte y canal.",
     "1. Crear foro/hilo. 2. Agregar aporte. 3. Crear canal. 4. Enviar mensaje. 5. Consultar. 6. Probar eliminación propia/ajena."),
    ("TC-09", "RF-21, RF-22, RF-23, RNF-04, RNF-06",
     "Ejecutar comunicación privada, amistades y notificaciones.",
     "Dos usuarios verificados.",
     "Texto privado, solicitud e ID de notificación.",
     "1. Enviar solicitud. 2. Aceptar/rechazar. 3. Enviar mensaje. 4. Verificar cifrado. 5. Probar envío a sí mismo. 6. Gestionar notificaciones."),
    ("TC-10", "RF-24, RNF-03, RNF-06, RNF-14",
     "Consultar chatbot y validar protección y límites.",
     "Usuario autenticado y verificado.",
     "Preguntas válidas, vacías y repetidas.",
     "1. Abrir chatbot. 2. Enviar preguntas. 3. Verificar respuestas y usuarios activos. 4. Probar invitado/vacío. 5. Exceder tasa. 6. Verificar no persistencia."),
    ("TC-11", "RF-25, RF-26, RF-27, RNF-03, RNF-05",
     "Registrar incidencias y aplicar soporte y moderación.",
     "Miembro y moderador/administrador.",
     "Incidencia, etiqueta, respuesta y estado.",
     "1. Crear incidencia. 2. Crear soporte. 3. Etiquetar/responder. 4. Votar. 5. Crear moderación. 6. Cambiar estado. 7. Consultar otro equipo."),
    ("TC-12", "RF-28, RNF-03, RNF-05",
     "Administrar juegos, plataformas, idiomas y etiquetas.",
     "Usuario administrador.",
     "Juego, plataforma, idioma y etiqueta.",
     "1. Crear juego. 2. Asociar relaciones. 3. Gestionar etiqueta. 4. Consultar HTML/JSON. 5. Intentar operación sin permiso."),
    ("TC-13", "RF-29, RNF-09, RNF-10, RNF-12",
     "Ejecutar sincronización automática sin duplicados.",
     "Feeds disponibles o simulados.",
     "RSS/XML nuevo y repetido.",
     "1. Ejecutar comando. 2. Ejecutar otra vez. 3. Verificar deduplicación. 4. Validar hash/URL. 5. Revisar programación cada seis horas."),
    ("TC-14", "RF-30, RNF-02, RNF-16",
     "Probar CRUD independiente de Community Directory.",
     "Node.js 20+, API y SQLite disponibles.",
     "name, description e ID válido/inválido.",
     "1. Crear. 2. Listar. 3. Consultar. 4. Actualizar. 5. Eliminar. 6. Probar entradas inválidas. 7. Validar estados HTTP."),
    ("TC-15", "RNF-10, RNF-11, RNF-12",
     "Verificar calidad, compilación y configuración de despliegue.",
     "Dependencias instaladas.",
     "Código actual y entorno.",
     "1. Ejecutar Pint. 2. Ejecutar PHPStan. 3. Ejecutar PHPUnit. 4. Compilar Vite. 5. Revisar entorno. 6. Confirmar ausencia de migración destructiva."),
    ("TC-16", "RF-22, RNF-03, RNF-06, RNF-07",
     "Buscar jugadores por nombre y estado y enviar solicitudes de amistad.",
     "Dos usuarios verificados con estados de sesión distintos.",
     "Texto de búsqueda y filtro todos/activos/inactivos.",
     "1. Abrir /jugadores. 2. Buscar por nombre. 3. Filtrar por estado. 4. Comprobar que el usuario actual y relaciones existentes no aparecen. 5. Enviar una solicitud y gestionarla en /amistades."),
    ("TC-17", "RF-13, RF-14, RNF-03, RNF-05",
     "Crear una comunidad desde el catálogo, separadamente de crear un equipo.",
     "Usuario autenticado y verificado con equipo personal.",
     "Nombre requerido y criterios opcionales de juego, plataforma, región, idioma, modalidad, horario, nivel y capacidad.",
     "1. Abrir /comunidad-publica. 2. Seleccionar «Crear comunidad». 3. Guardar con nombre y requisitos elegidos. 4. Verificar administrador creador. 5. Confirmar que no se creó un equipo. 6. Probar acceso no autenticado/no verificado y capacidad inválida."),
]


results = [
    ("TC-01", "Se rechazan correos mal formados y contraseñas que no cumplen mínimo de 8 caracteres, letra y símbolo; las solicitudes públicas respetan privacidad y capacidad.", "Aprobado", "RegistrationTest.php; validación focalizada actual incluida en 13 pruebas/79 aserciones."),
    ("TC-02", "Solo credenciales válidas crean sesión; 2FA/passkey y logout funcionan.", "Aprobado", "RegistrationTest y AuthenticationTest."),
    ("TC-03", "Solo propietarios administran equipo/roles; slugs únicos.", "Aprobado", "TeamTest y TeamMemberTest."),
    ("TC-04", "Dashboard muestra datos propios y rechaza recursos ajenos.", "Aprobado", "DashboardTest y GamerAuthorizationTest."),
    ("TC-05", "Portada/noticias funcionan; imágenes y comentarios cumplen reglas; feed no duplica.", "Aprobado", "GamerAuthorizationTest, ExampleTest y DemoSeedDataTest."),
    ("TC-06", "Comunidad del equipo creada con creador administrador; el flujo público separado se cubre en TC-17.", "Aprobado", "GamerAuthorizationTest y CommunityConnectionsTest."),
    ("TC-07", "Publicaciones aisladas y comentarios atribuidos al usuario autenticado.", "Aprobado parcialmente", "MissingCrudTest y GamerAuthorizationTest."),
    ("TC-08", "Recursos sociales aislados y operaciones ajenas protegidas.", "Pendiente", "Pruebas adicionales manuales o automatizadas."),
    ("TC-09", "Mensajes cifrados y conversación aislada; solicitudes y amistades limitadas al usuario autorizado.", "Aprobado", "ChatTest y MissingCrudTest."),
    ("TC-10", "Invitados/entradas inválidas rechazados; no se crean mensajes privados.", "Aprobado", "ChatbotTest."),
    ("TC-11", "Reportes aislados por equipo; estados y permisos respetados.", "Aprobado", "GamerAuthorizationTest."),
    ("TC-12", "Catálogos creados con permisos adecuados.", "Aprobado parcialmente", "MissingCrudTest."),
    ("TC-13", "Feed deduplica elementos repetidos.", "Aprobado parcialmente", "GamerAuthorizationTest y routes/console.php."),
    ("TC-14", "Pendiente: CRUD, estados HTTP y validaciones del API independiente.", "Pendiente", "Sin suite visible de Community Directory."),
    ("TC-15", "Las pruebas focalizadas de registro y conexiones pasaron. Suite completa, Pint, PHPStan y Vite no se ejecutaron en esta actualización documental.", "Pendiente parcial", "13 pruebas y 79 aserciones aprobadas; no equivale a validación completa de release."),
    ("TC-16", "Búsqueda, filtros de estado y flujo de solicitudes de amistad cumplen su comportamiento esperado.", "Aprobado", "CommunityConnectionsTest.php; ejecución focalizada actual."),
    ("TC-17", "La comunidad se crea desde el catálogo, con el usuario como administrador y sin crear un equipo.", "Aprobado", "CommunityConnectionsTest.php; ejecución focalizada actual."),
]


document = Document()
section = document.sections[0]
section.orientation = WD_ORIENT.LANDSCAPE
section.page_width = Cm(29.7)
section.page_height = Cm(21)
section.top_margin = Cm(1.2)
section.bottom_margin = Cm(1.2)
section.left_margin = Cm(1)
section.right_margin = Cm(1)

styles = document.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(8)

title = document.add_heading("Matriz integral de casos de prueba", level=1)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.runs[0].font.color.rgb = RGBColor(40, 126, 115)

subtitle = document.add_paragraph(
    f"{PROJECT_NAME} | Alcance: aplicación Laravel y API opcional Community Directory | Actualizado: {date.today().strftime('%d/%m/%Y')}"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.runs[0].font.size = Pt(9)
subtitle.runs[0].font.bold = True

document.add_heading("1. Diseño integrado de casos de prueba", level=2)
add_table(
    document,
    ["ID", "RF / RNF", "Escenario / Objetivo", "Precondiciones", "Datos de entrada", "Pasos"],
    cases,
    [Cm(1), Cm(4), Cm(5), Cm(4), Cm(4), Cm(8)],
)

document.add_page_break()
document.add_heading("2. Resultado esperado, resultado real y evidencia", level=2)
add_table(
    document,
    ["ID", "Resultado esperado", "Estado", "Evidencia / observación"],
    results,
    [Cm(1.5), Cm(11), Cm(3.5), Cm(10)],
)

document.add_heading("3. Criterio de aprobación", level=2)
document.add_paragraph(
    "Un caso se considera aprobado cuando el resultado obtenido coincide con el esperado, "
    "la ejecución no deja errores críticos y existe evidencia reproducible."
)

output_path = ROOT / OUTPUT
document.save(output_path)
print(output_path)
