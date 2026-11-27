# Mystery House II (MSX, 1984) – análisis técnico

**Mystery House II** (ミステリーハウス II) es una aventura gráfica en primera persona para MSX
de 32 KB, programada por **Kazuhiko Ogawa** (小川和彦), producida por **Arrow Soft** y
distribuida por **Micro Cabin** en 1984 (fecha en el listado: 21 de junio de 1984). Sigue la idea
de la serie Mystery House de Micro Cabin (una casa y un diamante escondido), pero con una
casa en 3D vista desde dentro y órdenes en inglés.
Todo el juego está escrito en **MSX-BASIC**; no hay ni un byte de código máquina.

## 1. La cinta

| Bloque | Tipo | Nombre | Contenido |
|---|---|---|---|
| 1 | BASIC (CLOAD) | `MYS*2` | Cargador: portada, música, sprites, créditos e instrucciones (10.916 bytes) |
| 2 | BASIC (CLOAD) | `M`+CHR$(254) | El juego (26.648 bytes) |
| 3-6 | ASCII (OPEN "CAS:") | `DAT` ×4 | Mapa de la casa y estado inicial de la partida |

Versiones conocidas:

| Fichero | SHA1 | Notas |
|---|---|---|
| `[TSX]` …`[CLOAD + RUN][v0.8.2b].tsx` | e8585593… | Volcado de referencia [!] |
| `[SHIFT]` …`(Japanese MSX)(JP)(en-jp)[SHIFT][CLOAD].cas` | 14117c41… | Mismos bloques que la TSX, byte a byte |
| `[ALT]` …`(JP)(en-jp)[a][Shift][JapMSX][CLOAD].cas` | 62c3e93d… | **Arreglo inglés de aficionado** (solo el cargador y la pantalla de carga: los créditos, las instrucciones y «The game will load now»). El juego sigue en japonés |
| `[ALT]` …`[bsittler][CLOAD].cas` | 0a484f6f… | Mismos programas; los ficheros DAT se volvieron a grabar con otro espaciado (14 columnas en vez de 17) y con menos bloques. El contenido es el mismo |

Se ha trabajado sobre la versión [SHIFT] de TOSEC (igual que la TSX). La etiqueta [SHIFT] de TOSEC indica que hay que
arrancar pulsando SHIFT en un MSX con disquetera, para que el disco no se coma la memoria.

## 2. Arranque y protecciones

* **Autocarga con F1.** El cargador programa F1 con `CHR$(5)+CHR$(13)+"CLOAD"+CHR$(34)+"M"+CHR$(254)+CHR$(13)+"RUN"+CHR$(13)`.
  Cuando el jugador pulsa F1, el programa lee solo el primer carácter, redefine la tecla y
  hace END: el resto de la cadena sigue en el búfer del teclado y el intérprete lo «teclea»
  solo. El nombre del juego lleva CHR$(254), que no se puede escribir a mano.
* **Línea 65535 fuera de orden.** En los dos programas hay una línea 65535 metida entre
  otras (después de la 5 en el cargador, después de la 20 en el juego). Al empezar, un POKE
  le cambia el número (a 6 o a 21) y al terminar se lo devuelve. Si se para el programa y se
  hace LIST, aparece una línea 65535 que no se puede editar ni borrar (el editor solo admite
  hasta 65529).
* **STOP y errores anulados.** `ON STOP GOSUB` a un RETURN y `ON ERROR GOTO` a RESUME NEXT
  (juego) o a END (cargador). En el juego **cualquier error se ignora en silencio**, incluido
  quedarse sin memoria: hay que vigilar la memoria libre al modificarlo.

## 3. Memoria

El juego ocupa 26.648 bytes. Con `CLEAR 400` y las variables de una partida avanzada quedan
unos **1.200 bytes libres** en un MSX sin disco (medido en openMSX al final de la partida:
STREND=EB2Bh, STKTOP=EFD8h). Por eso necesita SHIFT al arrancar en máquinas con disquetera.

## 4. Formato del mapa (fichero DAT 1)

