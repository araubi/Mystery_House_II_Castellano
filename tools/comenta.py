# -*- coding: utf-8 -*-
# Genera los listados comentados (cargador y juego) del original japonés
import sys
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kana import leg2

CARGADOR={
1:"""CARGADOR «MYS*2» (10.916 bytes de BASIC tokenizado, se carga con CLOAD).
Líneas 1-5: cabecera en REM. La línea 3 lleva la fecha 1984年6月21日 escrita con los
caracteres gráficos 01h+48h (年), 01h+41h (月) y 01h+47h (日) del juego japonés.""",
65535:"""Línea 65535 colocada entre la 5 y la 7. La línea 7 le cambia el número a 6 con POKE
(&H8074 es la dirección de su número de línea) y al acabar (207 y 11000) se lo devuelve a
65535. Mientras el programa está parado aparece una línea 65535 que no se puede editar
(el máximo que acepta el editor es 65529). Es una pequeña protección contra curiosos.""",
10:"SCREEN 2 con sprites de 16x16, 1000 bytes para cadenas, colores y origen del logotipo.",
11:"Se anulan CTRL+STOP (la rutina 10000 es un RETURN) y los errores (11000 acaba sin aviso).",
15:"Dibuja el logotipo y el castillo de la portada con los DATA de 320-1630 (rutina 220).",
20:"Música de la portada: PLAY a tres voces.",
37:"Salta a 60. Las líneas 40 y 50 no se ejecutan nunca: eran un segundo dibujo del logotipo\n(desplazado 8 píxeles hacia arriba) y un relleno con PAINT, que se quedaron sin usar.",
60:"Créditos y «HIT ANY KEY». Programa: Kazuhiko Ogawa (小川和彦); producción: Arrow Soft;\ndistribuidor: Micro Cabin.",
68:"Fantasma pequeño dibujado con DRAW junto al castillo.",
70:"Define los 18 sprites del juego (objetos y su color) a partir de los DATA 72-89, en\nhexadecimal. El sprite 19 queda vacío y sirve para «borrar» objetos.",
100:"Espera una tecla y muestra las instrucciones (texto japonés en hiragana/katakana).",
170:"Truco de autocarga: la tecla F1 se programa con CHR$(5) + RETURN + CLOAD\"M\"+CHR$(254) +\nRETURN + RUN + RETURN. El programa lee el primer carácter (CHR$(5)) con INKEY$, redefine\nF1, devuelve la línea 6 a 65535 y hace END. El resto de la cadena sigue en el búfer del\nteclado y el intérprete lo ejecuta como si lo tecleara el jugador: carga y arranca el juego.\nEl nombre del juego es «M» + CHR$(254), que no se puede teclear a mano en un MSX japonés.",
220:"Rutina de dibujo vectorial: lee pares X,Y; 0,0 separa trazos y 999,999 termina.\nLa parte 290-310 rellena con PAINT (solo la usaban las líneas 40-50, que no se ejecutan).",
320:"DATA del logotipo «ミステリーハウス II» y del castillo (hasta 1630).",
10000:"CTRL+STOP desactivado.",
11000:"Cualquier error: devuelve la línea 65535 y termina sin mensaje.",
}

