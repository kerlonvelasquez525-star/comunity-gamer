"""
Genera el documento de estructura de costos de Nexus Community.

Uso:
    python docs/generar_estructura_costos_nexus.py
    python docs/generar_estructura_costos_nexus.py --margin 30 --output docs/mi-informe.docx

Los valores financieros son una referencia mensual en COP adaptada al proyecto.
Representan un equipo pequeno y un mes con un proyecto/producto activo.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Inches, Pt, RGBColor


PROJECT_NAME = "Nexus Community"
OUTPUT_DEFAULT = "estructura-costos-nexus.docx"

COSTOS_FIJOS = [
    ("Gastos de administracion",
     "Licencias base de oficina, internet, energia, papeleria, contabilidad y asesoria legal/tributaria.",
     1_200_000),
    ("Gasto indirecto de fabricacion",
     "IDE, GitHub/GitLab Teams, Jira/Trello, Figma, staging y servidores base de la empresa.",
     850_000),
    ("Mano de obra indirecta",
     "Project Manager/Scrum Master, soporte tecnico general, ventas o administracion.",
     3_500_000),
    ("Impuestos",
     "Obligaciones municipales y fiscales fijas, excluyendo impuestos variables sobre ventas.",
     600_000),
    ("Gasto de comercializacion",
     "Pauta digital base, sitio web corporativo, dominio y correo comercial.",
     900_000),
    ("Depreciacion",
     "Desgaste mensual de laptops, PCs, monitores y mobiliario.",
     450_000),
    ("Amortizacion a inversion",
     "Recuperacion mensual de constitucion, software perpetuo o desarrollo del MVP y arquitectura base.",
     500_000),
    ("Costo financiero",
     "Cuotas bancarias, manejo de cuentas, intereses y comisiones fijas.",
     200_000),
]

COSTOS_VARIABLES = [
    ("Materia prima",
     "APIs por consumo, bases de datos, almacenamiento y servidores de produccion que escalan con trafico.",
     1_500_000),
    ("Materiales e insumos",
     "Temas, librerias, dominios y certificados asociados a un despliegue puntual.",
     400_000),
    ("Mano de obra directa",
     "Desarrollo Frontend/Backend/Full Stack, diseno UI/UX y QA asignados al proyecto.",
     6_000_000),
    ("Gasto variable de comercializacion",
     "Comisiones comerciales, pasarela de pagos y bonos por metas.",
     750_000),
]


def cop(value: int) -> str:
    return f"$ {value:,.0f}".replace(",", ".")


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}shd")
    if shd is None:
        from docx.oxml import OxmlElement
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fill", fill)


def set_repeat_table_header(row) -> None:
    from docx.oxml import OxmlElement
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val", "true")
    tr_pr.append(tbl_header)


def set_margins(document: Document) -> None:
    for section in document.sections:
        section.top_margin = Cm(1.5)
        section.bottom_margin = Cm(1.5)
        section.left_margin = Cm(1.7)
        section.right_margin = Cm(1.7)


def add_heading(document: Document, text: str, level: int = 1) -> None:
    paragraph = document.add_heading(text, level=level)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT


def add_cost_table(document: Document, title: str, rows: Iterable[tuple[str, str, int]], total: int) -> None:
    add_heading(document, title, level=2)
    table = document.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"

    headers = ("Categoria", "Aplicacion real en software", "Valor mensual COP")
    for index, text in enumerate(headers):
        cell = table.rows[0].cells[index]
        cell.text = text
        set_cell_shading(cell, "8F1537")
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    set_repeat_table_header(table.rows[0])

    for category, application, amount in rows:
        cells = table.add_row().cells
        cells[0].text = category
        cells[1].text = application
        cells[2].text = cop(amount)
        cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

        if len(table.rows) % 2 == 1:
            set_cell_shading(cells[0], "F6EDF0")
            set_cell_shading(cells[1], "F6EDF0")
            set_cell_shading(cells[2], "F6EDF0")

    total_row = table.add_row().cells
    total_row[0].merge(total_row[1])
    total_row[0].text = f"Total {title}"
    total_row[2].text = cop(total)
    for cell in total_row:
        set_cell_shading(cell, "DDB9C3")
        for run in cell.paragraphs[0].runs:
            run.bold = True
    total_row[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    widths = (Cm(4.2), Cm(9.0), Cm(3.4))
    for row in table.rows:
        for index, width in enumerate(widths):
            row.cells[index].width = width

    document.add_paragraph()


def add_summary_table(document: Document, cost_fixed: int, cost_variable: int, margin_percent: float) -> None:
    add_heading(document, "Resumen economico", level=1)
    total = cost_fixed + cost_variable
    margin = round(total * margin_percent / 100)
    sale_price = total + margin

    table = document.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.rows[0].cells[0].text = "Concepto"
    table.rows[0].cells[1].text = "Valor COP"
    for cell in table.rows[0].cells:
        set_cell_shading(cell, "8F1537")
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

    summary = [
        ("Costos fijos", cost_fixed),
        ("Costos variables", cost_variable),
        ("Costo total mensual", total),
        (f"Margen sugerido ({margin_percent:.0f}% sobre costo)", margin),
        ("Precio minimo de facturacion", sale_price),
    ]
    for concept, amount in summary:
        cells = table.add_row().cells
        cells[0].text = concept
        cells[1].text = cop(amount)
        cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    for cell in table.rows[-1].cells:
        set_cell_shading(cell, "DDB9C3")
        for run in cell.paragraphs[0].runs:
            run.bold = True


def build_document(output_path: Path, margin_percent: float) -> tuple[int, int, int, int]:
    document = Document()
    set_margins(document)

    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run("ESTRUCTURA DE COSTOS").bold = True
    title.runs[0].font.size = Pt(22)
    title.runs[0].font.color.rgb = RGBColor(143, 21, 55)

    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run(f"{PROJECT_NAME} - Plataforma social para comunidades de videojuegos")
    run.bold = True
    run.font.size = Pt(12)

    note = document.add_paragraph(
        "Nota: los valores siguientes son referencias mensuales en pesos colombianos (COP), "
        "ajustables segun el equipo, la infraestructura, el alcance y el volumen real."
    )
    note.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    cost_fixed = sum(amount for _, _, amount in COSTOS_FIJOS)
    cost_variable = sum(amount for _, _, amount in COSTOS_VARIABLES)

    add_cost_table(document, "Costos fijos", COSTOS_FIJOS, cost_fixed)
    add_cost_table(document, "Costos variables", COSTOS_VARIABLES, cost_variable)
    add_summary_table(document, cost_fixed, cost_variable, margin_percent)

    add_heading(document, "Datos reales del proyecto considerados", level=1)
    project_facts = [
        "Aplicacion principal Laravel 13 con PHP 8.3, Blade, Livewire, Fortify, Eloquent y Vite.",
        "Interfaz construida con Tailwind CSS y componentes Flux.",
        "Servicio opcional independiente en TypeScript, Express y Prisma.",
        "Modulos operativos: autenticacion con verificacion de correo, busqueda de jugadores activos/inactivos, amistades y creacion publica de comunidades separada de equipos.",
        "Incluye equipos, noticias, chat, canales, foros, soporte y moderacion; los seeders son datos gamer sinteticos de desarrollo, no datos de usuarios.",
        "Sincronizacion oficial de noticias mediante RSS/XML cada seis horas.",
        "Bases compatibles: MySQL/MariaDB o SQLite; el directorio comunitario usa SQLite por defecto.",
    ]
    for fact in project_facts:
        document.add_paragraph(fact, style="List Bullet")

    add_heading(document, "Supuestos y alcance", level=1)
    assumptions = [
        "Escenario representativo de un mes con un proyecto o producto activo.",
        "Nexus Community requiere mantenimiento para sus modulos y actualizaciones oficiales.",
        "Los costos variables crecen con usuarios activos, trafico, almacenamiento, integraciones externas y volumen de proyectos.",
        f"El margen de {margin_percent:.0f}% se calcula sobre el costo total.",
        "Los importes son estimaciones ilustrativas en COP, no tarifas confirmadas ni cotizaciones de proveedores.",
        "La infraestructura real debe validarse con cotizaciones vigentes de hosting, base de datos, almacenamiento, dominio, correo y herramientas.",
    ]
    for assumption in assumptions:
        document.add_paragraph(assumption, style="List Bullet")

    add_heading(document, "Formulacion utilizada", level=1)
    document.add_paragraph("CT = CF + CV")
    document.add_paragraph("Margen = CT x porcentaje de margen")
    document.add_paragraph("Precio minimo = CT + Margen")

    footer = document.sections[0].footer
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.add_run(f"{PROJECT_NAME} | Estructura de costos").font.size = Pt(8)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)

    total = cost_fixed + cost_variable
    margin = round(total * margin_percent / 100)
    sale_price = total + margin
    return cost_fixed, cost_variable, total, sale_price


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Genera el documento Word de estructura de costos.")
    parser.add_argument(
        "--output",
        default=OUTPUT_DEFAULT,
        help=f"Ruta de salida relativa al directorio docs (predeterminado: {OUTPUT_DEFAULT}).",
    )
    parser.add_argument(
        "--margin",
        type=float,
        default=30.0,
        help="Porcentaje de margen sobre el costo total (predeterminado: 30).",
    )
    args = parser.parse_args()
    if not 0 <= args.margin <= 100:
        parser.error("--margin debe estar entre 0 y 100")
    return args


def main() -> None:
    args = parse_args()
    script_dir = Path(__file__).resolve().parent
    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = script_dir / output_path

    fixed, variable, total, sale_price = build_document(output_path, args.margin)
    print(f"Documento generado: {output_path}")
    print(f"Costos fijos: {cop(fixed)}")
    print(f"Costos variables: {cop(variable)}")
    print(f"Costo total: {cop(total)}")
    print(f"Precio minimo: {cop(sale_price)}")


if __name__ == "__main__":
    main()