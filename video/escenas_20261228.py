"""Escenas propias de los videos de la semana del 28 de diciembre de 2026 al 2 de enero de 2027.

Se suman a las comunes de escenas_20261123.py y a las de las semanas anteriores.
"""
from render_semana import W, NIGHT, SALT, MUTED, SEA, EMBER, ease, mezcla, texto_c, F_DISP, F_BODY, F_MONO

GRIS = (90, 120, 126)


def escena_linea_meses(d, p, prm):
    """Serie mensual con pico y valle; las etiquetas nunca se salen del cuadro.
    prm: titulo, sub, serie [n], etiquetas {i: texto}, pico, texto_pico, valle, texto_valle."""
    texto_c(d, 250, prm["titulo"], F_DISP(56, 750), SALT)
    texto_c(d, 322, prm["sub"], F_BODY(34, 400), MUTED)
    s = prm["serie"]
    mx = max(s)
    x0, x1, y0, y1 = 110, W - 140, 520, 1120
    d.line([(x0, y1), (x1, y1)], fill=GRIS, width=2)
    n = len(s)
    pts = [(x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * v / mx) for i, v in enumerate(s)]
    hasta = max(2, int(n * ease(p * 1.8)))
    d.line(pts[:hasta], fill=SEA, width=6, joint="curve")
    for i, txt in prm.get("etiquetas", {}).items():
        d.text((pts[i][0] - 30, y1 + 16), txt, font=F_MONO(28), fill=MUTED)
    a = ease((p - 0.45) * 3)

    def rotulo(i, t, f, col, dy, r):
        x, y = pts[i]
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        w = d.textlength(t, font=f)
        tx = x + 30 if x + 30 + w <= W - 50 else x - 30 - w
        d.text((tx, y + dy), t, font=f, fill=mezcla(NIGHT, col, a))

    if hasta > prm["pico"]:
        rotulo(prm["pico"], prm["texto_pico"], F_DISP(52, 800), EMBER, -10, 16)
    if prm.get("valle") is not None and hasta > prm["valle"]:
        rotulo(prm["valle"], prm["texto_valle"], F_DISP(52, 800), SALT, -80, 12)


PROPIAS = {"linea_meses": escena_linea_meses}
