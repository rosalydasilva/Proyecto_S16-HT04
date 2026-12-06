from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable
)

carpeta = Path(__file__).resolve().parent
archivo_md = carpeta / "INFORME_HT04.md"
archivo_pdf = carpeta / "INFORME_HT04.pdf"

if not archivo_md.exists():
    raise FileNotFoundError("No se encontró INFORME_HT04.md")

# Fuentes de Windows para mostrar correctamente tildes y caracteres especiales.
fuente = Path(r"C:\Windows\Fonts\arial.ttf")
fuente_negrita = Path(r"C:\Windows\Fonts\arialbd.ttf")
fuente_cursiva = Path(r"C:\Windows\Fonts\ariali.ttf")

if fuente.exists() and fuente_negrita.exists():
    pdfmetrics.registerFont(TTFont("Arial", str(fuente)))
    pdfmetrics.registerFont(TTFont("Arial-Bold", str(fuente_negrita)))
    if fuente_cursiva.exists():
        pdfmetrics.registerFont(TTFont("Arial-Italic", str(fuente_cursiva)))
    pdfmetrics.registerFontFamily(
        "Arial", normal="Arial", bold="Arial-Bold",
        italic="Arial-Italic" if fuente_cursiva.exists() else "Arial",
        boldItalic="Arial-Bold"
    )
    FONT = "Arial"
    BOLD = "Arial-Bold"
else:
    FONT = "Helvetica"
    BOLD = "Helvetica-Bold"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="TituloInforme", parent=styles["Title"],
    fontName=BOLD, fontSize=17, leading=22,
    alignment=TA_CENTER, textColor=colors.HexColor("#17365D"),
    spaceAfter=8
))
styles.add(ParagraphStyle(
    name="Subtitulo", parent=styles["Normal"],
    fontName=FONT, fontSize=10, leading=14,
    alignment=TA_CENTER, textColor=colors.HexColor("#444444"),
    spaceAfter=18
))
styles.add(ParagraphStyle(
    name="H1Custom", parent=styles["Heading1"],
    fontName=BOLD, fontSize=13, leading=17,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=13, spaceAfter=7, keepWithNext=True
))
styles.add(ParagraphStyle(
    name="H2Custom", parent=styles["Heading2"],
    fontName=BOLD, fontSize=11, leading=14,
    textColor=colors.HexColor("#24527A"),
    spaceBefore=9, spaceAfter=5, keepWithNext=True
))
styles.add(ParagraphStyle(
    name="Cuerpo", parent=styles["BodyText"],
    fontName=FONT, fontSize=9.3, leading=13.5,
    alignment=TA_JUSTIFY, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="Lista", parent=styles["BodyText"],
    fontName=FONT, fontSize=9.2, leading=13,
    leftIndent=14, firstLineIndent=-9, spaceAfter=3
))
styles.add(ParagraphStyle(
    name="Celda", parent=styles["BodyText"],
    fontName=FONT, fontSize=8, leading=10
))
styles.add(ParagraphStyle(
    name="CeldaCabecera", parent=styles["BodyText"],
    fontName=BOLD, fontSize=8, leading=10,
    textColor=colors.white
))

def formato_inline(texto):
    texto = escape(texto)
    texto = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", texto)
    texto = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", texto)
    texto = re.sub(r"\*(.+?)\*", r"<i>\1</i>", texto)
    return texto

lineas = archivo_md.read_text(encoding="utf-8-sig").splitlines()
elementos = []
i = 0
primer_titulo = True

while i < len(lineas):
    linea = lineas[i].strip()

    if not linea:
        i += 1
        continue

    # Tablas Markdown
    if linea.startswith("|") and i + 1 < len(lineas) and re.match(
        r"^\s*\|?[\s:|-]+\|?\s*$", lineas[i + 1]
    ):
        filas = []
        while i < len(lineas) and lineas[i].strip().startswith("|"):
            partes = [p.strip() for p in lineas[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r"[:\- ]+", p or " ") for p in partes):
                filas.append(partes)
            i += 1

        if filas:
            cantidad = max(len(f) for f in filas)
            datos = []
            for numero, fila in enumerate(filas):
                fila += [""] * (cantidad - len(fila))
                estilo = "CeldaCabecera" if numero == 0 else "Celda"
                datos.append([Paragraph(formato_inline(c), styles[estilo]) for c in fila])

            tabla = Table(datos, repeatRows=1, hAlign="LEFT")
            tabla.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#24527A")),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#AAB7C4")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1),
                 [colors.white, colors.HexColor("#F1F5F9")]),
            ]))
            elementos.append(Spacer(1, 4))
            elementos.append(tabla)
            elementos.append(Spacer(1, 8))
        continue

    if linea.startswith("# "):
        titulo = linea[2:].strip()
        if primer_titulo:
            elementos.append(Paragraph(formato_inline(titulo), styles["TituloInforme"]))
            primer_titulo = False
        else:
            elementos.append(Paragraph(formato_inline(titulo), styles["H1Custom"]))
        i += 1
        continue

    if linea.startswith("## "):
        elementos.append(Paragraph(formato_inline(linea[3:]), styles["Subtitulo"]))
        i += 1
        continue

    if linea.startswith("### "):
        elementos.append(Paragraph(formato_inline(linea[4:]), styles["H1Custom"]))
        i += 1
        continue

    if linea.startswith("---"):
        elementos.append(HRFlowable(width="100%", color=colors.grey))
        elementos.append(Spacer(1, 6))
        i += 1
        continue

    if re.match(r"^\d+\.\s+", linea):
        contenido = re.sub(r"^\d+\.\s+", "", linea)
        elementos.append(Paragraph("• " + formato_inline(contenido), styles["Lista"]))
        i += 1
        continue

    if linea.startswith("- "):
        elementos.append(Paragraph("• " + formato_inline(linea[2:]), styles["Lista"]))
        i += 1
        continue

    elementos.append(Paragraph(formato_inline(linea), styles["Cuerpo"]))
    i += 1

def pie_pagina(canvas, doc):
    canvas.saveState()
    canvas.setFont(FONT, 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(2 * cm, 1.1 * cm, "Informe técnico - Tarea HT-04 - Semana 16")
    canvas.drawRightString(A4[0] - 2 * cm, 1.1 * cm, f"Página {doc.page}")
    canvas.restoreState()

documento = SimpleDocTemplate(
    str(archivo_pdf),
    pagesize=A4,
    rightMargin=2 * cm,
    leftMargin=2 * cm,
    topMargin=1.8 * cm,
    bottomMargin=1.8 * cm,
    title="Informe Técnico - Tarea HT-04",
    author="Rosaly Celeste Dasilva Yuimachi"
)

documento.build(
    elementos,
    onFirstPage=pie_pagina,
    onLaterPages=pie_pagina
)

print("\nPDF GENERADO CORRECTAMENTE")
print(f"Archivo: {archivo_pdf}")
print(f"Tamaño: {archivo_pdf.stat().st_size:,} bytes")
