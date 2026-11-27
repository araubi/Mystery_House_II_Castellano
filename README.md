# Mystery House II en castellano (MSX1)

Traducción al castellano de **Mystery House II** (ミステリーハウス II, Arrow Soft / Micro Cabin, 1984) para MSX1, en cinta. Es una aventura gráfica en primera persona: recorres por dentro una casa en 3D de cuatro plantas, pared a pared, y escribes órdenes para encontrar el diamante escondido y salir con él.

Se publica como **parche IPS** para la cinta (`.cas`). No se incluye ninguna cinta: necesitas tu propia copia del juego original.

![Título](images/titulo.png)

## Qué tiene la traducción

* **Todo el texto en castellano**: créditos, instrucciones, mensajes, muertes, final y la brújula (O en vez de W).
* **Tildes, ñ, ¿, ¡, « y » con dibujo propio.** El cargador copia la fuente de la BIOS a la RAM y añade sus propias letras, así que se ven igual en un MSX japonés que en uno europeo.
* **Órdenes en castellano, con sinónimos**: abrir, buscar/mirar/examinar, coger/tomar, leer, mover/empujar, usar, poner/meter, encender, dejar/tirar/soltar, cavar, ajustar/girar, grabar/guardar; y para moverse N, S, E, O (o norte, sur, este, oeste), subir y bajar. **Siguen valiendo las inglesas** del original.
* **Más pequeño que el original.** El analizador busca las palabras en tablas en vez de compararlas una a una, y el juego traducido ocupa 314 bytes menos. Hacía falta: el original deja muy poca memoria libre.
* **Dos fallos arreglados**: el color del tenedor y un mensaje que podía repetir un objeto ya visto.

| | |
|---|---|
| ![Instrucciones](images/instrucciones.png) | ![La nota](images/nota.png) |
| ![El diamante](images/diamante.png) | ![Final](images/final.png) |

## Descargas

En [`releases/`](releases/):

| Fichero | Qué es |
|---|---|
| `MysteryHouseII_ES_v1.0.ips` | Parche IPS. SHA-1 `2dc5ccb66f72c43237e434138770535b3e1da24e`. |

El parche **solo** vale para esta cinta:

| Cinta | Tamaño | SHA-1 |
|---|---|---|
| `Mystery House II (1984)(Micro Cabin)(Japanese MSX)(JP)(en-jp)[SHIFT][CLOAD].cas` (TOSEC) | 39.592 bytes | `14117c418f2a83d1a506a33c873e8cd252542da7` |
| Resultado tras aplicar el parche | 39.803 bytes | `15c311366ec52f41b4a35170561d34ff5ad2be9d` |

La cinta TSX de referencia lleva los mismos bloques; si solo tienes esa, pásala a CAS y comprueba el SHA-1.

Para aplicarlo sirve cualquier programa de parches IPS, como [Floating IPS](https://www.smwcentral.net/?p=section&a=details&id=11474) (`flips --apply MysteryHouseII_ES_v1.0.ips original.cas MysteryHouseII_ES.cas`) o Lunar IPS. Comprueba el SHA-1 de la cinta antes y después.

Se ha probado en openMSX con un Sony HB-20P (europeo), un Canon V-20 (japonés) y un Sony HB-F900 (MSX2), jugando la partida entera.

## Cómo se carga y se juega

`CLOAD` y `RUN`, como el original. En el título pulsa una tecla para ver las instrucciones y luego **F1**: el juego se carga solo y después pide los datos, que están a continuación en la misma cinta. En un MSX con disquetera arranca con **SHIFT** pulsado, porque el juego necesita casi toda la memoria.

El juego pregunta **Orden:** (el verbo) y **¿Qué?** (el nombre), sin tildes. Una dirección distinta de la que miras solo te hace girar; repetirla te hace avanzar. Solo se pueden llevar dos cosas. La [solución completa](docs/SOLUCION.md) lo explica todo, con mapa. También está en [PDF](docs/MysteryHouseII_solucion.pdf), con capturas de cada paso.

## Cómo se monta

Hace falta **Python 3** (y Pillow y reportlab para el mapa y el PDF). El repositorio no incluye nada de la cinta: el programa original se lee de **tu propia copia**.

```sh
# 1. Copia tu cinta como orig.cas junto a build.py (comprueba el SHA-1 de arriba)
# 2. Monta la cinta traducida
python3 build.py                      # escribe MysteryHouseII_ES.cas
# 3. Crea el parche: da el mismo que el de releases/
python3 tools/ips.py orig.cas MysteryHouseII_ES.cas MysteryHouseII_ES_v1.0.ips
# Otras cosas
python3 tools/comprueba.py orig.cas   # ida y vuelta del (de)tokenizador
python3 tools/comenta.py orig.cas out # listados comentados del original
python3 tools/mapa.py orig.cas out    # plano de la casa
```

## Qué hay en el repositorio

| Carpeta | Contenido |
|---|---|
| `build.py` | Monta la cinta traducida a partir de tu `orig.cas`. |
| `tools/` | `build.py` (todos los cambios: vocabulario, textos, letras y arreglos), detokenizador y tokenizador de MSX-BASIC, juego de caracteres japonés, lectura de CAS y TSX, parche IPS, listados comentados, mapa, la partida automática en openMSX y el PDF de la solución. |
| `docs/` | Solución (también en PDF), mapa, análisis técnico, curiosidades y lecciones. |
| `images/` | Capturas de la traducción. |
| `releases/` | El parche IPS. |

## Documentación

* [Solución completa](docs/SOLUCION.md), con el [mapa](docs/mapa.png) y la versión en [PDF](docs/MysteryHouseII_solucion.pdf).
* [Análisis técnico](docs/ANALISIS.md): la cinta y sus versiones, las protecciones, la memoria, el formato del mapa, el motor, los fallos del original y cómo está hecha la traducción.
* [Curiosidades](docs/CURIOSIDADES.md): la línea 65535 fantasma, el cargador que se teclea solo, el fantasma, el tabaco que no sirve para nada y otros detalles.
* [Lecciones](docs/LECCIONES.md): lo aprendido, útil para traducir otros juegos de MSX en BASIC.

Los listados completos del original comentados línea a línea no se publican, porque son el programa original. `tools/comenta.py` los genera a partir de tu cinta.

## Créditos

* **Mystery House II** (1984): programa de Kazuhiko Ogawa, producción de Arrow Soft, distribución de Micro Cabin.
* **Traducción al castellano** (2026): dirección y pruebas, araubi.
* Ingeniería inversa, traducción, código y documentación: desarrollado con Claude (Anthropic).
* Herramientas: openMSX.

## Licencia y avisos

* **Código y herramientas propios** (`build.py`, `tools/`): licencia MIT, ver [LICENSE](LICENSE).
* **Traducción, documentación y dibujos propios** (los textos en castellano de `tools/build.py`, los comentarios de `tools/comenta.py`, `docs/`, este README y los dibujos de las letras con tilde, ñ, ¿, ¡, « y »): CC BY-NC-SA 4.0, ver [LICENSE-CC](LICENSE-CC).
* **El juego original no está cubierto por estas licencias.** Mystery House II, su código, gráficos, música y textos son de Arrow Soft, Micro Cabin y sus autores. El parche contiene código BASIC del original, que sigue siendo suyo. Las capturas de `images/` y de la documentación muestran el juego y tampoco están cubiertas.
* Es un homenaje sin ánimo de lucro. No se incluye ninguna cinta, ni la original ni la traducida, ni el listado completo del juego. Si algún titular de derechos lo pide, se retirará.