JUEGO={
9:"""JUEGO «M»+CHR$(254) (26.648 bytes de BASIC tokenizado). Necesita un MSX de 32 KB sin
disquetera activa (al arrancar hay que pulsar SHIFT si tiene disco, de ahí la etiqueta
[SHIFT] de TOSEC): al final de la partida solo quedan unos 1.200 bytes libres.""",
12:"Pantalla de texto que pide pulsar una tecla antes de leer los datos de la cinta.",
20:"Línea vacía (un apóstrofo) que separa la parte de arranque.",
65535:"""Otra vez la línea 65535 fuera de sitio: se renumera como 21 con POKE &H80CC/&H80CD y
vuelve a 65535 al salir (60030). Inicializa: CLEAR 400, DEFINT A-Z (todas las variables
son enteras), STOP anulado y ON ERROR GOTO 60010 (RESUME NEXT: ¡todos los errores se
ignoran en silencio!).""",
22:"""R$(X,Y,Z): las 64 casillas posibles de la casa (X 0-3 oeste-este, Y 0-3 norte-sur,
Z 0-3 sótano-segundo piso). A$(0-3)/B$(0-3): lo que hay en las paredes N, E, O y S de la
habitación actual (2 letras, B$ si hay un segundo objeto). C$(1-2): lo que se lleva.""",
23:"""Carga 4 ficheros ASCII «DAT» de la cinta: el mapa (24) y el estado inicial (30-36).
Es el mismo formato que usa GRABAR PARTIDA (20000), así que una partida grabada se carga
igual que la partida nueva: basta con poner la cinta con la partida en su sitio.
Cada casilla es una cadena «N..E..W..S..N» con el código de cada pared.""",
50:"Pantalla de juego: ventana de dibujo (22,0)-(200,150), brújula y caja «もちもの» (objetos).",
92:"Primer dibujo y salto al bucle principal.",
100:"BUCLE PRINCIPAL. 100: pitido. 105: pide el verbo («どうする ?») con la rutina 7500.",
220:"""Si el verbo es una dirección (N, S, E, W, U, D) se mueve o se gira: 400 cambia X,Y,Z si
la pared tiene paso abierto (D1=1), 1400 cambia la orientación I (0=N,1=E,2=O,3=S) y 1600
dibuja la pared que se mira. Pulsar una dirección distinta de la actual solo gira; pulsarla
otra vez avanza si la pared lo permite.""",
240:"Pide el nombre («なにを ?») y pasa a las acciones (2000).",
360:"Al moverse, borra los sprites de objetos que estuvieran a la vista.",
400:"""Movimiento. D1=1 indica que la pared actual se puede atravesar (puerta abierta, pasillo,
hueco...). U/D necesitan escalera (LD=1 y L1=1) o el agujero del jardín (GR=1).
455: con la puerta de salida abierta (D2=1), ir al E termina la partida (30000).
522: entrar en (0,2,2) es caer desde el primer piso (muerte). 523: en el sótano a oscuras,
moverse hacia cualquier lado que no sea el de la escalera es chocar con un mueble (muerte).""",
1000:"Redibuja los sprites del inventario (YA-YD primer objeto, ZA-ZD segundo).",
1400:"""Giro: I = nueva orientación. 1435/1436: si la pared es «XX» (nada) no se puede girar
hacia ella y suena «そちらにはいけないんだよ». 1440-1470: brújula. 1500: separa la cadena
R$(X,Y,Z) en las cuatro paredes con INSTR (busca las letras N, E, W, S).""",
1600:"""Dibujo de la pared que se mira según su código (A$(I) y B$(I)). Algunas paredes hacen
algo más: Z1 jardín (martillo y agujero), Z4/Z5 habitación y baño, OB el fantasma (fin de
la partida), J1-J4 pasillos, XB la entrada, y los pasos automáticos de 1605, 1615, 1616
y 1625 (cuartos de paso que te sacan solos). 1660 nunca se ejecuta (1435 ya trata «XX»).""",
1680:"Sótano sin luz: pantalla negra.",
1699:"Dibujo genérico: suelo, techo y paredes (8000) y encima cada objeto.",
2000:"""ACCIONES. Una línea por combinación verbo + nombre + pared que se mira + variables.
Se usan productos de comparaciones como Y lógico: (DO$="OPEN")*(NA$="DOOR")... vale -1
o 1 si todo se cumple (el signo da igual para IF). Si ninguna línea se cumple se llega a
3999 («だめです !!!»). 2000-2180: OPEN (abrir) y SAVE GAME.""",
2310:"2310-2510: SEARCH (registrar). Los objetos aparecen como sprites (rutinas 8660-8790).",
2491:"USE TOILET: «ああ-- すっきり した» (¡qué alivio!). Solo de adorno.",
2510:"SEARCH MSX: «32Kの MSX です» (es un MSX de 32K).",
2705:"2705-2890: TAKE (coger), READ MEMO y READ/LOOK BOOK. Máximo 2 objetos (MO).",
2770:"Error del original: CO=15 en lugar de COL=15 (el tenedor toma el color del objeto anterior).",
2910:"MOVE PICTURE / MOVE RACK: cuadros y armario que tapan pasos.",
3010:"3010-3120: USE (cuchillo en la ventana, llaves en cajas y puerta, martillo, pala) y\nSET/INPUT/RUN con el cartucho y el MSX.",
3110:"RUN MSX con el cartucho puesto: «NORTHの かべを こわせ !!!» (rompe la pared norte): es la\núnica pista de que el martillo sirve en la sala del MSX.",
3120:"RUN MSX sin cartucho: «MSXは COMPUTERの だいめいしです» (MSX es el pronombre de los ordenadores).",
3205:"""3205-3226: CAST (tirar). El objeto vuelve a su escondite original (se ponen a 0 sus
variables de «visto» UA, UB...), así que se puede recoger otra vez más tarde.
3216 y 3224 usan GOSUB en lugar de GOTO (errores del original, sin efecto visible).
3224: BO no se pone nunca a 1: el libro no se puede coger.""",
3310:"DIG GROUND (cavar) en el jardín con la pala: agujero hacia el sótano.",
3360:"LIGHT CANDLE: solo funciona en el sótano, mirando a la escalera y con vela y cerillas.",
3380:"ADJUST CLOCK (si se ha leído la nota) y ADJUST SAFE (combinación de la caja del sótano).",
3400:"PUT LADDER en el agujero del techo: la escalera se queda puesta para siempre (LD sigue a 1).",
3999:"Mensaje de error genérico.",
7100:"Entradas numéricas: hora del reloj (7100), estante y libro (7200), combinación (7400).",
7330:"Libro 3 del estante 2 con la pista del papel: «R-3 L-3» (derecha 3, izquierda 3).",
7500:"""Lectura de teclado propia, carácter a carácter con INKEY$ (no usa INPUT). Pasa las
minúsculas a mayúsculas (7700/7960) y solo admite A-Z, o 0-9 en las preguntas numéricas.
Un carácter no válido salta a 3999 desde dentro de dos GOSUB (la pila se limpia sola
porque 105 vuelve a empezar, y los errores de pila se ignoran).""",
7600:"Preguntas: verbo, nombre, hora, estante, libro, derecha e izquierda.",
7800:"Rutinas que borran zonas de texto con LINE ... BF en el color de fondo (4).",
8000:"""8000-8650: dibujos de paredes y objetos con LINE, CIRCLE, PAINT y DRAW (puertas,
armarios, chimeneas, cajas, nevera, aparador, reloj (8190, la aguja con SIN/COS),
ventanas, mesa, cuadros con ♥ y ♠, librería, escalera, MSX con su logotipo, jardín con
árbol, habitación, baño, pasillos...).""",
8660:"8660-8810: sprites de los objetos encontrados y borrado de sprites.",
8910:"Pared sin paso: «そちらには いけないんだよ !!!».",
9100:"Cara del fantasma (OB): fin de la partida.",
9200:"Quitar un objeto del inventario (tirar o poner).",
9900:"Añadir un objeto al inventario: sprite en la caja de la derecha.",
20000:"SAVE GAME: graba los 4 ficheros DAT en cinta y pregunta si se sigue jugando.",
29000:"Muertes: caída desde el primer piso (29010) o golpe en el sótano a oscuras (29020).",
29100:"Sonido de muerte con SOUND directo al PSG.",
30000:"FINAL: «おめでとうございます», dibujo del fantasma y música.",
30050:"Bucle infinito: el final no vuelve al juego.",
40000:"Tras morir: espera una tecla y RUN (vuelve a cargar los DAT de la cinta).",
60000:"STOP anulado; 60010 RESUME NEXT; 60030 devuelve la línea 65535.",
}