64 cadenas leídas en `R$(X,Y,Z)` (X oeste→este 0-3, Y norte→sur 0-3, Z sótano→segundo piso
0-3). Solo 22 casillas existen. Cada una es `N<pared>E<pared>W<pared>S<pared>N`, y cada pared
son 2 letras (o 4 si hay dos cosas: `XBD1`, `D1I2`, `M2T1`, `D1L2`). La rutina 1500 la corta
con INSTR buscando las letras N, E, W y S.

| Código | Significado | Código | Significado |
|---|---|---|---|
| XX | nada (no se puede girar) | XZ | paso automático |
| XB | vista de la entrada | D1 | puerta normal |
| D2 | puerta de salida (llave blanca + diamante) | D3 | puerta rota |
| M1/M2 | ventana | M3 | ventana que se corta con el cuchillo |
| J1-J4 | pasillo (se pasa sin abrir) | P1/P2 | cuadro (P2 se mueve) |
| R1-R4 | armario (R3 se mueve) | F1-F3 | chimenea (con armario al lado) |
| B1-B3 | caja fuerte | T1 | mesa | I1/I2 | silla |
| K1 | pared | K2/K4 | agujero en la pared | K3 | hueco de vuelta |
| K5 | pared que se rompe con el martillo | L1 | agujero en el techo | L2 | agujero en el suelo |
| L3 | escalera del sótano | Z1 | jardín | Z4 | habitación | Z5 | baño |
| C1 | reloj | A1 | ordenador MSX | H1 | librería | G1 | cocina y nevera |
| Y1 | aparador | OB | el fantasma (muerte) | | |

Los ficheros DAT 2-4 guardan el estado: posición X,Y,Z,I, objetos (E1-E4 llaves, SC pala,
MA cerillas, LD escalera, CA cartucho, DA diamante, DI plato, HM martillo, CU vaso, CN vela,
FO tenedor, NI cuchillo, TA tabaco), inventario (MO, sprites YA-YD/ZA-ZD, C$(1-2)) y
banderas (L1 escalera puesta, QE ventana cortada, EN cartucho puesto, GR agujero cavado,
M5-M8, UH pared rota, XH hora del reloj, S1-S5 cajas abiertas, LI vela encendida, TP pista
del papel y del libro). **GRABAR PARTIDA escribe exactamente estos cuatro ficheros**, así
que una partida grabada se carga como la partida nueva: basta con poner esa cinta cuando el
juego pide los datos.

## 5. El motor

* **Orientación y movimiento.** I es la orientación (0 N, 1 E, 2 O, 3 S). Una dirección
  distinta de la actual solo gira y dibuja la pared; repetirla avanza si esa pared tiene
  paso (D1=1). Las puertas hay que abrirlas cada vez que se miran (el estado no se guarda),
  y los armarios se cierran al moverse (R1=0).
* **Analizador.** Dos preguntas: verbo («どうする ?») y nombre («なにを ?»). Las acciones
  son ~150 líneas `IF (DO$="...")*(NA$="...")*(A$(I)="..")*(condiciones) THEN ...`: el
  producto de comparaciones hace de Y lógico. Lo que no encaja da «だめです !!!».
* **Pantalla.** SCREEN 2 escrito con `OPEN "GRP:"` y PRINT#1. Todo se dibuja con LINE,
  CIRCLE, PAINT y DRAW cada vez que se gira (por eso es lento). Los objetos sueltos y el
  inventario son sprites de 16×16 definidos en el cargador.
* **Inventario.** Máximo 2 objetos. Tirar un objeto (CAST) lo devuelve a su escondite
  original. PONER la escalera la saca del inventario pero deja LD=1: la escalera queda
  puesta para siempre y desde entonces se puede subir y bajar por cualquier agujero.
* **Muertes.** El fantasma (pasar por el cuadro del oeste en la planta baja), caer por la
  puerta oeste del dormitorio del primer piso y moverse a oscuras en el sótano.

## 6. Verbos y nombres del original

