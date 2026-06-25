#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de cartones para Bingo Musical FestivOms.

Crea un PDF A4 en blanco y negro con:
- 120 cartones únicos
- 4 cartones por página
- cuadrícula 5x5
- casilla central LIBRE
- líneas de corte
- títulos en texto real

Uso:
    python generar_bingo_festivoms.py

Requisitos:
    pip install reportlab
"""

import os
import random
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    PageBreak,
    Spacer,
)
from reportlab.lib.styles import ParagraphStyle


# =========================
# CONFIGURACIÓN
# =========================

OUTPUT_PDF = "Bingo_FestivOms_120_cartones_A4_4porpagina.pdf"
NUM_CARTONES = 120
CARTONES_POR_PAGINA = 4
SEMILLA_ALEATORIA = 20260628  # Cambia este número si quieres otra combinación

TITULO = "BINGO MUSICAL"
SUBTITULO = "FESTIVOMS 2026"
CASILLA_LIBRE = "LIBRE"

# Márgenes mínimos para que los cartones llenen bastante la página
MARGEN_PAGINA = 5 * mm

# Tamaños de texto
TAM_TITULO = 13
TAM_SUBTITULO = 8
TAM_NUMERO = 9
TAM_CANCION = 7
TAM_LIBRE = 10


# Lista de canciones. He eliminado el duplicado de "Si Antes Te Hubiera Conocido".
CANCIONES = [
    "Me Fui de Vacaciones",
    "NO BATIDÃO",
    "Tú Me Dejaste De Querer",
    "Orange County",
    "NUEVAYoL",
    "Ojitos Lindos",
    "DESPECHÁ",
    "La Perla",
    "Si Antes Te Hubiera Conocido",
    "La Camisa Negra",
    "Atrévete-Te-Te",
    "Zapatillas",
    "Caminando por la vida",
    "Obsesión",
    "Todos los días sale el sol",
    "El aire de la calle",
    "Cantando",
    "It's My Life",
    "Wannabe",
    "Fiesta Pagana",
    "Mari Carmen",
    "Petar-ho",
    "Eso Que Tú Me Das",
    "Camino de la vida",
    "Madre Tierra",
    "Blitzkrieg Bop",
    "La Ciudad Huele a Sudor",
    "Girls & Boys",
    "Elijo a Pikachu",
    "Amigos para Siempre",
    "El Vals del Obrero",
    "Colores",
    "LAS BABYS",
    "Bailando",
    "Del Revés",
    "Llepolies",
    "Papaya",
    "Sarà perché ti amo",
    "Danza Kuduro",
    "si quieres",
    "Chicken Banana",
    "Tengo Calor",
    "Pedro",
    "Espresso Macchiato",
    "Pas vraiment",
    "Calle Luna Calle Sol",
    "Y No Hago Mas Na'",
    "Calm Down",
    "Ya es verano",
    "Like a Prayer",
    "Poker Face",
    "Bad Romance",
    "La flaca",
    "Aserejé",
    "Waka Waka",
    "No Puedo Vivir Sin Ti",
    "Fuego",
    "Tobogan",
    "Hay Que Venir Al Sur",
    "You're The One That I Want",
    "La Revolución Sexual",
    "La Bilirrubina",
    "Pump Up The Jam",
    "Lemon Tree",
    "Coti x Coti",
    "La Vuelta Al Mundo",
    "I Will Survive",
    "Don't Stop Me Now",
    "...Baby One More Time",
    "YMCA",
    "Rock DJ",
    "Around the World",
    "Dreams",
    "Billie Jean",
    "Born to Run",
    "Glory Days",
    "Six Seven",
    "Back Staba",
    "Rumba de Barcelona",
]


# =========================
# FUNCIONES
# =========================

def registrar_fuente():
    """Registra una fuente TTF si existe; si no, usa Helvetica."""
    posibles_fuentes = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/Library/Fonts/Arial.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for ruta in posibles_fuentes:
        if os.path.exists(ruta):
            pdfmetrics.registerFont(TTFont("FuenteBingo", ruta))
            return "FuenteBingo"
    return "Helvetica"


def normalizar_lista(canciones):
    """Elimina duplicados conservando orden."""
    vistas = set()
    limpias = []
    for c in canciones:
        c = c.strip()
        if c and c not in vistas:
            limpias.append(c)
            vistas.add(c)
    return limpias


def crear_cartones_unicos(canciones, total, semilla):
    """Genera cartones únicos de 24 canciones + LIBRE central."""
    random.seed(semilla)
    cartones = []
    firmas = set()

    intentos = 0
    while len(cartones) < total:
        intentos += 1
        if intentos > total * 1000:
            raise RuntimeError("No se han podido generar suficientes cartones únicos.")

        seleccion = random.sample(canciones, 24)
        firma = tuple(sorted(seleccion))
        if firma in firmas:
            continue

        firmas.add(firma)
        cartones.append(seleccion)

    return cartones


def crear_tabla_carton(numero, canciones_carton, fuente):
    """Crea un cartón individual como tabla ReportLab."""
    estilo_titulo = ParagraphStyle(
        "titulo",
        fontName=fuente,
        fontSize=TAM_TITULO,
        leading=TAM_TITULO + 1,
        alignment=TA_CENTER,
        spaceAfter=0,
    )
    estilo_sub = ParagraphStyle(
        "sub",
        fontName=fuente,
        fontSize=TAM_SUBTITULO,
        leading=TAM_SUBTITULO + 1,
        alignment=TA_CENTER,
        spaceAfter=0,
    )
    estilo_num = ParagraphStyle(
        "num",
        fontName=fuente,
        fontSize=TAM_NUMERO,
        leading=TAM_NUMERO + 1,
        alignment=TA_CENTER,
        spaceAfter=0,
    )
    estilo_cancion = ParagraphStyle(
        "cancion",
        fontName=fuente,
        fontSize=TAM_CANCION,
        leading=TAM_CANCION + 1,
        alignment=TA_CENTER,
        spaceAfter=0,
    )
    estilo_libre = ParagraphStyle(
        "libre",
        fontName=fuente,
        fontSize=TAM_LIBRE,
        leading=TAM_LIBRE + 1,
        alignment=TA_CENTER,
        spaceAfter=0,
    )

    header = Table(
        [[
            Paragraph(f"<b>{TITULO}</b>", estilo_titulo),
        ],
        [
            Paragraph(f"<b>{SUBTITULO}</b>", estilo_sub),
        ],
        [
            Paragraph(f"Cartón {numero:03d}", estilo_num),
        ]],
        colWidths=[92 * mm],
        rowHeights=[8 * mm, 5 * mm, 6 * mm],
    )
    header.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
    ]))

    grid_data = []
    idx = 0
    for r in range(5):
        row = []
        for c in range(5):
            if r == 2 and c == 2:
                row.append(Paragraph(f"<b>{CASILLA_LIBRE}</b>", estilo_libre))
            else:
                row.append(Paragraph(canciones_carton[idx], estilo_cancion))
                idx += 1
        grid_data.append(row)

    grid = Table(
        grid_data,
        colWidths=[18.4 * mm] * 5,
        rowHeights=[16.5 * mm] * 5,
    )
    grid.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.45, colors.black),
        ("BOX", (0, 0), (-1, -1), 0.8, colors.black),
        ("BACKGROUND", (2, 2), (2, 2), colors.HexColor("#E8E8E8")),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 1),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))

    carton = Table(
        [[header], [Spacer(1, 1.5 * mm)], [grid]],
        colWidths=[94 * mm],
    )
    carton.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.7, colors.black),
        ("LEFTPADDING", (0, 0), (-1, -1), 1.5 * mm),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1.5 * mm),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5 * mm),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5 * mm),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))

    return carton


def dibujar_lineas_corte(canvas, doc):
    """Dibuja líneas de corte en el centro de la página."""
    w, h = A4
    canvas.saveState()
    canvas.setDash(3, 3)
    canvas.setStrokeColor(colors.grey)
    canvas.setLineWidth(0.4)

    # Línea vertical central
    canvas.line(w / 2, 4 * mm, w / 2, h - 4 * mm)

    # Línea horizontal central
    canvas.line(4 * mm, h / 2, w - 4 * mm, h / 2)

    canvas.setDash()
    canvas.setFont("Helvetica", 8)
    canvas.drawCentredString(w / 2, h - 4 * mm, "✂")
    canvas.drawCentredString(w / 2, 2.5 * mm, "✂")
    canvas.drawCentredString(2.5 * mm, h / 2, "✂")
    canvas.drawCentredString(w - 2.5 * mm, h / 2, "✂")
    canvas.restoreState()


def generar_pdf():
    fuente = registrar_fuente()
    canciones = normalizar_lista(CANCIONES)

    if len(canciones) < 24:
        raise ValueError("Necesitas al menos 24 canciones.")

    cartones = crear_cartones_unicos(canciones, NUM_CARTONES, SEMILLA_ALEATORIA)

    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=A4,
        leftMargin=MARGEN_PAGINA,
        rightMargin=MARGEN_PAGINA,
        topMargin=MARGEN_PAGINA,
        bottomMargin=MARGEN_PAGINA,
    )

    story = []

    for pagina in range(NUM_CARTONES // CARTONES_POR_PAGINA):
        i = pagina * 4
        c1 = crear_tabla_carton(i + 1, cartones[i], fuente)
        c2 = crear_tabla_carton(i + 2, cartones[i + 1], fuente)
        c3 = crear_tabla_carton(i + 3, cartones[i + 2], fuente)
        c4 = crear_tabla_carton(i + 4, cartones[i + 3], fuente)

        pagina_tabla = Table(
            [[c1, c2], [c3, c4]],
            colWidths=[99 * mm, 99 * mm],
            rowHeights=[143 * mm, 143 * mm],
        )
        pagina_tabla.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 1 * mm),
            ("RIGHTPADDING", (0, 0), (-1, -1), 1 * mm),
            ("TOPPADDING", (0, 0), (-1, -1), 1 * mm),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1 * mm),
        ]))

        story.append(pagina_tabla)
        if pagina < (NUM_CARTONES // CARTONES_POR_PAGINA) - 1:
            story.append(PageBreak())

    doc.build(story, onFirstPage=dibujar_lineas_corte, onLaterPages=dibujar_lineas_corte)

    print(f"PDF generado: {Path(OUTPUT_PDF).resolve()}")
    print(f"Cartones: {NUM_CARTONES}")
    print(f"Páginas: {NUM_CARTONES // CARTONES_POR_PAGINA}")
    print(f"Canciones en lista: {len(canciones)}")


if __name__ == "__main__":
    generar_pdf()
