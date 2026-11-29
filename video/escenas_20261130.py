"""Escenas propias de los videos de la semana del 30 de noviembre al 4 de diciembre de 2026.

Se suman a las comunes de escenas_20261123.py y al motor de render_semana.py.
"""
import render_semana as rs
import escenas_20261123 as ec
from render_semana import (W, NIGHT, NIGHT2, SALT, MUTED, SEA, EMBER, ease, mezcla, texto_c,
                           F_DISP, F_BODY, F_MONO)

GRIS = ec.GRIS


def escena_total(d, p, prm):
    """Total de procesos abiertos. prm: n, valor (millones), desde (texto)."""
    n = int(prm["n"] * ease(p * 2.2))
    a = ease(p * 3)
    texto_c(d, 330, "Caribe colombiano", F_BODY(48, 600), mezcla(NIGHT, SEA, a))
    texto_c(d, 430, str(n), F_DISP(330, 850), mezcla(NIGHT, SALT, a))
    texto_c(d, 820, "procesos abiertos", F_DISP(76, 750), mezcla(NIGHT, SALT, a))
    texto_c(d, 910, "a la medida de una MiPyme", F_DISP(60, 650), mezcla(NIGHT, EMBER, a))
    b = ease((p - 0.35) * 2.5)
    texto_c(d, 1030, "Mínima cuantía y selección abreviada", F_BODY(38, 500), mezcla(NIGHT, MUTED, b))
    texto_c(d, 1082, "hasta $500 millones · " + ec.millones(prm["valor"]).replace(" millones", " M en total"),
            F_BODY(38, 500), mezcla(NIGHT, MUTED, b))
    ec.pastilla(d, 1170, prm["desde"], F_MONO(34), mezcla(NIGHT, EMBER, b))


def escena_aviso(d, p, prm):
    """Selección abreviada de menor cuantía: primero se manifiesta interés."""
    a = ease(p * 2.5)
    ec.pastilla(d, 290, "OJO", F_MONO(34), mezcla(NIGHT, EMBER, a), True, mezcla(EMBER, SALT, a))
    texto_c(d, 410, "Selección abreviada", F_DISP(84), mezcla(NIGHT, SALT, a))
    texto_c(d, 510, "de menor cuantía", F_DISP(84), mezcla(NIGHT, SALT, a))
    for i, (num, t1) in enumerate((("1", "Manifiesta interés"), ("2", "Presenta tu oferta"))):
        b = ease(p * 2.8 - 0.5 - i * 0.45)
        y = 660 + i * 190
        d.rounded_rectangle((130, y, W - 130, y + 150), 36, fill=mezcla(NIGHT, NIGHT2, b),
                            outline=mezcla(NIGHT, SEA if i == 0 else EMBER, b), width=4)
        d.ellipse((170, y + 30, 260, y + 120), fill=mezcla(NIGHT, SEA if i == 0 else EMBER, b))
        texto_c(d, y + 36, num, F_DISP(64), NIGHT, cx=215)
        d.text((300, y + 40), t1, font=F_DISP(64, 750), fill=mezcla(NIGHT, SALT, b))
    c = ease((p - 0.45) * 2.5)
    texto_c(d, 1080, "Revisa el cronograma", F_BODY(44, 600), mezcla(NIGHT, SEA, c))
    texto_c(d, 1140, "en SECOP II", F_BODY(44, 500), mezcla(NIGHT, MUTED, c))


def escena_ficha_dias(d, p, prm):
    """Ficha de ejemplo con el campo 'Días adicionados' (0 y luego 45)."""
    a = ease(p * 2.5)
    x0, x1, y0 = 110, W - 110, 300
    d.rounded_rectangle((x0, y0, x1, y0 + 760), 32, fill=mezcla(NIGHT, NIGHT2, a),
                        outline=mezcla(NIGHT, SEA, a * 0.6), width=3)
    d.text((x0 + 50, y0 + 40), "CONTRATO · SECOP II", font=F_MONO(32), fill=mezcla(NIGHT, SEA, a))
    cambio = p > 0.55
    campos = [("Entidad", "Alcaldía de ……"), ("Objeto", "Mejoramiento de vía ……"),
              ("Plazo pactado", "90 días"), ("Fecha de firma", "…… de 2026"),
              ("Días adicionados", "45" if cambio else "0")]
    for i, (k, v) in enumerate(campos):
        b = ease(p * 2.8 - 0.2 - i * 0.12)
        y = y0 + 120 + i * 120
        ultimo = i == len(campos) - 1
        if ultimo:
            c = ease((p - 0.4) * 3)
            d.rounded_rectangle((x0 + 30, y - 16, x1 - 30, y + 100), 20,
                                outline=mezcla(NIGHT, EMBER if cambio else SEA, c), width=5)
        d.text((x0 + 60, y), k, font=F_BODY(32, 500), fill=mezcla(NIGHT, MUTED, b))
        d.text((x0 + 60, y + 40), v, font=F_DISP(46, 750),
               fill=mezcla(NIGHT, (EMBER if cambio else SEA) if ultimo else SALT, b))
    c = ease((p - 0.4) * 3)
    texto_c(d, 1100, "0 = terminó en el plazo · un número = hubo prórroga" if cambio else
            "0 = terminó en el plazo pactado", F_BODY(32, 500), mezcla(NIGHT, SALT, c))
    texto_c(d, 1160, "Ficha de ejemplo, sin datos reales", F_BODY(28, 400), mezcla(NIGHT, MUTED, c))


