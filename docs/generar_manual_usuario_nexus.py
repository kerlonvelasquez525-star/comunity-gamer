from pathlib import Path
from datetime import date

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


PROJECT_NAME = "Nexus Community"
OUTPUT_DEFAULT = "manual-de-usuario-nexus-community.docx"
ROOT = Path(__file__).resolve().parent.parent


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


def set_cell_margins(cell, top=100, start=100, bottom=100, end=100):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_table_borders(table, color="D9D9D9", size="4"):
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


def add_toc(document):
    paragraph = document.add_paragraph()
    run = paragraph.add_run()
    fld_char = OxmlElement("w:fldChar")
    fld_char.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = 'TOC \\o "1-3" \\h \\z \\u'
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "separate")
    fld_char3 = OxmlElement("w:fldChar")
    fld_char3.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char)
    run._r.append(instr_text)
    run._r.append(fld_char2)
    run._r.append(fld_char3)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)


def configure_styles(document):
    styles = document.styles
    normal = styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(45, 45, 45)

    for name, size, color in (
        ("Title", 28, "8F1537"),
        ("Subtitle", 16, "555555"),
        ("Heading 1", 18, "8F1537"),
        ("Heading 2", 14, "9B3151"),
        ("Heading 3", 12, "5D5D5D"),
    ):
        style = styles[name]
        style.font.name = "Aptos Display"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        if name.startswith("Heading"):
            style.font.bold = True

    if "Manual Note" not in [s.name for s in styles]:
        style = styles.add_style("Manual Note", WD_STYLE_TYPE.PARAGRAPH)
        style.font.name = "Aptos"
        style.font.size = Pt(10)
        style.font.italic = True
        style.font.color.rgb = RGBColor(95, 95, 95)
        style.paragraph_format.left_indent = Cm(0.5)
        style.paragraph_format.right_indent = Cm(0.5)


def add_heading(document, text, level=1):
    return document.add_heading(text, level=level)


def add_bullet(document, text, level=0):
    style = "List Bullet" if level == 0 else "List Bullet 2"
    document.add_paragraph(text, style=style)


def add_number(document, text, level=0):
    style = "List Number" if level == 0 else "List Number 2"
    document.add_paragraph(text, style=style)


def add_callout(document, title, text, fill="F7EDEF"):
    table = document.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    set_table_borders(table)
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, fill)
    set_cell_margins(cell)
    p = cell.paragraphs[0]
    r = p.add_run(title + " ")
    r.bold = True
    r.font.color.rgb = RGBColor(143, 21, 55)
    p.add_run(text)
    document.add_paragraph().paragraph_format.space_after = Pt(2)


