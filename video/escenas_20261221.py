"""Escenas propias de los videos de la semana del 21 al 26 de diciembre de 2026.

Se suman a las comunes de escenas_20261123.py, a las de escenas_20261130.py, escenas_20261207.py
y escenas_20261214.py, y al motor de render_semana.py.
"""
import escenas_20261123 as ec
from render_semana import (W, NIGHT, NIGHT2, SALT, MUTED, SEA, EMBER, ease, mezcla, texto_c,
                           F_DISP, F_BODY, F_MONO)


def escena_montos(d, p, prm):
    """Filas con nombre y valor en millones. prm: titulo, sub, filas [(nombre, valor)], total, nota."""
    a = ease(p * 2.5)
    texto_c(d, 260, prm["titulo"], F_DISP(64, 800), mezcla(NIGHT, SALT, a))
    texto_c(d, 345, prm["sub"], F_BODY(34, 400), mezcla(NIGHT, MUTED, a))
    for i, (nom, val) in enumerate(prm["filas"]):
        b = ease(p * 2.8 - 0.25 - i * 0.22)
        y = 450 + i * 180
        d.rounded_rectangle((100, y, W - 100, y + 150), 32, fill=mezcla(NIGHT, NIGHT2, b),
                            outline=mezcla(NIGHT, SEA, b * 0.7), width=3)
        d.text((140, y + 45), nom, font=F_DISP(56, 750), fill=mezcla(NIGHT, SALT, b))
        s = ec.millones(val)
        f = F_DISP(58, 850)
        d.text((W - 140 - d.textlength(s, font=f), y + 45), s, font=f, fill=mezcla(NIGHT, EMBER, b))
    c = ease((p - 0.5) * 3)
    y = 450 + len(prm["filas"]) * 180 + 20
    if prm.get("total"):
        texto_c(d, y, prm["total"], F_DISP(84, 850), mezcla(NIGHT, EMBER, c))
        y += 110
    if prm.get("nota"):
        texto_c(d, y, prm["nota"], F_BODY(32, 500), mezcla(NIGHT, MUTED, c))


def escena_ficha_objeto(d, p, prm):
    """Ficha con el objeto del contrato y las palabras 'Aunar esfuerzos' resaltadas."""
    a = ease(p * 2.5)
    x0, x1, y0 = 110, W - 110, 300
    d.rounded_rectangle((x0, y0, x1, y0 + 620), 32, fill=mezcla(NIGHT, NIGHT2, a),
                        outline=mezcla(NIGHT, SEA, a * 0.6), width=3)
    d.text((x0 + 50, y0 + 40), "CONTRATO · SECOP II", font=F_MONO(32), fill=mezcla(NIGHT, SEA, a))
    d.text((x0 + 60, y0 + 120), "Objeto del contrato", font=F_BODY(32, 500), fill=mezcla(NIGHT, MUTED, a))
    c = ease((p - 0.2) * 3)
    d.rounded_rectangle((x0 + 40, y0 + 175, x1 - 40, y0 + 265), 18, outline=mezcla(NIGHT, EMBER, c), width=5)
    d.text((x0 + 70, y0 + 190), "Aunar esfuerzos", font=F_DISP(56, 800), fill=mezcla(NIGHT, EMBER, a))
    for i, ln in enumerate(["entre la gobernación y el", "municipio de ……, para", "cofinanciar el proyecto ……"]):
        d.text((x0 + 70, y0 + 290 + i * 70), ln, font=F_DISP(46, 600), fill=mezcla(NIGHT, SALT, a))
    b = ease((p - 0.4) * 3)
    texto_c(d, 990, "Aunar esfuerzos = convenio", F_DISP(60, 800), mezcla(NIGHT, EMBER, b))
    texto_c(d, 1075, "entre entidades públicas · directo por ley", F_BODY(36, 500), mezcla(NIGHT, SALT, b))
    texto_c(d, 1135, "Ficha de ejemplo, sin datos reales", F_BODY(28, 400), mezcla(NIGHT, MUTED, b))


def escena_referencia(d, p, prm):
    """Mismo proceso publicado dos veces: dos números distintos y una sola referencia.
    prm: ref, mun, pubs [(fecha, numero)]."""
    a = ease(p * 2.5)
    texto_c(d, 260, prm["mun"], F_DISP(84, 800), mezcla(NIGHT, SALT, a))
    for i, (fecha, num) in enumerate(prm["pubs"]):
        b = ease(p * 2.8 - 0.3 - i * 0.45)
        y = 400 + i * 230
        d.rounded_rectangle((100, y, W - 100, y + 190), 32, fill=mezcla(NIGHT, NIGHT2, b),
                            outline=mezcla(NIGHT, SEA, b * 0.7), width=3)
        d.text((140, y + 30), fecha, font=F_DISP(52, 750), fill=mezcla(NIGHT, SALT, b))
        d.text((140, y + 105), num, font=F_MONO(40), fill=mezcla(NIGHT, MUTED, b))
    c = ease((p - 0.55) * 3)
    texto_c(d, 900, "La misma referencia:", F_BODY(42, 600), mezcla(NIGHT, SALT, c))
    f = F_DISP(80, 850)
    w = d.textlength(prm["ref"], font=f)
    d.rounded_rectangle((W / 2 - w / 2 - 36, 970, W / 2 + w / 2 + 36, 1090), 28, outline=mezcla(NIGHT, EMBER, c),
                        width=6)
    texto_c(d, 985, prm["ref"], f, mezcla(NIGHT, EMBER, c))


PROPIAS = {"montos": escena_montos, "ficha_objeto": escena_ficha_objeto, "referencia": escena_referencia}
