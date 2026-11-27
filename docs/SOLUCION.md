# Mystery House II – solución

Solución completa de la traducción al castellano. También está en [PDF](MysteryHouseII_solucion.pdf), con capturas de cada paso, y hay un [mapa](mapa.png) de la casa.

Cada orden se escribe en dos pasos: el verbo en «Orden:» y el nombre en «¿Qué?». Las direcciones (N, S, E, O, SUBIR, BAJAR) se escriben solas en «Orden:». Una dirección distinta de la que miras solo te hace girar; repetirla te hace avanzar. Las puertas hay que abrirlas cada vez. Solo se pueden llevar dos cosas, y lo que se deja vuelve a su escondite.

**Peligros:** el cuadro del oeste de la sala del cuadro (planta baja) esconde un fantasma; la puerta del oeste del dormitorio (primer piso) da al vacío; en el sótano hay que encender la vela antes de dar un paso.

![Mapa](mapa.png)

## 1. La escalera

Abre la puerta de la entrada y pasa al vestíbulo. Por la puerta oeste se va al comedor, y por la del norte de este, a la sala del cuadro. Al este está la sala de la chimenea: en su armario del sur está la escalera.

```
ABRIR PUERTA · N · O · ABRIR PUERTA · O · N · ABRIR PUERTA · N · E · E · S · ABRIR ARMARIO · BUSCAR ARMARIO · COGER ESCALERA
```

Original en inglés: `OPEN DOOR N W OPEN DOOR W N OPEN DOOR N E E S OPEN RACK SEARCH RACK TAKE LADDER`

## 2. El cuarto oculto y el agujero del techo

En la sala de la chimenea, al registrar la chimenea aparece una puerta que lleva a un cuarto oculto. En la silla hay una nota, pero todavía no se puede leer. Vuelve al comedor (en su mesa se ve una llave verde, que no hace falta) y pasa al vestíbulo. Pon la escalera bajo el agujero del techo. Desde ahora la escalera se queda puesta para siempre.

```
E · BUSCAR CHIMENEA · ABRIR PUERTA · E · S · BUSCAR SILLA · O · O · O · O · S · ABRIR PUERTA · S · BUSCAR MESA · E · ABRIR PUERTA · E · N · PONER ESCALERA
```

Original en inglés: `E SEARCH FIREPLACE OPEN DOOR E S SEARCH CHAIR W W W W S OPEN DOOR S SEARCH TABLE E OPEN DOOR E N PUT LADDER`

## 3. El vaso y el cuchillo

Al este del vestíbulo está la cocina. En la nevera hay un vaso y en el aparador un cuchillo. Coge los dos y vuelve a la sala del cuadro. **Cuidado:** no pases nunca por el cuadro del oeste de esa sala; detrás hay un fantasma que acaba la partida.

```
E · ABRIR PUERTA · E · S · ABRIR NEVERA · BUSCAR NEVERA · COGER VASO · N · ABRIR APARADOR · BUSCAR APARADOR · COGER CUCHILLO · O · ABRIR PUERTA · O · O · ABRIR PUERTA · O · N · ABRIR PUERTA · N
```

Original en inglés: `E OPEN DOOR E S OPEN REFRIGERATOR SEARCH REFRIGERATOR TAKE CUP N OPEN CABINET SEARCH CABINET TAKE KNIFE W OPEN DOOR W W OPEN DOOR W N OPEN DOOR N`

## 4. La nota y el martillo

Con el vaso en la mano, la nota del cuarto oculto ya se puede leer: «A las 3 se abre la puerta». En el comedor, corta la ventana del oeste con el cuchillo y sal junto al jardín. Deja el vaso (vuelve a la nevera) y coge el martillo.

```
E · E · BUSCAR CHIMENEA · ABRIR PUERTA · E · S · LEER NOTA · O · O · O · O · S · ABRIR PUERTA · S · O · USAR CUCHILLO · O · DEJAR VASO · COGER MARTILLO
```

Original en inglés: `E E SEARCH FIREPLACE OPEN DOOR E S READ MEMO W W W W S OPEN DOOR S W USE KNIFE W CAST CUP TAKE HAMMER`

## 5. La llave roja

Sube por la escalera desde el vestíbulo al primer piso. En el dormitorio del oeste hay un armario con la llave roja (deja antes el cuchillo, porque solo se pueden llevar dos cosas). Mueve el cuadro del norte y pasa a la salita. **No salgas nunca por el oeste del dormitorio:** se cae al jardín.

```
E · E · ABRIR PUERTA · E · N · SUBIR · O · ABRIR PUERTA · O · S · ABRIR ARMARIO · BUSCAR ARMARIO · DEJAR CUCHILLO · COGER ROJA · N · MOVER CUADRO · N · E · BUSCAR CHIMENEA
```

Original en inglés: `E E OPEN DOOR E N U W OPEN DOOR W S OPEN RACK SEARCH RACK CAST KNIFE TAKE REDKEY N MOVE PICTURE N E SEARCH FIREPLACE`

## 6. La llave rosa, el reloj y la pared

En la chimenea de la salita hay una caja fuerte que se abre con la llave roja: dentro está la llave rosa. En el distribuidor pon el reloj a las 3 (AJUSTAR RELOJ y, cuando pregunta la hora, 3): se abre un hueco. Detrás hay un agujero en el techo que sube al segundo piso. En el pasillo alto mueve el armario del oeste y pasa a la sala del MSX. Rompe la pared del norte con el martillo.