def add_table(document, headers, rows, widths=None):
    table = document.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    set_table_borders(table)
    for i, text in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = text
        set_cell_shading(cell, "8F1537")
        set_cell_margins(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
    set_repeat_table_header(table.rows[0])

    for ri, row in enumerate(rows):
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
            set_cell_margins(cells[i])
            if ri % 2 == 1:
                set_cell_shading(cells[i], "F7F7F7")
    if widths:
        for row in table.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = width
    document.add_paragraph()
    return table


def add_header_footer(section):
    header = section.header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(f"{PROJECT_NAME} - Manual de usuario")
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(143, 21, 55)

    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Nexus Community | ")
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(120, 120, 120)
    add_page_number(p)


def build_document(output):
    document = Document()
    configure_styles(document)

    for section in document.sections:
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.7)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)
        add_header_footer(section)

    # Cover
    document.add_paragraph()
    logo = ROOT / "public" / "nexus.png"
    if logo.exists():
        p = document.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(logo), width=Cm(4))

    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.style = document.styles["Title"]
    p.add_run("MANUAL DE USUARIO")

    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.style = document.styles["Subtitle"]
    p.add_run("Nexus Community")

    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Guía práctica de navegación, uso y administración")
    r.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(90, 90, 90)

    document.add_paragraph()
    add_callout(
        document,
        "Versión del documento:",
        f"1.0 | Actualizado el {date.today().strftime('%d/%m/%Y')}",
        "F4F4F4",
    )

    document.add_page_break()

    add_heading(document, "Control del documento", 1)
    add_table(
        document,
        ["Elemento", "Detalle"],
        [
            ("Producto", "Nexus Community"),
            ("Propósito", "Explicar a usuarios finales cómo usar la plataforma."),
            ("Audiencia", "Visitantes, usuarios registrados, miembros y administradores de equipos."),
            ("Estado", "Documento operativo y de consulta."),
            ("Acceso público", "Portada, noticias públicas, comunidades públicas y soporte público."),
            ("Acceso restringido", "Dashboard, perfiles, equipos, chat, foros, comunidades y reportes."),
        ],
    )

    add_heading(document, "Índice", 1)
    add_toc(document)
    add_callout(document, "Nota:", "En Microsoft Word, haga clic derecho sobre el índice y seleccione «Actualizar campo» si las páginas no se muestran al abrir el documento.", "F4F4F4")
    document.add_page_break()

    add_heading(document, "1. Introducción", 1)
    document.add_paragraph(
        "Nexus Community es una plataforma web dirigida a jugadores y comunidades de videojuegos. "
        "Permite consultar noticias, descubrir grupos, participar en conversaciones, crear publicaciones, "
        "reportar problemas y administrar recursos dentro de equipos."
    )
    add_heading(document, "1.1 Funcionalidades principales", 2)
    for text in (
        "Registro, inicio de sesión y recuperación de cuenta.",
        "Verificación del correo electrónico y seguridad con 2FA o passkeys.",
        "Creación y administración de equipos y comunidades.",
        "Búsqueda de jugadores activos e inactivos y solicitudes de amistad.",
        "Noticias, comentarios, publicaciones y reacciones.",
        "Foros, hilos, canales, aportes y chat privado.",
        "Amistades, notificaciones y asistente de chat.",
        "Catálogos de juegos, plataformas, idiomas y etiquetas.",
        "Reportes de moderación y soporte.",
    ):
        add_bullet(document, text)

    add_heading(document, "1.2 Perfil de usuario", 2)
    add_table(
        document,
        ["Perfil", "Qué puede hacer"],
        [
            ("Visitante", "Consultar la portada, noticias públicas, comunidades públicas y soporte sin iniciar sesión."),
            ("Usuario registrado", "Administrar perfil, crear o ingresar a equipos, participar en contenido y comunicación."),
            ("Miembro de equipo", "Usar los módulos autorizados dentro del contexto de su equipo."),
            ("Administrador o propietario", "Gestionar miembros, roles, comunidades, configuración y recursos del equipo."),
        ],
        [Cm(4.2), Cm(11.8)],
    )

    add_heading(document, "2. Requisitos y acceso", 1)
    add_heading(document, "2.1 Requisitos", 2)
    for text in (
        "Navegador moderno: Google Chrome, Microsoft Edge, Mozilla Firefox o navegador compatible.",
        "Conexión a Internet para cargar la aplicación y sus imágenes.",
        "Cuenta de correo válida para el registro y la verificación.",
        "Permisos de seguridad del navegador habilitados si se utilizan passkeys.",
    ):
        add_bullet(document, text)

    add_heading(document, "2.2 Acceder a la plataforma", 2)
    add_number(document, "Abra la dirección configurada por el administrador de la plataforma.")
    add_number(document, "Espere a que cargue la portada pública.")
    add_number(document, "Seleccione «Ingresar» para iniciar sesión o «Registrarse» para crear una cuenta.")
    add_callout(document, "Importante:", "Algunas opciones requieren correo verificado, pertenencia a un equipo y permisos específicos.")

    add_heading(document, "3. Crear una cuenta e iniciar sesión", 1)
    add_heading(document, "3.1 Registro", 2)
    add_number(document, "Seleccione «Registrarse» en la portada.")
    add_number(document, "Complete nombre, correo electrónico y contraseña.")
    add_number(document, "Confirme la contraseña y acepte las validaciones mostradas.")
    add_number(document, "Seleccione «Crear cuenta».")
    add_number(document, "Revise el correo recibido y seleccione el enlace de verificación.")
    add_callout(document, "Correo:", "Debe tener un formato válido. La verificación por enlace confirma el acceso al buzón; el formato por sí solo no garantiza que la dirección exista.")
    add_callout(document, "Contraseña:", "Mínimo 8 caracteres, al menos una letra y un símbolo. No se exige mayúscula ni número; la regla no limita la contraseña a 8 caracteres.")
    add_callout(document, "Recomendación:", "Use una contraseña única y guarde sus códigos de recuperación si habilita autenticación de dos factores.")

    add_heading(document, "3.2 Inicio de sesión", 2)
    add_number(document, "Abra «Ingresar».")
    add_number(document, "Escriba su correo y contraseña.")
    add_number(document, "Complete el código o factor adicional si tiene 2FA activo.")
    add_number(document, "Seleccione «Iniciar sesión».")

    add_heading(document, "3.3 Recuperar la contraseña", 2)
    add_number(document, "Seleccione «¿Olvidó su contraseña?».")
    add_number(document, "Ingrese el correo asociado a la cuenta.")
    add_number(document, "Abra el enlace recibido.")
    add_number(document, "Defina una contraseña nueva y confirme el cambio.")

    add_heading(document, "3.4 Cerrar sesión", 2)
    document.add_paragraph("Seleccione el menú de usuario y use la opción «Cerrar sesión». Al hacerlo, la sesión actual finalizará y volverá a la portada pública.")

    add_heading(document, "4. Portada y navegación pública", 1)
    add_heading(document, "4.1 Portada", 2)
    document.add_paragraph(
        "La portada presenta noticias oficiales destacadas y enlaces principales. Desde aquí se puede explorar "
        "información sin utilizar el panel privado."
    )
    add_heading(document, "4.2 Noticias públicas", 2)
    add_bullet(document, "Abra «Noticias públicas» para consultar publicaciones.")
    add_bullet(document, "Use la paginación para recorrer el listado.")
    add_bullet(document, "Abra una noticia para leer su contenido y comentarios.")
    add_bullet(document, "Si desea participar, inicie sesión o regístrese.")

    add_heading(document, "4.3 Comunidades públicas", 2)
    add_bullet(document, "Abra «Comunidades públicas».")
    add_bullet(document, "Filtre por juego, plataforma, región, idioma u otros criterios disponibles.")
    add_bullet(document, "Consulte el perfil de una comunidad.")
    add_bullet(document, "Use «Solicitar ingreso» para enviar una petición.")
    add_callout(document, "Nota:", "La solicitud podrá quedar pendiente hasta que un administrador la apruebe o rechace.")
    add_bullet(document, "Si tiene una cuenta verificada, seleccione «Crear comunidad» para abrir el formulario independiente.")

    add_heading(document, "4.4 Soporte público", 2)
    document.add_paragraph("El módulo público permite consultar información de ayuda y problemas publicados por la administración.")

    add_heading(document, "5. Perfil y configuración", 1)
    add_heading(document, "5.1 Actualizar el perfil", 2)
    add_number(document, "Seleccione «Configuración» o «Ajustes».")
    add_number(document, "Abra «Perfil».")
    add_number(document, "Modifique nombre, correo u otros datos disponibles.")
    add_number(document, "Guarde los cambios.")
    add_callout(document, "Atención:", "Cambiar el correo puede exigir una nueva verificación según la configuración.")

    add_heading(document, "5.2 Apariencia", 2)
    document.add_paragraph("En «Apariencia» puede ajustar las preferencias visuales disponibles, como el tema claro u oscuro.")

    add_heading(document, "5.3 Seguridad", 2)
    add_bullet(document, "Cambiar contraseña.")
    add_bullet(document, "Activar o desactivar autenticación de dos factores.")
    add_bullet(document, "Consultar y regenerar códigos de recuperación.")
    add_bullet(document, "Administrar passkeys cuando el navegador sea compatible.")
    add_bullet(document, "Confirmar la contraseña antes de operaciones sensibles.")

    add_heading(document, "5.4 Equipos", 2)
    document.add_paragraph(
        "En «Equipos» puede consultar los equipos a los que pertenece, revisar invitaciones pendientes "
        "y abrir la configuración de los equipos administrados."
    )

    add_heading(document, "5.5 Comunidades del usuario", 2)
    document.add_paragraph("Esta sección reúne las comunidades vinculadas al usuario y permite acceder a las opciones de administración disponibles.")

    add_heading(document, "6. Equipos y dashboard", 1)
    add_heading(document, "6.1 Seleccionar un equipo", 2)
    add_number(document, "Abra el menú de equipos o «Configuración > Equipos».")
    add_number(document, "Seleccione el equipo que desea administrar o consultar.")
    add_number(document, "Nexus cambia el contexto a las rutas de ese equipo.")

    add_heading(document, "6.2 Dashboard", 2)
    document.add_paragraph("El dashboard muestra un resumen del equipo:")
    for text in (
        "Noticias recientes.",
        "Comunidades asociadas.",
        "Problemas abiertos.",
        "Notificaciones recientes.",
        "Usuarios disponibles para chat.",
        "Enlaces rápidos a los módulos principales.",
    ):
        add_bullet(document, text)

    add_heading(document, "6.3 Gestionar miembros e invitaciones", 2)
    add_number(document, "Abra la configuración del equipo.")
    add_number(document, "Seleccione «Miembros» o «Invitaciones», según la tarea.")
    add_number(document, "Revise el correo y el rol del usuario.")
    add_number(document, "Invite, elimine o modifique el usuario cuando tenga permisos.")
    add_callout(document, "Permisos:", "La propiedad del equipo y determinadas acciones sensibles pueden estar restringidas al propietario o a administradores.")

    add_heading(document, "7. Noticias y comentarios", 1)
    add_heading(document, "7.1 Crear una noticia", 2)
    add_number(document, "Ingrese a «Noticias» dentro del equipo.")
    add_number(document, "Seleccione «Crear» o «Nueva noticia».")
    add_number(document, "Escriba el título y el contenido.")
    add_number(document, "Agregue una imagen mediante URL o archivo, si está disponible.")
    add_number(document, "Seleccione «Guardar».")

    add_heading(document, "7.2 Buscar o editar", 2)
    add_bullet(document, "Use la búsqueda o los filtros para encontrar una noticia.")
    add_bullet(document, "Abra la noticia para verla.")
    add_bullet(document, "Use «Editar» para modificarla si tiene autorización.")
    add_bullet(document, "Use «Eliminar» solo después de confirmar la acción.")

    add_heading(document, "7.3 Comentar", 2)
    add_number(document, "Abra una noticia.")
    add_number(document, "Escriba el comentario en el formulario.")
    add_number(document, "Publique el comentario.")
    add_number(document, "Si es el autor, use las opciones disponibles para editarlo o eliminarlo.")

    add_heading(document, "8. Comunidades", 1)
    add_heading(document, "8.1 Crear una comunidad", 2)
    add_number(document, "Inicie sesión y verifique su correo.")
    add_number(document, "Abra «Comunidades públicas».")
    add_number(document, "Seleccione «Crear comunidad».")
    add_number(document, "Escriba el nombre, que es obligatorio, y agregue una descripción si lo desea.")
    add_number(document, "Elija los criterios pertinentes: juego, plataforma, región, idioma, modalidad, horario, tipo, nivel, rango o estado.")
    add_number(document, "Defina un máximo de miembros opcional (entre 2 y 500) y adjunte una imagen si corresponde.")
    add_number(document, "Guarde la comunidad.")
    add_callout(document, "Importante:", "Crear una comunidad no crea un equipo. El usuario creador queda registrado como administrador de la comunidad.")

    add_heading(document, "8.2 Administrar miembros", 2)
    add_bullet(document, "Consultar miembros actuales.")
    add_bullet(document, "Cambiar el rol de un miembro.")
    add_bullet(document, "Invitar a un usuario.")
    add_bullet(document, "Aceptar o rechazar solicitudes de ingreso.")
    add_bullet(document, "Transferir la propiedad si su rol lo permite.")

    add_heading(document, "8.3 Buscar una comunidad", 2)
    document.add_paragraph("Use los filtros disponibles para reducir resultados por juego, plataforma, región, idioma, modalidad, horario, nivel o estado.")

    add_heading(document, "9. Publicaciones, foros y aportes", 1)
    add_heading(document, "9.1 Publicaciones", 2)
    add_number(document, "Abra «Publicaciones».")
    add_number(document, "Seleccione «Crear publicación».")
    add_number(document, "Escriba el contenido y complete los campos solicitados.")
    add_number(document, "Publique.")
    add_number(document, "Use reacciones en las publicaciones de otros usuarios.")

    add_heading(document, "9.2 Foros y hilos", 2)
    add_bullet(document, "Seleccione «Foros» y abra un tema.")
    add_bullet(document, "Explore las conversaciones disponibles.")
    add_bullet(document, "Use «Hilos» para continuar o iniciar una discusión.")
    add_bullet(document, "Edite o elimine únicamente el contenido propio que esté autorizado.")

    add_heading(document, "9.3 Aportes", 2)
    document.add_paragraph("El módulo de aportes permite compartir material o contribuciones dentro del equipo. Revise cada formulario antes de enviarlo y adjunte solo contenido permitido.")

    add_heading(document, "10. Comunicación", 1)
    add_heading(document, "10.1 Buscar jugadores", 2)
    add_number(document, "Abra «Jugadores» o visite `/jugadores`.")
    add_number(document, "Busque por nombre y seleccione todos, activos o inactivos.")
    add_number(document, "Use «Agregar» para enviar una solicitud de amistad.")
    add_number(document, "Abra «Amistades» para aceptar o rechazar solicitudes recibidas y administrar sus amistades.")
    add_callout(document, "Actividad:", "El estado activo se calcula a partir de sesiones autenticadas recientes según el periodo configurado; no garantiza que la persona esté conectada en ese instante.")

    add_heading(document, "10.2 Chat privado", 2)
    add_number(document, "Abra el dashboard o el listado de usuarios.")
    add_number(document, "Seleccione el usuario con quien desea conversar.")
    add_number(document, "Escriba el mensaje.")
    add_number(document, "Seleccione «Enviar».")
    add_number(document, "Los mensajes recibidos se marcan como leídos al abrir la conversación.")
    add_callout(document, "Restricción:", "No es posible enviarse mensajes a sí mismo.")

    add_heading(document, "10.3 Chatbot", 2)
    document.add_paragraph("El chatbot está disponible para usuarios autenticados y verifica el correo. Puede enviar consultas desde la página de asistente y esperar la respuesta.")

    add_heading(document, "10.4 Canales", 2)
    add_number(document, "Abra «Canales».")
    add_number(document, "Seleccione un canal.")
    add_number(document, "Abra «Mensajes».")
    add_number(document, "Escriba y envíe su mensaje.")
    add_number(document, "Los mensajes propios o autorizados pueden eliminarse desde su opción correspondiente.")

    add_heading(document, "10.5 Amistades", 2)
    add_bullet(document, "Enviar una solicitud de amistad.")
    add_bullet(document, "Aceptar una solicitud recibida.")
    add_bullet(document, "Rechazar una solicitud.")
    add_bullet(document, "Eliminar una amistad existente.")

    add_heading(document, "10.6 Notificaciones", 2)
    add_bullet(document, "Abrir el panel de notificaciones.")
    add_bullet(document, "Marcar una notificación como leída.")
    add_bullet(document, "Marcar todas como leídas.")
    add_bullet(document, "Eliminar las notificaciones que ya no sean necesarias.")

    add_heading(document, "11. Catálogos", 1)
    document.add_paragraph("Los catálogos permiten organizar las comunidades y los juegos. Están disponibles según los permisos del equipo.")
    add_table(
        document,
        ["Catálogo", "Uso"],
        [
            ("Juegos", "Identificar los juegos asociados a comunidades y publicaciones."),
            ("Plataformas", "Clasificar si la actividad corresponde a PC, consola u otra plataforma."),
            ("Idiomas", "Definir los idiomas admitidos por una comunidad."),
            ("Etiquetas", "Organizar y buscar contenido mediante etiquetas."),
        ],
    )
    add_number(document, "Abra el módulo correspondiente.")
    add_number(document, "Consulte el listado.")
    add_number(document, "Use «Crear» si tiene permisos.")
    add_number(document, "Complete nombre y datos asociados.")
    add_number(document, "Guarde, edite o elimine según su autorización.")

    add_heading(document, "12. Problemas y reportes", 1)
    add_heading(document, "12.1 Reportar un problema", 2)
    add_number(document, "Abra «Problemas» o «Soporte».")
    add_number(document, "Seleccione «Crear reporte».")
    add_number(document, "Describa qué ocurrió y cuándo.")
    add_number(document, "Agregue las referencias o capturas disponibles.")
    add_number(document, "Seleccione el nivel o categoría si se solicita.")
    add_number(document, "Envie el reporte.")

    add_heading(document, "12.2 Reportes de soporte", 2)
    add_bullet(document, "Consultar reportes abiertos.")
    add_bullet(document, "Agregar una respuesta.")
    add_bullet(document, "Marcar o cambiar el estado según los permisos.")
    add_bullet(document, "Votar en reportes disponibles.")

    add_heading(document, "12.3 Reportes de moderación", 2)
    add_bullet(document, "Consultar los reportes pendientes.")
    add_bullet(document, "Abrir el detalle de la incidencia.")
    add_bullet(document, "Cambiar el estado a pendiente, revisado o rechazado.")
    add_callout(document, "Importante:", "Solo los usuarios autorizados pueden cambiar estados o resolver acciones de moderación.")

    add_heading(document, "13. Seguridad y buenas prácticas", 1)
    add_heading(document, "13.1 Recomendaciones", 2)
    for text in (
        "No comparta su contraseña ni códigos de recuperación.",
        "Use una contraseña diferente a la usada en otros servicios.",
        "Cierre sesión en equipos compartidos.",
        "Active 2FA o passkeys cuando estén disponibles.",
        "Revise permisos antes de publicar o eliminar contenido.",
        "No incluya datos personales innecesarios en publicaciones o reportes.",
        "Mantenga el navegador actualizado.",
    ):
        add_bullet(document, text)

    add_heading(document, "13.2 Permisos", 2)
    document.add_paragraph(
        "Nexus valida permisos mediante autenticación, verificación de correo, pertenencia al equipo y políticas de acceso. "
        "Ocultar un botón no reemplaza estas protecciones: una acción solo debe ejecutarse si el usuario está autorizado."
    )

    add_heading(document, "14. Solución de problemas", 1)
    add_table(
        document,
        ["Problema", "Acción recomendada"],
        [
            ("No puedo iniciar sesión", "Verifique correo y contraseña, restablezca la contraseña o revise si hay 2FA activo."),
            ("No recibo el correo de verificación", "Revise spam o correo no deseado y solicite un nuevo mensaje."),
            ("No aparece un módulo", "Compruebe que pertenece al equipo y que su cuenta está verificada."),
            ("Acción denegada", "El usuario no tiene permisos; solicite al propietario o administrador el cambio correspondiente."),
            ("Una imagen no se carga", "Compruebe el formato y tamaño permitidos, o revise la conexión."),
            ("No puedo enviar un mensaje", "Confirme que la conversación está disponible y que no supera los límites de envío."),
            ("Cambios no visibles", "Recargue la página y cierre/reabra la sesión si persiste."),
        ],
        [Cm(5), Cm(11)],
    )

    add_heading(document, "15. Directorio comunitario opcional", 1)
    document.add_paragraph(
        "El repositorio puede incluir un servicio independiente llamado «Community Directory». "
        "Es una API en TypeScript y Prisma para administrar comunidades por medio de operaciones técnicas."
    )
    add_bullet(document, "No es necesario para usar el portal principal de Laravel.")
    add_bullet(document, "Su uso está destinado a desarrolladores o administradores técnicos.")
    add_bullet(document, "Expone operaciones de crear, consultar, actualizar y eliminar comunidades.")
    add_bullet(document, "Debe ejecutarse y configurarse por separado.")

    add_heading(document, "16. Preguntas frecuentes", 1)
    add_heading(document, "¿Necesito pertenecer a un equipo para navegar?", 2)
    document.add_paragraph("No. La portada, noticias públicas, comunidades públicas y soporte pueden estar disponibles sin equipo. Los módulos internos sí requieren la autorización correspondiente.")

    add_heading(document, "¿Puedo tener varios equipos?", 2)
    document.add_paragraph("Sí. Puede pertenecer a varios equipos y cambiar de contexto desde el menú o la configuración.")

    add_heading(document, "¿Crear una comunidad crea también un equipo?", 2)
    document.add_paragraph("No. La opción «Crear comunidad» del catálogo público crea una comunidad y registra al creador como administrador. La creación de equipos es un flujo separado.")

    add_heading(document, "¿Qué significa que un jugador está activo?", 2)
    document.add_paragraph("Significa que existe una sesión autenticada reciente dentro del periodo configurado; no equivale a una conexión en tiempo real.")

    add_heading(document, "¿Quién puede administrar una comunidad?", 2)
    document.add_paragraph("Generalmente el creador, propietarios y miembros con rol administrativo, según las reglas establecidas.")

    add_heading(document, "¿Qué hago si encuentro contenido inapropiado?", 2)
    document.add_paragraph("Use las opciones de reporte o moderación disponibles y describa la incidencia con el mayor detalle posible.")

    add_heading(document, "Anexo A. Rutas principales", 1)
    add_table(
        document,
        ["Ruta", "Acceso"],
        [
            ("/", "Portada pública."),
            ("/noticias-publicas", "Noticias públicas."),
            ("/comunidad-publica", "Catálogo público de comunidades."),
            ("/comunidad-publica/crear", "Crear comunidad; requiere cuenta autenticada y verificada."),
            ("POST /comunidad-publica", "Guardar comunidad sin crear un equipo."),
            ("/soporte-publico", "Soporte público."),
            ("/login", "Inicio de sesión."),
            ("/register", "Registro."),
            ("/settings/profile", "Configuración de perfil."),
            ("/settings/security", "Seguridad y autenticación."),
            ("/settings/teams", "Equipos del usuario."),
            ("/chat/{usuario}", "Chat privado."),
            ("/jugadores", "Buscar usuarios y filtrar por estado."),
            ("/amistades", "Gestión de amistades."),
            ("/notificaciones", "Panel de notificaciones."),
            ("/{equipo}/dashboard", "Dashboard del equipo."),
            ("/{equipo}/comunidad", "Administración de comunidades."),
            ("/{equipo}/noticias", "Noticias del equipo."),
            ("/{equipo}/problemas", "Problemas y soporte."),
            ("/{equipo}/canales", "Canales de comunicación."),
        ],
        [Cm(5.5), Cm(10.5)],
    )

    add_heading(document, "Anexo B. Preparación del entorno de uso local", 1)
    document.add_paragraph("Esta sección es de referencia técnica para quien necesite ejecutar una copia local.")
    add_number(document, "Instale PHP 8.3 o superior, Composer y Node.js.")
    add_number(document, "Configure el archivo .env y la conexión de base de datos.")
    add_number(document, "Ejecute composer install.")
    add_number(document, "Ejecute php artisan key:generate.")
    add_number(document, "Ejecute php artisan migrate --seed para entornos de demostración.")
    add_number(document, "Ejecute npm install y npm run build.")
    add_number(document, "Ejecute php artisan storage:link.")
    add_number(document, "Inicie php artisan serve y, en otra terminal, npm run dev.")
    add_callout(document, "Precaución:", "migrate:fresh --seed elimina datos existentes y solo debe utilizarse en desarrollo.")
    add_callout(document, "Despliegue:", "Para que el contador de usuarios activos consulte sesiones en producción, configure SESSION_DRIVER=database y SESSION_TABLE=sessions y ejecute las migraciones. No cargue los seeders de demostración en una base con datos reales.")

    add_heading(document, "Anexo C. Glosario", 1)
    add_table(
        document,
        ["Término", "Significado"],
        [
            ("Equipo", "Espacio organizado con usuarios, roles y módulos propios."),
            ("Miembro", "Usuario que pertenece a un equipo."),
            ("Propietario", "Usuario responsable principal del equipo o comunidad."),
            ("Administrador", "Usuario con permisos amplios de gestión."),
            ("2FA", "Autenticación de dos factores."),
            ("Passkey", "Credencial moderna asociada al dispositivo o navegador."),
            ("Middleware", "Protección técnica que valida acceso y contexto."),
            ("Policy", "Regla que determina si un usuario puede realizar una acción."),
            ("Moderación", "Proceso de revisar e resolver incidencias o contenido."),
        ],
    )

    # Footer separators and section settings
    for section in document.sections:
        section.different_first_page_header_footer = False

    output.parent.mkdir(parents=True, exist_ok=True)
    document.save(output)


if __name__ == "__main__":
    output = Path(__file__).resolve().parent / OUTPUT_DEFAULT
    build_document(output)
    print(f"Manual generado: {output}")