Verbos: OPEN, SEARCH, TAKE, READ, LOOK, MOVE, USE, SET, INPUT, PUT, RUN, LIGHT, CAST, DIG,
ADJUST, SAVE; direcciones N, S, E, W, U, D.
Nombres: DOOR, RACK, SAFE, REFRIGERATOR, CABINET, GAME, TABLE, FIREPLACE, CHAIR, TOILET,
KITCHEN, MSX, CANDLE, LADDER, MEMO, CARTRIDGE, GREENKEY, REDKEY, PINKKEY, WHITEKEY, KNIFE,
FORK, DISH, CUP, HAMMER, MATCH, TABACCO (sic), PAPER, SCOOP, BOOK, DIAMOND, PICTURE, GROUND,
CLOCK/TIME.

## 7. Errores del original

* 2770: `CO=15` en lugar de `COL=15`: el tenedor sale del color del último objeto cogido.
* 2386: borra FZ$ dos veces y nunca FX$ (el «DISH» de un registro anterior puede repetirse).
* 3216 y 3224: `GOSUB9200` en lugar de `GOTO9200` (deja una dirección en la pila).
* 3224: el libro no se puede coger nunca (BO no se pone a 1 en ningún sitio).
* 1660: línea inalcanzable (la 1435 ya trata las paredes «XX»).
* Cargador, líneas 40-50: segundo dibujo del logotipo con relleno que nunca se ejecuta.
* El fallo de un carácter no válido salta a 3999 desde dentro de dos GOSUB sin volver.

## 8. La traducción

* **Cómo se monta.** `tools/build.py` lee los dos programas de la cinta original, los
  detokeniza, cambia las líneas necesarias y los vuelve a tokenizar. El resto de la cinta (los
  cuatro ficheros DAT) no cambia. El tokenizador da ida y vuelta idéntica byte a byte con los
  dos programas originales (`tools/comprueba.py`).
* **Letras con tilde.** El cargador baja HIMEM 768 bytes, copia allí los caracteres 20h-7Fh de
  la fuente de la BIOS y escribe encima los dibujos de á é í ó ú ñ ¿ ¡ « » (códigos 5Bh-60h y
  7Bh-7Eh, que el juego no usa). Luego apunta CGPNT (F91Fh-F921h) a esa copia, con el slot de la
  RAM de la página 3 calculado desde el puerto A8h, EXPTBL y FFFFh. Así se ven igual en un MSX
  japonés y en uno europeo. Al terminar la partida, el juego devuelve CGPNT a la BIOS.
* **Analizador.** Las ~150 comparaciones `DO$="OPEN"`, `NA$="DOOR"`… pasan a comparar códigos
  de una letra. Una rutina (7750) busca la palabra escrita con INSTR en tablas de sinónimos
  como `/ABRIR=a/BUSCAR=b/MIRAR=b…`. Las tablas son literales del programa y no gastan espacio
  de cadenas. Siguen valiendo las palabras inglesas del original. El juego traducido ocupa
  26.342 bytes, 314 menos que el original. Como la fuente en RAM se lleva 768 bytes, al final de
  la partida quedan unos 680 bytes libres (STREND EA2Fh, STKTOP ECD8h).
* **Textos.** Todos los mensajes caben en 28 columnas, en una sola línea (la línea y=190 de
  SCREEN 2 se corta). La brújula usa O en vez de W.
* **Arreglos.** El color del tenedor (2770) y el borrado de FX$ (2386).
* **Pruebas.** `tools/partida.py` juega la solución entera en openMSX y hace una captura tras
  cada orden, anotando la memoria libre. Se ha jugado entera en un Sony HB-20P, un Canon V-20
  (japonés) y un Sony HB-F900 (MSX2, con SHIFT).

## 9. Herramientas (tools/)

* `split.py`: separa los bloques de una cinta CAS. `tsx.py`: lee los bloques de una TSX.
* `msxbas.py`: detokenizador MSX-BASIC con escapes `{XX}`. `tok.py`: tokenizador.
  `comprueba.py`: ida y vuelta de los dos programas.
* `kana.py`: juego de caracteres japonés del MSX ↔ Unicode.
* `comenta.py`: genera los listados comentados del original a partir de tu cinta.
  `mapa.py`: dibuja el plano de la casa a partir de los ficheros DAT.
* `build.py`: construye la traducción desde la cinta original. `ips.py`: crea el parche.
* `solucion.py`: la solución en inglés y en castellano. `partida.py`: la juega entera en openMSX.
  `pdf_solucion.py`: hace el PDF de la solución con esas capturas.