```
USAR ROJA · ABRIR CAJA · BUSCAR CAJA · DEJAR ROJA · COGER ROSA · S · S · E · ABRIR PUERTA · E · AJUSTAR RELOJ 3 · E · N · SUBIR · O · ABRIR PUERTA · O · MOVER ARMARIO · O · N · USAR MARTILLO · N
```

Original en inglés: `USE REDKEY OPEN SAFE SEARCH SAFE CAST REDKEY TAKE PINKKEY S S E OPEN DOOR E ADJUST CLOCK 3 E N U W OPEN DOOR W MOVE RACK W N USE HAMMER N`

## 7. La pala y el papel

En la cámara secreta hay otra caja: se abre con la llave rosa y dentro está la llave blanca, pero aún no se puede coger (llevas el martillo y la llave rosa). Ve al desván, deja las dos cosas en el armario y coge la pala. Baja, entra en la habitación del primer piso y, en el baño, coge el papel: «Estante 2, libro 3».

```
USAR ROSA · ABRIR CAJA · S · S · E · E · E · ABRIR PUERTA · E · S · ABRIR ARMARIO · BUSCAR ARMARIO · DEJAR MARTILLO · DEJAR ROSA · COGER PALA · N · BAJAR · O · O · N · ABRIR PUERTA · N · ABRIR ARMARIO · BUSCAR ARMARIO · E · COGER PAPEL
```

Original en inglés: `USE PINKKEY OPEN SAFE S S E E E OPEN DOOR E S OPEN RACK SEARCH RACK CAST HAMMER CAST PINKKEY TAKE SCOOP N D W W N OPEN DOOR N OPEN RACK SEARCH RACK E TAKE PAPER`

## 8. El libro

Sube otra vez al segundo piso y ve a la biblioteca. LEER LIBRO pregunta el estante y el libro: 2 y 3. El libro da la combinación de la caja del sótano: D-3 I-3 (derecha 3, izquierda 3).

```
O · S · E · E · N · SUBIR · O · ABRIR PUERTA · O · N · N · E · ABRIR PUERTA · E · S · LEER LIBRO 2 3
```

Original en inglés: `W S E E N U W OPEN DOOR W N N E OPEN DOOR E S READ BOOK 2 3`

## 9. El agujero del jardín y la vela

Baja a la planta baja y ve al jardín. Cava el suelo con la pala: se abre un agujero que baja al sótano. En el armario de la chimenea de la planta baja está la vela; deja allí la pala.

```
O · ABRIR PUERTA · O · S · S · E · ABRIR PUERTA · E · N · BAJAR · O · O · N · BAJAR · O · ABRIR PUERTA · O · O · CAVAR SUELO · E · N · ABRIR PUERTA · N · E · E · ABRIR ARMARIO · BUSCAR ARMARIO · COGER VELA · DEJAR PALA
```

Original en inglés: `W OPEN DOOR W S S E OPEN DOOR E N D W W N D W OPEN DOOR W W DIG GROUND E N OPEN DOOR N E E OPEN RACK SEARCH RACK TAKE CANDLE CAST SCOOP`

## 10. Las cerillas y el sótano

Sube al primer piso: en el armario de la habitación están las cerillas (y un tabaco que no sirve para nada). Baja, ve al jardín y baja al sótano. Enciende la vela nada más llegar: moverse a oscuras en el sótano es mortal.

```
O · O · S · ABRIR PUERTA · S · E · ABRIR PUERTA · E · N · SUBIR · ABRIR PUERTA · N · ABRIR ARMARIO · BUSCAR ARMARIO · COGER CERILLAS · S · N · BAJAR · O · ABRIR PUERTA · O · O · BAJAR · ENCENDER VELA
```

Original en inglés: `W W S OPEN DOOR S E OPEN DOOR E N U OPEN DOOR N OPEN RACK SEARCH RACK TAKE MATCH S N D W OPEN DOOR W W D LIGHT CANDLE`

## 11. El diamante y la llave blanca

Al este del sótano está la caja fuerte. Ajústala a 3 y 3, ábrela y coge el diamante (deja antes las cerillas). Sube, deja la vela y vuelve a la cámara secreta del segundo piso a por la llave blanca.

```
E · AJUSTAR CAJA 3 3 · ABRIR CAJA · BUSCAR CAJA · DEJAR CERILLAS · COGER DIAMANTE · O · SUBIR · DEJAR VELA · E · ABRIR PUERTA · E · N · SUBIR · E · E · N · SUBIR · O · ABRIR PUERTA · O · MOVER ARMARIO · O · N · N · ABRIR CAJA · BUSCAR CAJA · COGER BLANCA
```

Original en inglés: `E ADJUST SAFE 3 3 OPEN SAFE SEARCH SAFE CAST MATCH TAKE DIAMOND W U CAST CANDLE E OPEN DOOR E N U E E N U W OPEN DOOR W MOVE RACK W N N OPEN SAFE SEARCH SAFE TAKE WHITEKEY`

## 12. La salida

Baja a la cocina. La puerta del este es la salida: se abre con la llave blanca y solo deja salir si llevas el diamante.

```
S · S · E · E · ABRIR PUERTA · E · N · BAJAR · O · O · N · BAJAR · E · ABRIR PUERTA · E · USAR BLANCA · ABRIR PUERTA · E
```

Original en inglés: `S S E E OPEN DOOR E N D W W N D E OPEN DOOR E USE WHITEKEY OPEN DOOR E`
