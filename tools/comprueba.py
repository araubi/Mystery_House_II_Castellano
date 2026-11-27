#!/usr/bin/env python3
"""Comprueba que el detokenizador y el tokenizador dan ida y vuelta idéntica con los dos
programas BASIC de una cinta. Uso: python3 tools/comprueba.py orig.cas"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tok import build, parse
from msxbas import detok
from split import blocks
b = blocks(open(sys.argv[1], 'rb').read())
for k, nom in ((1, 'cargador'), (3, 'juego')):
    l, _ = detok(b[k])
    p = build(parse('\n'.join('%d %s' % (n, t) for n, t, q in l) + '\n'))
    print(nom, len(p), 'bytes:', 'idéntico' if p == b[k][:len(p)] else 'DISTINTO')
