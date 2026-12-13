"""Escenas propias de los videos de la semana del 14 al 19 de diciembre de 2026.

Se suman a las comunes de escenas_20261123.py, a las de escenas_20261130.py y escenas_20261207.py
y al motor de render_semana.py.
"""
import escenas_20261123 as ec
from render_semana import (W, NIGHT, NIGHT2, SALT, MUTED, SEA, EMBER, ease, mezcla, texto_c, miles,
                           F_DISP, F_BODY, F_MONO)

GRIS = (90, 120, 126)


def escena_pares(d, p, prm):
    """Dos barras por fila (antes y ahora). prm: titulo, sub, filas [(etq, antes, ahora)], hi, lo,
    leyenda (antes, ahora), nota."""
    texto_c(d, 250, prm["titulo"], F_DISP(56, 750), SALT)
    texto_c(d, 322, prm["sub"], F_BODY(34, 400), MUTED)
    filas = prm["filas"]
    mx = max(max(a, b) for _, a, b in filas)
    x0, xmax, y, alto, gap = 300, W - 190, 470, 30, 34
    # leyenda
    la, lb = prm["leyenda"]
    fl = F_BODY(30, 500)
    d.rounded_rectangle((x0, 392, x0 + 34, 422), 8, fill=GRIS)
    d.text((x0 + 46, 390), la, font=fl, fill=MUTED)
    xl = x0 + 46 + d.textlength(la, font=fl) + 50
    d.rounded_rectangle((xl, 392, xl + 34, 422), 8, fill=SEA)
    d.text((xl + 46, 390), lb, font=fl, fill=MUTED)
    for i, (lab, a, b) in enumerate(filas):
        g = ease(p * 2.6 - i * 0.1)
        yy = y + i * (2 * alto + 6 + gap)
        col = EMBER if lab in prm.get("hi", ()) else SEA
        f = F_BODY(36, 600)
        w = d.textlength(lab, font=f)
        d.text((x0 - 24 - w, yy + 10), lab, font=f, fill=mezcla(NIGHT, SALT, g))
        for k, (v, c) in enumerate(((a, GRIS), (b, col))):
            ys = yy + k * (alto + 6)
            largo = max(6, (xmax - x0) * v / mx * g)
            d.rounded_rectangle((x0, ys, x0 + largo, ys + alto), 10, fill=c)
            d.text((x0 + largo + 14, ys - 4), miles(round(v * g)), font=F_MONO(30),
                   fill=SALT if k else MUTED)
    c = ease((p - 0.5) * 3)
    if prm.get("nota"):
        texto_c(d, y + len(filas) * (2 * alto + 6 + gap) + 4, prm["nota"], F_BODY(28, 400), mezcla(NIGHT, MUTED, c))


def escena_linea(d, p, prm):
    """Serie mensual con un pico marcado. prm: titulo, sub, serie [n], etiquetas {i: texto}, pico, valle."""
    texto_c(d, 250, prm["titulo"], F_DISP(56, 750), SALT)
    texto_c(d, 322, prm["sub"], F_BODY(34, 400), MUTED)
    s = prm["serie"]
    mx = max(s)
    x0, x1, y0, y1 = 110, W - 110, 520, 1120
    d.line([(x0, y1), (x1, y1)], fill=GRIS, width=2)
    n = len(s)
    pts = [(x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * v / mx) for i, v in enumerate(s)]
    hasta = max(2, int(n * ease(p * 1.8)))
    d.line(pts[:hasta], fill=SEA, width=6, joint="curve")
    for i, txt in prm.get("etiquetas", {}).items():
        d.text((pts[i][0] - 30, y1 + 16), txt, font=F_MONO(28), fill=MUTED)
    a = ease((p - 0.45) * 3)
    if hasta > prm["pico"]:
        x, y = pts[prm["pico"]]
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=EMBER)
        t = prm["texto_pico"]
        f = F_DISP(52, 800)
        d.text((min(x + 30, W - 60 - d.textlength(t, font=f)), y - 10), t, font=f, fill=mezcla(NIGHT, EMBER, a))
    if prm.get("valle") is not None and hasta > prm["valle"]:
        x, y = pts[prm["valle"]]
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=SALT)
        t = prm["texto_valle"]
        f = F_BODY(38, 600)
        d.text((x + 26, y - 70), t, font=f, fill=mezcla(NIGHT, SALT, a))


def escena_ficha_fecha(d, p, prm):
    """Ficha de ejemplo con 'Fecha de firma' y 'Plazo' resaltados."""
    a = ease(p * 2.5)
    x0, x1, y0 = 110, W - 110, 300
    d.rounded_rectangle((x0, y0, x1, y0 + 640), 32, fill=mezcla(NIGHT, NIGHT2, a),
                        outline=mezcla(NIGHT, SEA, a * 0.6), width=3)
    d.text((x0 + 50, y0 + 40), "CONTRATO · SECOP II", font=F_MONO(32), fill=mezcla(NIGHT, SEA, a))
    campos = [("Entidad", "Alcaldía de ……", False), ("Fecha de firma", "15 de enero", True),
              ("Plazo", "6 meses", True)]
    for i, (k, v, marca) in enumerate(campos):
        b = ease(p * 2.8 - 0.2 - i * 0.15)
        y = y0 + 120 + i * 140
        if marca:
            c = ease((p - 0.25 - 0.15 * (i - 1)) * 3)
            d.rounded_rectangle((x0 + 30, y - 16, x1 - 30, y + 110), 20, outline=mezcla(NIGHT, EMBER, c), width=5)
        d.text((x0 + 60, y), k, font=F_BODY(32, 500), fill=mezcla(NIGHT, MUTED, b))
        d.text((x0 + 60, y + 40), v, font=F_DISP(50, 750), fill=mezcla(NIGHT, EMBER if marca else SALT, b))
    c = ease((p - 0.45) * 3)
    texto_c(d, 1000, "Mira la fecha de firma y el plazo", F_DISP(52, 750), mezcla(NIGHT, EMBER, c))
    texto_c(d, 1080, "Ficha de ejemplo, sin datos reales", F_BODY(28, 400), mezcla(NIGHT, MUTED, c))


