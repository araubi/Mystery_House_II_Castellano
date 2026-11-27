#!/usr/bin/env python3
# Genera la solución en PDF de la traducción al castellano de Mystery House II.
# pdf_solucion.py CAPTURAS_PARTIDA CAPTURAS_INTRO SALIDA.pdf
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solucion, build
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image,
                                Table, TableStyle, PageBreak, KeepTogether)

cap, intro, salida = sys.argv[1:4]
DOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
F = '/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('S', F + 'DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('SB', F + 'DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('M', F + 'DejaVuSansMono.ttf'))
pdfmetrics.registerFont(TTFont('J', '/usr/share/fonts/truetype/fonts-japanese-gothic.ttf'))
AZUL = colors.HexColor('#3a3fb0')
st = dict(
    tit=ParagraphStyle('tit', fontName='SB', fontSize=26, leading=32, textColor=AZUL, alignment=1),
    sub=ParagraphStyle('sub', fontName='S', fontSize=12, leading=16, alignment=1),
    h1=ParagraphStyle('h1', fontName='SB', fontSize=16, leading=20, textColor=AZUL, spaceBefore=6, spaceAfter=6),
    h2=ParagraphStyle('h2', fontName='SB', fontSize=12.5, leading=16, textColor=AZUL, spaceBefore=4, spaceAfter=3),
    p=ParagraphStyle('p', fontName='S', fontSize=9.5, leading=13, spaceAfter=4),
    ord=ParagraphStyle('ord', fontName='M', fontSize=9, leading=12.5, backColor=colors.HexColor('#eef0ff'),
                       borderPadding=4, spaceBefore=4, spaceAfter=6),
    en=ParagraphStyle('en', fontName='M', fontSize=7, leading=9, textColor=colors.grey, spaceAfter=6),
    pie=ParagraphStyle('pie', fontName='S', fontSize=7.5, leading=9, alignment=1),
)

def P(t, s='p'): return Paragraph(t, st[s])

# ---- explicación de cada trozo de la solución
EXPL = [
 ('La escalera',
  'Abre la puerta de la entrada y pasa al vestíbulo. Por la puerta oeste se va al comedor, y por '
  'la del norte de este, a la sala del cuadro. Al este está la sala de la chimenea: en su armario '
  'del sur está la escalera.'),
 ('El cuarto oculto y el agujero del techo',
  'En la sala de la chimenea, al registrar la chimenea aparece una puerta que lleva a un cuarto '
  'oculto. En la silla hay una nota, pero todavía no se puede leer. Vuelve al comedor (en su '
  'mesa se ve una llave verde, que no hace falta) y pasa al vestíbulo. Pon la escalera bajo el '
  'agujero del techo. Desde ahora la escalera se queda puesta para siempre.'),
 ('El vaso y el cuchillo',
  'Al este del vestíbulo está la cocina. En la nevera hay un vaso y en el aparador un cuchillo. '
  'Coge los dos y vuelve a la sala del cuadro. <b>Cuidado:</b> no pases nunca por el cuadro del '
  'oeste de esa sala; detrás hay un fantasma que acaba la partida.'),
 ('La nota y el martillo',
  'Con el vaso en la mano, la nota del cuarto oculto ya se puede leer: «A las 3 se abre la '
  'puerta». En el comedor, corta la ventana del oeste con el cuchillo y sal junto al jardín. '
  'Deja el vaso (vuelve a la nevera) y coge el martillo.'),
 ('La llave roja',
  'Sube por la escalera desde el vestíbulo al primer piso. En el dormitorio del oeste hay un '
  'armario con la llave roja (deja antes el cuchillo, porque solo se pueden llevar dos cosas). '
  'Mueve el cuadro del norte y pasa a la salita. <b>No salgas nunca por el oeste del dormitorio:</b> '
  'se cae al jardín.'),
 ('La llave rosa, el reloj y la pared',
  'En la chimenea de la salita hay una caja fuerte que se abre con la llave roja: dentro está la '
  'llave rosa. En el distribuidor pon el reloj a las 3 (AJUSTAR RELOJ y, cuando pregunta la hora, '
  '3): se abre un hueco. Detrás hay un agujero en el techo que sube al segundo piso. En el '
  'pasillo alto mueve el armario del oeste y pasa a la sala del MSX. Rompe la pared del norte con '
  'el martillo.'),
 ('La pala y el papel',
  'En la cámara secreta hay otra caja: se abre con la llave rosa y dentro está la llave blanca, '
  'pero aún no se puede coger (llevas el martillo y la llave rosa). Ve al desván, deja las dos '
  'cosas en el armario y coge la pala. Baja, entra en la habitación del primer piso y, en el baño, '
  'coge el papel: «Estante 2, libro 3».'),
 ('El libro',
  'Sube otra vez al segundo piso y ve a la biblioteca. LEER LIBRO pregunta el estante y el libro: '
  '2 y 3. El libro da la combinación de la caja del sótano: D-3 I-3 (derecha 3, izquierda 3).'),
 ('El agujero del jardín y la vela',
  'Baja a la planta baja y ve al jardín. Cava el suelo con la pala: se abre un agujero que baja '
  'al sótano. En el armario de la chimenea de la planta baja está la vela; deja allí la pala.'),
 ('Las cerillas y el sótano',
  'Sube al primer piso: en el armario de la habitación están las cerillas (y un tabaco que no '
  'sirve para nada). Baja, ve al jardín y baja al sótano. Enciende la vela nada más llegar: '
  'moverse a oscuras en el sótano es mortal.'),
 ('El diamante y la llave blanca',
  'Al este del sótano está la caja fuerte. Ajústala a 3 y 3, ábrela y coge el diamante (deja '
  'antes las cerillas). Sube, deja la vela y vuelve a la cámara secreta del segundo piso a por '
  'la llave blanca.'),
 ('La salida',
  'Baja a la cocina. La puerta del este es la salida: se abre con la llave blanca y solo deja '
  'salir si llevas el diamante.'),
]
ELEG = [[0, 3, 8, 11, 16, 20], [23, 25, 29, 39, 44, 46], [50, 53, 57, 60, 64, 76],
        [80, 86, 97, 98, 100, 102], [109, 113, 116, 122, 125, 129], [131, 135, 139, 148, 157, 161],
        [164, 166, 174, 185, 197, 200], [206, 213, 216, 219, 221], [233, 237, 244, 253, 257, 259],
        [271, 278, 280, 289, 291], [295, 298, 304, 306, 331, 333], [342, 350, 352, 354, 999]]

DIRECC = {'N', 'S', 'E', 'O', 'SUBIR', 'BAJAR'}
def ordenes(palabras):
    """Agrupa las palabras en órdenes (verbo + nombre + números, o una dirección)."""
    res = []
    for w in palabras:
        if w in DIRECC: res.append([w])
        elif w.isdigit() or (res and len(res[-1]) == 1 and res[-1][0] not in DIRECC): res[-1].append(w)
        else: res.append([w])
    return res

def captura(n, pie):
    f = os.path.join(cap, '%03d_' % n) if n not in (0, 999) else None
    if n == 0: f = os.path.join(cap, '000_inicio.png')
    elif n == 999: f = os.path.join(cap, '999_final.png')
    else: f = [os.path.join(cap, x) for x in sorted(os.listdir(cap)) if x.startswith('%03d_' % n)][0]
    return [Image(f, width=56 * mm, height=42 * mm), P(pie, 'pie')]

def rejilla(celdas):
    filas = [celdas[i:i + 3] for i in range(0, len(celdas), 3)]
    while len(filas[-1]) < 3: filas[-1].append('')
    t = Table([[c if c else '' for c in f] for f in filas], colWidths=[60 * mm] * 3)
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    return t

def pie_pagina(c, d):
    c.saveState(); c.setFont('S', 7.5); c.setFillColor(colors.grey)
    c.drawString(18 * mm, 10 * mm, 'Mystery House II (Micro Cabin / Arrow Soft, 1984) · solución de la traducción al castellano')
    c.drawRightString(192 * mm, 10 * mm, str(d.page)); c.restoreState()

doc = BaseDocTemplate(salida, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm,
                      bottomMargin=16 * mm, title='Mystery House II – solución', author='araubi')
doc.addPageTemplates([PageTemplate('n', [Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height)],
                                   onPage=pie_pagina)])
