# Mystery House II (MSX, 1984) – curiosidades

## Quién y cuándo
* La pantalla del título dice **Programa: Kazuhiko Ogawa, Producción: Arrow Soft,
  Distribuye: Micro Cabin**. Lo hizo Arrow Soft y Micro Cabin lo publicó dentro de su serie
  Mystery House.
* La fecha está escondida en un REM al principio del cargador: `1984年6月21日`. Los kanji
  年, 月 y 日 no existen en el teclado del MSX1. Se escriben con los códigos gráficos
  01h+48h, 01h+41h y 01h+47h, que en un MSX japonés salen como esos tres kanji.
* El final se despide con **«WE MAKE ADVENTURE SPIRIT !!»** y «MICRO CABIN & ARROW SOFT».

## Trucos de la cinta
* **El cargador se teclea solo.** Al pulsar F1 el BASIC mete en el búfer del teclado
  `CHR$(5)+RETURN+CLOAD"M"+CHR$(254)+RETURN+RUN+RETURN`. El programa lee solo el primer
  carácter y hace END, y el intérprete «escribe» el resto como si lo tecleara el jugador.
* **El nombre del juego no se puede escribir**: lleva el carácter 254, que no está en el
  teclado. Solo se carga con el truco de F1 o con un CLOAD sin nombre.
* **La línea 65535 fantasma.** Los dos programas llevan una línea 65535 metida en medio
  (después de la 5 en el cargador y de la 20 en el juego). Al arrancar, un POKE la renumera
  a 6 o a 21, y al terminar un POKE la deja otra vez en 65535. Si alguien para el programa
  y hace LIST, ve una línea 65535 en un sitio absurdo, y el editor del MSX no admite
  números por encima de 65529: no se puede ni corregir ni borrar.
* **Nada se puede parar.** CTRL+STOP salta a un RETURN, y cualquier error del juego va a
  RESUME NEXT, así que se ignora sin decir nada. Hasta quedarse sin memoria.
* **[SHIFT].** El juego deja unos 1.200 bytes libres en un MSX sin disco. En un MSX con
  disquetera el disco se reserva varios KB y el juego deja de funcionar a mitad de partida
  (pero sin dar error, por lo anterior). Por eso TOSEC le pone la etiqueta [SHIFT]: hay que
  arrancar con SHIFT pulsado.
* **Grabar partida = grabar el mapa.** GRABAR PARTIDA escribe los mismos cuatro ficheros
  DAT que vienen en la cinta original. Una partida grabada se carga exactamente igual que
  la partida nueva, y sirve como «mapa» de cualquier otra cinta.

## El juego
* **El fantasma.** En la planta baja hay un cuadro en la pared oeste de una sala. Si se
  atraviesa: «¡Te ha maldecido un fantasma!» y fin. No hay ningún aviso.
* **Caer del primer piso.** La puerta oeste del dormitorio del primer piso da al vacío.
* **El sótano a oscuras.** Moverse sin la vela encendida en el sótano mata con el mensaje
  «Te has dado con la cabeza contra un armario y has muerto» (あなたは RACKに あたまを
  ぶつけて しにました), debajo de una cruz roja. En la traducción: «Golpe mortal contra un
  mueble.».
* **El tabaco (TABACCO, sic) no sirve para nada.** Está en el armario de la habitación,
  se puede coger y tirar, y ocupa uno de los dos huecos del inventario. Es un objeto
  trampa.
* **Tirar devuelve a su sitio.** CAST (DEJAR) no deja el objeto en el suelo: lo devuelve a
  su escondite original. Así nunca se pierde un objeto, pero hay que volver a por él.
* **La escalera infinita.** PONER ESCALERA la saca del inventario y pone LD=1 para
  siempre: desde ese momento se puede subir y bajar por cualquier agujero de la casa sin
  volver a llevarla.
* **Las puertas no se quedan abiertas.** Hay que abrir cada puerta cada vez que se pasa,
  y los armarios se cierran solos al moverse.
* **El ordenador de la casa es un MSX.** EXAMINAR el MSX contesta «Es un MSX de 32 KB»; y
  RUN MSX, «El MSX es el nombre de un ordenador» (MSXは COMPUTERの だいめいし です).
* **El váter.** USE TOILET: «ああ-- すっきり した» (¡Ah, qué alivio!). Sin más efecto.
* **El reloj.** Al poner el reloj en hora (ADJUST CLOCK 3) contesta «OK! OK! あいたよ--»
  (¡Vale, vale, ya se abre!) y se abre un hueco detrás.
* **Todo es BASIC y todo se dibuja.** No hay ni un byte de código máquina. Cada pared se
  dibuja con LINE, CIRCLE, PAINT y DRAW cada vez que el jugador gira, por eso tarda un
  segundo largo en cada movimiento.

## Fallos del original
* Línea 2770: `CO=15` en vez de `COL=15`: el tenedor sale del color del último objeto.
* Línea 2386: borra FZ$ dos veces y nunca FX$.
* Líneas 3216 y 3224: GOSUB en vez de GOTO; cada vez deja una dirección en la pila.
* El libro no se puede coger nunca: la variable BO no se pone a 1 en ningún sitio (no hace
  falta para terminar: el libro se lee en la librería).
* Un carácter no válido en la hora o la combinación salta a 3999 desde dentro de dos
  GOSUB sin volver de ellos.
* Código muerto: la línea 1660 del juego y el segundo dibujo del logotipo del cargador
  (líneas 40-50).

## Versiones
* La cinta de referencia (TSX [!]) y la CAS [SHIFT] de TOSEC son idénticas byte a byte.
* La CAS [a] es un **arreglo inglés de aficionado** que solo traduce el cargador (créditos,
  instrucciones y «The game will load now»). El juego sigue en japonés.
* La CAS [bsittler] tiene los mismos programas, pero los ficheros DAT se grabaron otra vez
  con otro espaciado (14 columnas en vez de 17) y en menos bloques.