def escena_lista(d, p, prm):
    """Ranking completo compacto (hasta 13 filas). prm: titulo, sub, filas [(etq, pct)], hi, lo, nota."""
    texto_c(d, 240, prm["titulo"], F_DISP(52, 750), SALT)
    texto_c(d, 308, prm["sub"], F_BODY(32, 400), MUTED)
    filas = prm["filas"]
    x0, xmax, y, alto, gap = 330, W - 170, 380, 52, 12
    for i, (lab, pc) in enumerate(filas):
        g = ease(p * 2.6 - i * 0.06)
        col = EMBER if lab in prm.get("hi", ()) else SEA if lab in prm.get("lo", ()) else GRIS
        yy = y + i * (alto + gap)
        f = F_BODY(32, 600)
        w = d.textlength(lab, font=f)
        d.text((x0 - 20 - w, yy + 8), lab, font=f, fill=mezcla(NIGHT, SALT, g))
        d.rounded_rectangle((x0, yy, xmax, yy + alto), 12, fill=NIGHT2)
        largo = (xmax - x0) * pc / 100 * g
        if largo > 14:
            d.rounded_rectangle((x0, yy, x0 + largo, yy + alto), 12, fill=col)
        d.text((x0 + largo + 12, yy + 6), f"{round(pc * g)} %", font=F_MONO(32), fill=SALT)
    c = ease((p - 0.5) * 3)
    if prm.get("nota"):
        texto_c(d, y + len(filas) * (alto + gap) + 10, prm["nota"], F_BODY(28, 400), mezcla(NIGHT, MUTED, c))


def escena_palabras(d, p, prm):
    """Mosaico de procesos con la palabra inicial; los que dicen 'mantenimiento' se encienden.
    prm: titulo, items [(palabra, marca)], grande, sub."""
    texto_c(d, 250, prm["titulo"], F_DISP(52, 750), SALT)
    items = prm["items"]
    cols, aw, ah, gx, gy = 3, 290, 96, 20, 18
    x0 = (W - (cols * aw + (cols - 1) * gx)) / 2
    y0 = 350
    on_t = 0.45
    for i, (pal, marca) in enumerate(items):
        r, c = divmod(i, cols)
        x, y = x0 + c * (aw + gx), y0 + r * (ah + gy)
        ap = ease(p * 3 - i * 0.05)
        on = marca and p > on_t
        d.rounded_rectangle((x, y, x + aw, y + ah), 20, fill=mezcla(NIGHT, EMBER if on else NIGHT2, ap),
                            outline=mezcla(NIGHT, SEA, ap * 0.6), width=2)
        f = F_BODY(30 if len(pal) < 14 else 26, 600)
        texto_c(d, y + (ah - f.size) / 2 - 4, pal, f, mezcla(NIGHT, NIGHT if on else SALT, ap), cx=x + aw / 2)
    a = ease((p - on_t) * 3)
    yb = y0 + ((len(items) + cols - 1) // cols) * (ah + gy) + 20
    texto_c(d, yb, prm["grande"], F_DISP(84, 850), mezcla(NIGHT, EMBER, a))
    texto_c(d, yb + 100, prm["sub"], F_BODY(36, 500), mezcla(NIGHT, SALT, a))


def escena_codigo(d, p, prm):
    """Código UNSPSC de 8 dígitos por partes. prm: partes [(dígitos, nombre)], pie."""
    a = ease(p * 2.5)
    texto_c(d, 270, "CÓDIGO UNSPSC", F_MONO(40), mezcla(NIGHT, SEA, a))
    partes = prm["partes"]
    f = F_DISP(150, 850)
    total = sum(d.textlength(s, font=f) for s, _ in partes) + 40 * (len(partes) - 1)
    x = (W - total) / 2
    for i, (s, nombre) in enumerate(partes):
        b = ease(p * 3 - 0.3 - i * 0.25)
        w = d.textlength(s, font=f)
        col = EMBER if i < 2 else SALT
        d.text((x, 360), s, font=f, fill=mezcla(NIGHT, col, b))
        texto_c(d, 560, nombre, F_BODY(30, 500), mezcla(NIGHT, MUTED, b), cx=x + w / 2)
        x += w + 40
    c = ease((p - 0.4) * 3)
    for i, ln in enumerate(prm["pie"]):
        texto_c(d, 720 + i * 90, ln, F_DISP(54, 750), mezcla(NIGHT, SALT if i else EMBER, c))


PROPIAS = {"pares": escena_pares, "linea": escena_linea, "ficha_fecha": escena_ficha_fecha,
           "lista": escena_lista, "palabras": escena_palabras, "codigo": escena_codigo}