E = []
# ---- portada
E += [Spacer(1, 25 * mm), P('Mystery House II', 'tit'), P('<font name="J">ミステリーハウス II</font> · MSX · 1984', 'sub'),
      Spacer(1, 4 * mm), P('Solución completa de la traducción al castellano', 'sub'), Spacer(1, 10 * mm)]
E.append(rejilla([captura_i for captura_i in (
    [Image(os.path.join(intro, 'a75.png'), width=56 * mm, height=42 * mm), P('Título', 'pie')],
    [Image(os.path.join(intro, 'b100.png'), width=56 * mm, height=42 * mm), P('Instrucciones', 'pie')],
    [Image(os.path.join(intro, 'd520.png'), width=56 * mm, height=42 * mm), P('Empieza la partida', 'pie')])]))
E += [Spacer(1, 10 * mm),
      P('Programa: Kazuhiko Ogawa. Producción: Arrow Soft. Distribución: Micro Cabin. '
        '© 1984 de sus autores. Traducción al castellano y solución: araubi, 2026, sin ánimo '
        'de lucro.', 'sub'), PageBreak()]
# ---- cómo se juega
E += [P('Cómo se juega', 'h1'),
      P('Estás ante la puerta de la Mystery House y tienes que encontrar el diamante escondido '
        'dentro y salir con él. Cada orden tiene dos partes: el juego pregunta <b>Orden:</b> '
        '(el verbo) y <b>¿Qué?</b> (el nombre). Las palabras se escriben sin tildes. Para moverse '
        'basta con la dirección: N, S, E, O (o NORTE, SUR, ESTE, OESTE), SUBIR y BAJAR.'),
      P('Una dirección distinta de la que miras solo te hace girar y muestra esa pared; '
        'repetirla te hace avanzar si hay paso. Las puertas hay que abrirlas cada vez que se '
        'pasa por ellas. Solo se pueden llevar <b>dos cosas</b>; lo que se deja (DEJAR) vuelve a '
        'su escondite original, así que nunca se pierde nada. La partida se graba en cinta con '
        'GRABAR PARTIDA.'),
      P('Verbos (con sus sinónimos)', 'h2')]
