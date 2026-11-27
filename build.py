#!/usr/bin/env python3
"""Monta la cinta traducida de Mystery House II a partir de la cinta ORIGINAL (no incluida).
Uso: python3 build.py [orig.cas] [MysteryHouseII_ES.cas]
La cinta original debe ser la de SHA-1 14117c418f2a83d1a506a33c873e8cd252542da7.
También escribe junto a la cinta los listados de los dos programas traducidos."""
import sys, os, hashlib
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, 'tools'))
import build as B
a = sys.argv[1:] + ['orig.cas', 'MysteryHouseII_ES.cas'][len(sys.argv[1:]):]
sys.argv = [sys.argv[0], a[0], a[1]]
B.main()
print('Escrito', a[1], hashlib.sha1(open(a[1], 'rb').read()).hexdigest())
