#!/usr/bin/env python3
# partida.py MAQUINA CAS DIR orig|es [shift]  -> juega la solución entera, captura tras cada orden
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import solucion
maq,cas,dirr,idi=sys.argv[1:5]; shift=len(sys.argv)>5
os.makedirs(dirr,exist_ok=True); dirr=os.path.abspath(dirr)
W=float(os.environ.get('ESPERA','7'))
L=['set throttle off','set save_settings_on_exit off','proc w {a} { return [expr {[peek $a] + 256*[peek [expr {$a+1}]]}] }']
if shift: L+=['keymatrixdown 6 0x01','after time 8 { keymatrixup 6 0x01 }']
L+=['after time 14 { type "cload\\r" }','after time 62 { type "run\\r" }','after time 97 { type " " }',
    'after time 108 { keymatrixdown 6 0x20 }','after time 109 { keymatrixup 6 0x20 }','after time 400 { type " " }',
    f'after time 515 {{ screenshot -raw {dirr}/000_inicio.png }}']
t=520.0;k=1
pass
trozos=solucion.es() if idi=='es' else solucion.orig()
mem=f'set f [open {dirr}/mem.txt a]; puts $f "[format %04X [w 0xF6C6]] [format %04X [w 0xF674]] [format %04X [w 0xF69B]] [format %04X [w 0xF672]] SP=[format %04X [reg sp]]"; close $f'
for ti,tr in enumerate(trozos):
    for c in tr:
        L.append(f'after time {t:.1f} {{ type "{c}\\r" }}'); t+=W
        L.append(f'after time {t:.1f} {{ set throttle on ; after realtime 0.4 {{ screenshot -raw {dirr}/{k:03d}_{c}.png ; {mem} ; set throttle off }} }}'); t+=0.6; k+=1
L.append(f'after time {t+25:.1f} {{ screenshot -raw {dirr}/999_final.png ; exit }}')
open(dirr+'/partida.tcl','w').write('\n'.join(L)+'\n')
subprocess.run(['openmsx','-machine',maq,'-cassetteplayer',cas,'-script',dirr+'/partida.tcl'],env=dict(os.environ,SDL_VIDEODRIVER='dummy',SDL_AUDIODRIVER='dummy'),capture_output=True,timeout=3000)