vv = [[', '.join(v)] for v in build.VERBOS]
nn = [', '.join(t[1:]) for t in build.NOMBRES]
E.append(P(' · '.join(c[0] for c in vv)))
E += [P('Nombres', 'h2'), P(' · '.join(nn)),
      P('También valen las palabras inglesas del original (OPEN, TAKE, SEARCH, DOOR, KEY…).'),
      P('Peligros', 'h2'),
      P('• El cuadro del oeste de la sala del cuadro (planta baja): detrás hay un fantasma.<br/>'
        '• La puerta del oeste del dormitorio (primer piso): da al vacío.<br/>'
        '• El sótano a oscuras: hay que encender la vela antes de dar un paso.'),
      P('Carga', 'h2'),
      P('CLOAD y RUN, como el original. Al pulsar F1 se carga el juego solo, y luego pide la '
        'cinta de datos (son los ficheros DAT que siguen en la misma cinta). En un MSX con '
        'disquetera hay que arrancar con SHIFT pulsado, porque el juego necesita casi toda la '
        'memoria.'), PageBreak()]
# ---- mapas
E.append(P('Mapa de la casa', 'h1'))
E.append(P('El norte está arriba. En rojo, los pasos entre salas; con asterisco, lo que hay que '
           'abrir, mover o romper antes de pasar.'))
E.append(Image(os.path.join(DOC, 'mapa.png'), width=174 * mm, height=144 * mm))
E.append(PageBreak())
# ---- solución
E.append(P('Solución paso a paso', 'h1'))
E.append(P('Cada orden va en una línea aparte en el juego: primero el verbo y después el nombre. '
           'Las direcciones se escriben solas en «Orden:». Debajo de cada parte, en gris, las '
           'mismas órdenes en el inglés del original.'))
n = 1
for k, (tr_es, tr_en) in enumerate(zip(solucion.es(), solucion.orig())):
    ords = ordenes(tr_es)
    ult = {}
    i = n
    for o in ords:
        i += len(o); ult[i - 1] = ' '.join(o)
    ult[0] = 'Al empezar'; ult[999] = 'Fin del juego'
    tit, txt = EXPL[k]
    bloque = [P('%d. %s' % (k + 1, tit), 'h2'), P(txt),
              P(' · '.join(' '.join(o) for o in ords), 'ord'), P(' '.join(tr_en), 'en')]
    celdas = []
    for e in ELEG[k]:
        pie = ult.get(e)
        if pie is None:
            pie = [v for kk, v in sorted(ult.items()) if kk >= e and kk != 999][0]
        celdas.append(captura(e, pie))
    E.append(KeepTogether(bloque + [rejilla(celdas)]))
    n += len(tr_es)
doc.build(E)
print('ok', salida)