def genera(fich,com,titulo):
    out=['# '+titulo,'']
    out.append('Listado del original japonés (versión [SHIFT] de TOSEC, idéntica a la TSX [!]) con el texto')
    out.append('japonés pasado a kana Unicode para leerlo. Los comentarios van en líneas que empiezan por «;».')
    out.append('Detokenizado con tools/msxbas.py; tools/tok.py lo vuelve a tokenizar idéntico byte a byte.')
    out.append('© 1984 Micro Cabin / Arrow Soft (programa de Kazuhiko Ogawa). Solo para estudio.')
    out.append('');out.append('```')
    for l in open(fich).read().split('\n'):
        if not l: continue
        n=int(l.split(' ')[0])
        if n in com:
            out.append('')
            for c in com[n].split('\n'): out.append('; '+c)
        out.append(leg2(l))
    out.append('```')
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    # Uso: python3 tools/comenta.py orig.cas [carpeta_salida]
    from split import blocks
    from msxbas import detok
    b=blocks(open(sys.argv[1],'rb').read()); sal=sys.argv[2] if len(sys.argv)>2 else 'out'
    os.makedirs(sal,exist_ok=True)
    for k,com,f,t in ((1,CARGADOR,'LISTADO_CARGADOR_COMENTADO.md','Mystery House II (MSX) – cargador comentado'),
                      (3,JUEGO,'LISTADO_JUEGO_COMENTADO.md','Mystery House II (MSX) – programa del juego comentado')):
        l,_=detok(b[k])
        open(os.path.join(sal,'tmp.txt'),'w').write('\n'.join('%d %s'%(n,x) for n,x,p in l)+'\n')
        open(os.path.join(sal,f),'w').write(genera(os.path.join(sal,'tmp.txt'),com,t))
    os.remove(os.path.join(sal,'tmp.txt')); print('ok', sal)