def escena_pasos(d, p, prm):
    """Tres pasos numerados. prm: titulo, pasos [texto]."""
    a = ease(p * 2.5)
    texto_c(d, 300, prm["titulo"], F_DISP(96), mezcla(NIGHT, SALT, a))
    for i, t1 in enumerate(prm["pasos"]):
        b = ease(p * 2.8 - 0.3 - i * 0.35)
        y = 470 + i * 200
        col = SEA if i < len(prm["pasos"]) - 1 else EMBER
        d.rounded_rectangle((110, y, W - 110, y + 160), 36, fill=mezcla(NIGHT, NIGHT2, b),
                            outline=mezcla(NIGHT, col, b), width=4)
        d.ellipse((150, y + 35, 240, y + 125), fill=mezcla(NIGHT, col, b))
        texto_c(d, y + 42, str(i + 1), F_DISP(64), NIGHT, cx=195)
        d.text((275, y + 50), t1, font=F_DISP(48, 750), fill=mezcla(NIGHT, SALT, b))


def escena_podio(d, p, prm):
    """Tres filas de ranking. prm: titulo, sub, filas [(lugar, dep, pct)], col, nota."""
    a = ease(p * 2.5)
    col = prm.get("col", EMBER)
    texto_c(d, 270, prm["titulo"], F_DISP(84), mezcla(NIGHT, col, a))
    texto_c(d, 380, prm["sub"], F_BODY(38, 500), mezcla(NIGHT, MUTED, a))
    for i, (lugar, dep, pct) in enumerate(prm["filas"]):
        b = ease(p * 2.8 - 0.25 - i * 0.25)
        y = 480 + i * 220
        d.rounded_rectangle((90, y, W - 90, y + 180), 36, fill=mezcla(NIGHT, NIGHT2, b),
                            outline=mezcla(NIGHT, col, b * 0.8), width=3)
        d.ellipse((125, y + 50, 205, y + 130), fill=mezcla(NIGHT, col, b))
        texto_c(d, y + 58, str(i + 1), F_DISP(56), NIGHT, cx=165)
        d.text((240, y + 30), lugar, font=F_DISP(64, 800), fill=mezcla(NIGHT, SALT, b))
        d.text((240, y + 110), dep, font=F_BODY(36, 500), fill=mezcla(NIGHT, MUTED, b))
        s = f"{pct:.1f} %".replace(".", ",")
        f = F_DISP(72, 850)
        d.text((W - 130 - d.textlength(s, font=f), y + 50), s, font=f, fill=mezcla(NIGHT, col, b))
    c = ease((p - 0.5) * 3)
    if prm.get("nota"):
        texto_c(d, 1170, prm["nota"], F_BODY(30, 400), mezcla(NIGHT, MUTED, c))


def escena_visitas(d, p, prm):
    """Contrato con pocas visualizaciones. prm: valor, visitas, ent, cierre."""
    a = ease(p * 2.5)
    texto_c(d, 300, ec.millones(prm["valor"]), F_DISP(96, 850), mezcla(NIGHT, SALT, a))
    texto_c(d, 420, prm["ent"], F_BODY(44, 600), mezcla(NIGHT, MUTED, a))
    b = ease((p - 0.15) * 2.5)
    texto_c(d, 520, str(prm["visitas"]), F_DISP(380, 850), mezcla(NIGHT, EMBER, b))
    texto_c(d, 950, "visualizaciones en SECOP II", F_DISP(60, 750), mezcla(NIGHT, SALT, b))
    texto_c(d, 1030, "al 29 de noviembre", F_BODY(40, 500), mezcla(NIGHT, MUTED, b))
    c = ease((p - 0.3) * 2.5)
    _, m, dd = prm["cierre"].split("-")
    ec.pastilla(d, 1130, f"Cierra el {int(dd)} de {ec.MESES[int(m)]}", F_DISP(48, 700),
                mezcla(NIGHT, SEA, c), True, mezcla(SEA, NIGHT, c))


def escena_puntos(d, p, prm):
    """n puntos de un total, los primeros k resaltados. prm: total, k, grande, sub."""
    tot, k = prm["total"], prm["k"]
    cols, lado, gap = 9, 78, 18
    filas = (tot + cols - 1) // cols
    x0 = (W - (cols * lado + (cols - 1) * gap)) / 2
    y0 = 330
    for i in range(tot):
        r, c = divmod(i, cols)
        x, y = x0 + c * (lado + gap), y0 + r * (lado + gap)
        ap = ease(p * 3 - i * 0.015)
        on = i < k and p > 0.15 + i * 0.006
        d.ellipse((x, y, x + lado, y + lado), fill=mezcla(NIGHT, EMBER if on else NIGHT2, ap),
                  outline=mezcla(NIGHT, SEA, ap * 0.5), width=2)
    a = ease((p - 0.3) * 2.5)
    yb = y0 + filas * (lado + gap) + 40
    texto_c(d, yb, prm["grande"], F_DISP(110, 850), mezcla(NIGHT, EMBER, a))
    texto_c(d, yb + 135, prm["sub"], F_BODY(44, 600), mezcla(NIGHT, SALT, a))


PROPIAS = {"total": escena_total, "aviso": escena_aviso, "ficha_dias": escena_ficha_dias,
           "pasos": escena_pasos, "podio": escena_podio, "visitas": escena_visitas, "puntos": escena_puntos}
