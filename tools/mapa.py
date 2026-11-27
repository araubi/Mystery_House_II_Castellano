# Dibuja el plano de la casa (4 plantas) a partir de R$(X,Y,Z) de la cinta
import sys
from PIL import Image,ImageDraw,ImageFont
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
# Uso: python3 tools/mapa.py orig.cas [carpeta_salida]
SAL=sys.argv[2] if len(sys.argv)>2 else 'out'; os.makedirs(SAL,exist_ok=True)
from split import blocks
b=blocks(open(sys.argv[1],'rb').read())
L=(b[5]+b[6]).split(b'\x1a')[0].decode().split('\r\n')
R={};k=0
for X in range(4):
  for Y in range(4):
    for Z in range(4):
      if L[k]: R[(X,Y,Z)]=L[k]
      k+=1
def lados(s):
    a=s.find('N');bb=s.find('E',3);c=s.find('W',6);d=s.find('S',8);e=s.find('N',8)
    return {'N':s[a+1:bb],'E':s[bb+1:c],'O':s[c+1:d],'S':s[d+1:e]}
NOM={'XX':'','XZ':'paso','XB':'','D1':'puerta','D2':'SALIDA','D3':'puerta rota','M1':'ventana','M2':'ventana','M3':'ventana*',
 'J1':'pasillo','J2':'pasillo','J3':'pasillo','J4':'pasillo','P1':'cuadro','P2':'cuadro*','R1':'armario (escalera)','R2':'armario (ll. roja)',
 'R3':'armario*','R4':'armario (pala)','F1':'chimenea* (vela)','F2':'chimenea (caja)','F3':'chimenea','B1':'caja (cartucho)','B2':'caja (ll. blanca)',
 'B3':'caja (DIAMANTE)','T1':'mesa (ll. verde)','I1':'silla (nota)','I2':'silla','K1':'pared','K2':'agujero','K3':'hueco','K4':'agujero','K5':'pared*',
 'L1':'techo (escalera)','L2':'suelo (bajar)','L3':'escalera','Z1':'jardín (martillo)','Z4':'armario (tabaco, cerillas)','Z5':'váter (papel)',
 'C1':'reloj*','A1':'MSX (cartucho)','H1':'libros','G1':'nevera (vaso)','Y1':'aparador (cubiertos)','OB':'¡FANTASMA!'}
CUARTO={(2,3,1):'Entrada',(2,2,1):'Vestíbulo',(3,2,1):'Cocina',(1,2,1):'Comedor',(1,1,1):'Sala del cuadro',(2,1,1):'Sala de la chimenea',
 (3,1,1):'Cuarto oculto',(0,2,1):'Junto al jardín',(0,1,1):'Cuarto del fantasma',(2,2,2):'Distribuidor',(1,2,2):'Dormitorio',
 (1,1,2):'Salita',(2,1,2):'Habitación',(3,1,2):'Baño',(3,2,2):'Tras el reloj',(3,2,3):'Desván',(2,2,3):'Pasillo alto',
 (2,1,3):'Sala vacía',(3,1,3):'Biblioteca',(1,2,3):'Sala del MSX',(1,1,3):'Cámara secreta',(0,2,0):'Sótano'}
PL={0:'Sótano',1:'Planta baja',2:'Primer piso',3:'Segundo piso'}
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
C=170;M=40
for Z in (1,2,3,0):
    im=Image.new('RGB',(4*C+2*M,3*C+2*M+40),'white');d=ImageDraw.Draw(im)
    d.text((M,8),PL[Z]+'  (N arriba)',font=ft,fill='black')
    for (X,Y,ZZ),s in R.items():
        if ZZ!=Z: continue
        x0=M+X*C;y0=M+30+(Y-1)*C
        d.rectangle((x0+6,y0+6,x0+C-6,y0+C-6),outline='black',width=2,fill='#f4f1e6' if (X,Y,Z)!=(0,1,1) else '#f6d0d0')
        nm=CUARTO.get((X,Y,Z),'')
        pal=nm.split(' ',1) if d.textlength(nm,font=fb)>C-50 else [nm]
        for i,p in enumerate(pal):
            w=d.textlength(p,font=fb); d.text((x0+C/2-w/2,y0+C/2-8*len(pal)+16*i),p,font=fb,fill='black')
        ls=lados(s)
        for lado,cod in ls.items():
            cods=[cod[i:i+2] for i in range(0,len(cod),2)]
            t=' + '.join(NOM.get(c,c) for c in cods if NOM.get(c,c))
            if not t: continue
            col='#a00' if any(c in ('D1','D2','J1','J2','J3','J4','XZ','K2','K3','K4') for c in cods) else '#225'
            if lado=='N': w=d.textlength(t,font=f); d.text((x0+C/2-w/2,y0+10),t,font=f,fill=col)
            if lado=='S': w=d.textlength(t,font=f); d.text((x0+C/2-w/2,y0+C-24),t,font=f,fill=col)
            if lado=='O':
                tw=Image.new('RGBA',(int(d.textlength(t,font=f))+4,14),(0,0,0,0)); ImageDraw.Draw(tw).text((0,0),t,font=f,fill=col)
                tw=tw.rotate(90,expand=1); im.paste(tw,(x0+10,int(y0+C/2-tw.size[1]/2)),tw)
            if lado=='E':
                tw=Image.new('RGBA',(int(d.textlength(t,font=f))+4,14),(0,0,0,0)); ImageDraw.Draw(tw).text((0,0),t,font=f,fill=col)
                tw=tw.rotate(-90,expand=1); im.paste(tw,(x0+C-24,int(y0+C/2-tw.size[1]/2)),tw)
    d.text((M,3*C+M+44),'* = hay que hacer algo antes de pasar (abrir, mover, romper...). En rojo, los pasos.',font=f,fill='black')
    im.save(os.path.join(SAL,'mapa_planta%d.png'%Z))
T=Image.new('RGB',(1520,1260),'white')
for Z,(x,y) in zip((1,2,3,0),((0,0),(760,0),(0,630),(760,630))):
    T.paste(Image.open(os.path.join(SAL,'mapa_planta%d.png'%Z)),(x,y))
T.save(os.path.join(SAL,'mapa.png'))
print('ok')
