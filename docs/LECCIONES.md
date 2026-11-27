# Lecciones de Mystery House II (MSX-BASIC en cinta, 4-11-2026)

1. **Tildes en un juego BASIC sin código máquina.** El cargador baja HIMEM 768 bytes
   (CLEAR n,HIMEM-768), copia los códigos 20h-7Fh de la fuente de la BIOS (CGTABL en PEEK(4)/5)
   y escribe encima los glifos nuevos (5Bh á, 5Ch é, 5Dh í, 5Eh ó, 5Fh ú, 60h ñ, 7Bh ¿, 7Ch ¡,
   7Dh «, 7Eh »). Después pone CGPNT (F91Fh = slot de la RAM de la página 3, F920h-F921h =
   dirección - 256). El slot se saca con INP(&HA8), EXPTBL (FCC1h) y FFFFh. Se ve igual en MSX
   japonés y europeo. Al salir del juego hay que devolver CGPNT a la BIOS.
2. **Ahorrar memoria en el analizador.** En vez de comparar `DO$="OPEN"` en cada línea, una
   rutina busca la palabra en tablas `"/ABRIR=a/BUSCAR=b..."` (INSTR) y deja un código; las
   condiciones pasan a `(V=1)*(Q=5)`. Los literales de las tablas viven en el programa y no
   gastan espacio de cadenas. El juego traducido salió 314 bytes más pequeño que el original.
3. **ON ERROR → RESUME NEXT oculta la falta de memoria.** Medir STREND/STKTOP en cada orden
   de la partida entera (mem.txt) en lugar de fiarse de que no salga ningún error.
4. **Capturas de openMSX con throttle off salen atrasadas.** Hacer
   `set throttle on; after realtime 0.4 { screenshot ...; set throttle off }`.
5. **Tras loadstate se pierde la primera tecla**; en arranque limpio no. No meter teclas de
   relleno si se arranca desde cero.
6. **SCREEN 2 tiene 192 líneas**: un texto con PSET en y=190 sale cortado.
7. **pkill -f con un patrón** que también aparece en la propia orden mata la shell.
8. Solución en PDF: reportlab + DejaVu (+ IPAGothic para kana), una página por trozo de la
   solución con 6 capturas tomadas en la partida automática (tools/pdf_solucion.py).
