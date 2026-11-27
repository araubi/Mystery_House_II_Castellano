# -*- coding: utf-8 -*-
# Construye la traducción al castellano de Mystery House II (Micro Cabin / Arrow Soft, 1984)
# a partir de la cinta original (bloques BASIC tokenizados). Uso: python3 build.py original.cas salida.cas
import sys,re,os,struct
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from split import blocks
from msxbas import detok
from tok import build,parse,tokline
from kana import leg2,esc2
from cas import H

# ---------------------------------------------------------------- vocabulario
VERBOS=[('ABRIR',),
 ('BUSCAR','MIRAR','REGISTRAR','EXAMINAR'),
 ('COGER','TOMAR'),
 ('LEER',),
 ('MOVER','EMPUJAR'),
 ('USAR',),
 ('PONER','METER','INSERTAR'),
 ('ENCENDER','EJECUTAR'),
 ('TIRAR','DEJAR','SOLTAR'),
 ('CAVAR',),
 ('AJUSTAR','GIRAR'),
 ('GRABAR','GUARDAR')]
VCOD={'OPEN':1,'SEARCH':2,'LOOK':2,'TAKE':3,'READ':4,'MOVE':5,'USE':6,'PUT':7,'SET':7,'INPUT':7,
      'RUN':8,'LIGHT':8,'CAST':9,'DIG':10,'ADJUST':11,'SAVE':12}
DIRS={'NORTE':'N','SUR':'S','ESTE':'E','OESTE':'W','O':'W','SUBIR':'U','ARRIBA':'U','BAJAR':'D','ABAJO':'D'}
NOMBRES=[('DOOR','PUERTA'),
 ('RACK','ARMARIO','ESTANTE'),
 ('SAFE','CAJA'),
 ('REFRIGERATOR','NEVERA','FRIGORIFICO'),
 ('CABINET','APARADOR','ALACENA'),
 ('GAME','PARTIDA','JUEGO'),
 ('TABLE','MESA'),
 ('FIREPLACE','CHIMENEA'),
 ('CHAIR','SILLA'),
 ('TOILET','VATER','RETRETE','INODORO'),
 ('KITCHEN','COCINA'),
 ('MSX','MSX','ORDENADOR'),
 ('CANDLE','VELA'),
 ('LADDER','ESCALERA'),
 ('MEMO','NOTA'),
 ('CARTRIDGE','CARTUCHO'),
 ('GREENKEY','VERDE'),
 ('REDKEY','ROJA'),
 ('PINKKEY','ROSA'),
 ('WHITEKEY','BLANCA'),
 ('KNIFE','CUCHILLO'),
 ('FORK','TENEDOR'),
 ('DISH','PLATO'),
 ('CUP','VASO','TAZA'),
 ('HAMMER','MARTILLO'),
 ('MATCH','CERILLAS','CERILLA'),
 ('TABACCO','TABACO'),
 ('PAPER','PAPEL'),
 ('SCOOP','PALA'),
 ('BOOK','LIBRO'),
 ('DIAMOND','DIAMANTE'),
 ('PICTURE','CUADRO'),
 ('GROUND','SUELO','TIERRA'),
 ('CLOCK','RELOJ','HORA')]
NCOD={}
for i,t in enumerate(NOMBRES,1): NCOD[t[0]]=i
NCOD['TIME']=NCOD['CLOCK']

def tablas():
    ent=[]
    for i,vs in enumerate(VERBOS,1):
        for v in vs: ent.append('/%s=%s'%(v,chr(96+i)))
    for k,v in DIRS.items(): ent.append('/%s=%s'%(k,v))
    vt=trocea(ent)
    ent=[]
    for i,t in enumerate(NOMBRES,1):
        for v in t[1:]: ent.append('/%s=%s'%(v,chr(64+i)))
    nt=trocea(ent)
    return vt,nt
def trocea(ent,maxl=190):
    out=[];cur=''
    for e in ent:
        if len(cur)+len(e)>maxl: out.append(cur);cur=''
        cur+=e
    out.append(cur)
    return out

# ---------------------------------------------------------------- fuente propia
# códigos ASCII poco usados que pasan a ser letras españolas (fuente en RAM, CGPNT)
GLIFOS={
 0x5B:'10 20 70 08 78 88 78 00', # á
 0x5C:'10 20 70 88 F8 80 70 00', # é
 0x5D:'10 20 60 20 20 20 70 00', # í
 0x5E:'10 20 70 88 88 88 70 00', # ó
 0x5F:'10 20 90 90 90 90 68 00', # ú
 0x60:'68 90 B0 C8 88 88 88 00', # ñ
 0x7B:'20 00 20 40 80 88 70 00', # ¿
 0x7C:'20 00 00 20 20 20 20 00', # ¡
 0x7D:'00 00 28 50 A0 50 28 00', # «
 0x7E:'00 00 A0 50 28 50 A0 00', # »
}

def S(s):
    """texto castellano -> literal escapado"""
    return esc2(s)

def check_len(s,n,donde):
    if len(re.sub(r'\{[0-9A-F]{2}\}','x',s))>n: raise Exception('texto largo (%d>%d) en %s: %s'%(len(s),n,donde,s))

# ---------------------------------------------------------------- programa principal
def traduce_main(lines):
    L={n:leg2(t) for n,t in lines}
    orden=[n for n,t in lines]
    def rep(n,old,new,count=1):
        t=L[n]
        if old not in t: raise Exception('no está en %d: %s'%(n,old))
        L[n]=t.replace(old,new) if count==0 else t.replace(old,new,count)
    def msg(n,old,new,maxc=28):
        check_len(new,maxc,n); rep(n,'"%s"'%old,'"%s"'%new)
    # ---- comparaciones de verbo y nombre -> códigos numéricos
    for n in orden:
        t=L[n]
        t=t.replace('((DO$="SET")+(DO$="INPUT"))','(V=7)')
        t=t.replace('((NA$="CLOCK")+(NA$="TIME"))','(Q=%d)'%NCOD['CLOCK'])
        t=t.replace('*(RIGHT$(NA$,3)="KEY")*','*(Q>16)*(Q<21)*')
        t=re.sub(r'DO\$="([A-Z]{2,})"',lambda m:'V=%d'%VCOD[m.group(1)],t)
        t=re.sub(r'NA\$="([A-Z]+)"',lambda m:'Q=%d'%NCOD[m.group(1)],t)
        L[n]=t
    assert not any(re.search(r'NA\$="[A-Z]',t) for t in L.values())
    # ---- lectura de órdenes: verbo y nombre por tablas de sinónimos
    vt,nt=tablas()
    rep(160,'DO$=ZO$:IK=1:VV=FRE(A$)','DO$=ZO$:IK=1:VV=FRE(A$):S$=DO$:W0=0:W1=%d:GOSUB7750:V=0:IFQ$>="a"THENV=ASC(Q$)-96ELSEIFQ$>""THENDO$=Q$'%(len(vt)-1))
    rep(310,'NA$=ZO$:IK=0:VV=FRE(A$)','NA$=ZO$:IK=0:VV=FRE(A$):S$=NA$:W0=%d:W1=%d:GOSUB7750:Q=0:IFQ$>""THENNA$=Q$:Q=ASC(Q$)-64'%(len(vt),len(vt)+len(nt)-1))
    L[7750]='Q$="":FORW=W0TOW1:K=INSTR(T$(W),"/"+S$+"="):IFKTHENQ$=MID$(T$(W),K+LEN(S$)+2,1):W=W1'
    L[7751]='NEXT:RETURN'
    tl=vt+nt
    rep(22,'DIMR$(3,3,3),A$(3),B$(3),C$(2)','DIMR$(3,3,3),A$(3),B$(3),C$(2),T$(%d)'%(len(tl)-1))
    for i,t in enumerate(tl):
        L[37+i]='T$(%d)="%s"'%(i,t)
    assert 37+len(tl)<50
    # ---- textos
    def caja(t):
        check_len(t,22,'caja'); return S('**  '+t.ljust(22)+'**')
    L[12]='SCREEN1:PRINT:PRINTSTRING$(28,"*"):PRINT"**";TAB(26);"**":PRINT"%s":PRINT"%s"'%(caja('Ahora se cargan los'),caja('datos. ¿Está lista la'))
    L[13]='PRINT"%s"'%caja('cinta? Pulsa una')
    L[14]='PRINT"%s":PRINT"**";TAB(26);"**":PRINTSTRING$(28,"*")'%caja('tecla.')
    msg(23,'  * たたﾞいま DATAを ﾛ-ﾄﾞしています *',S('  * Cargando los datos... *'),32)
    msg(23,'しはﾞらく おまちくたﾞさい',S('Espera un momento...'),22)
    msg(80,'*もちもの*','LLEVAS',6)
    # brújula: W -> O
    for n in (1440,1450,1460,1470):
        L[n]=L[n].replace('"W+E"','"O+E"').replace('"E+W"','"E+O"').replace('"W"','"O"')
    msg(1630,'   あなたは ｵﾊﾞｹにのろわれました!!!',S('¡Te ha maldecido un fantasma!'),32)
    rep(1630,'PSET(60,170),4:PRINT#1,"GAME END"','PSET(76,170),4:PRINT#1,"FIN DEL JUEGO"')
    msg(1660,'そちらには いけないんたﾞょ｡',S('Por ahí no se puede ir.'))
    msg(1680,'まつくらてﾞ なにもみえない',S('Está oscuro: no ves nada.'))
    msg(2020,'この DOOR は ｶｷﾞかﾞ かかっている｡',S('Está cerrada con llave.'))
    msg(2030,'この DOOR は こわれている｡',S('Esta puerta está rota.'))
    msg(2035,'たﾞんろの むこうに へやかﾞ ある｡',S('Hay un paso en la chimenea.'))
    msg(2060,'この RACK は OPEN てﾞきない｡',S('Este armario no se abre.'))
    msg(2320,'REDKEYかﾞ あるよ',S('Hay una llave roja.'))
    msg(2330,'SCOOPかﾞ あるよ',S('Hay una pala.'))
    rep(2376,'PRINT#1,TZ$+" "+TY$+"かﾞ あるよ"','PRINT#1,"Hay: "+TZ$+" "+TY$')
    rep(2386,'PRINT#1,FZ$+" "+FY$+" "+FX$+" かﾞ あるよ":FZ$="":FY$="":FZ$=""','PRINT#1,"Hay: "+FZ$+" "+FY$+" "+FX$:FZ$="":FY$="":FX$=""')
    rep(2380,'FZ$="FORK"','FZ$="tenedor"'); rep(2382,'FY$="KNIFE"','FY$="cuchillo"'); rep(2385,'FX$="DISH"','FX$="plato"')
    rep(8720,'TZ$="TABACCO"','TZ$="tabaco"'); rep(8725,'TY$="MATCH"','TY$="cerillas"')
    msg(2400,'GREENKEY かﾞあるよ!',S('¡Hay una llave verde!'))
    msg(2410,' DOORかﾞあるよ',S('¡Hay una puerta!'))
    msg(2420,'SAFEかﾞ あるよ',S('¡Hay una caja fuerte!'))
    msg(2440,'CARTRIDGEかﾞ あるよ｡',S('Hay un cartucho.'))
    msg(2450,'WHITEKEYかﾞあるよ',S('Hay una llave blanca.'))
    msg(2460,'PINKKEYかﾞあるよ',S('Hay una llave rosa.'))
    msg(2470,'DIAMONDかﾞあるよ',S('¡Ahí está el diamante!'))
    msg(2491,'ああ-- すっきり した｡',S('¡Aaah! Qué alivio.'))
    msg(2500,'ふつうの KITCHEN てﾞす｡ ',S('Es una cocina normal.'))
    msg(2510,'32Kの MSX てﾞす｡ ',S('Es un MSX de 32K.'))
    msg(2705,'これいしﾞょう もてない｡  ',S('No puedes llevar más.'))
    msg(2725,'3しﾞに とひﾞらかﾞあく｡',S('«A las 3 se abre la puerta»'))
    msg(2730,'しﾞ かﾞちいさくて よめない｡',S('La letra es muy pequeña.'))
    msg(2850,'｢2たﾞんめ 3はﾞんめ｣ かみはとんてﾞいきました!',S('«Estante 2, libro 3». ¡Voló!'))
    msg(2910,'そとに なにか あるようたﾞ',S('Parece que fuera hay algo.'))
    msg(2915,'となりに へやかﾞあるようたﾞ',S('Parece que hay otro cuarto.'))
    msg(2920,'かへﾞのむこうに へやかﾞあるよ',S('Tras la pared hay un cuarto.'))
    msg(3010,'Wに いけそうな きかﾞする｡',S('Ahora se puede ir al oeste.'))
    msg(3055,'ｶｷﾞｶﾞ ちかﾞいます ! ',S('¡No es la llave correcta!'))
    msg(3060,'かへﾞの おくに へやかﾞある｡ ',S('Al otro lado hay un cuarto.'))
    msg(3070,'ちかしつへのいりくﾞちかﾞある',S('Es la entrada al sótano.'))
    msg(3110,'NORTHの かへﾞを こわせ !!!',S('¡Rompe la pared del norte!'))
    msg(3120,'MSXは COMPUTERの たﾞいめいしてﾞす｡',S('MSX: sinónimo de ordenador.'))
    msg(3205,'ﾀﾞﾒﾃﾞｽ !!!',S('¡No llevas nada!'))
    msg(3999,'たﾞめてﾞす !!!',S('¡No se puede!'))
    msg(7330,'ほんに R-3 L-3 と かいてある',S('El libro dice: D-3 I-3.'))
    msg(7340,'ために ならない ほん てﾞす｡',S('Este libro no sirve de nada.'))
    msg(7445,'OK! OK! あいたょ--',S('¡Bien! ¡Se ha abierto!'))
    msg(7600,'とﾞうする ?','Orden:',7)
    msg(7610,'なにを   ?',S('¿Qué?'),7)
    msg(7620,'なん {01}J   ?',S('¿Hora?'),10)
    msg(7630,'なんたﾞんめ  ?',S('¿Estante?'),10)
    msg(7640,'なんさつめ   ?',S('¿Libro?'),10)
    msg(7650,'みきﾞにいくつ ?',S('¿Derecha?'),10)
    msg(7660,'ひたﾞりにいくつ?',S('¿Izqda.?'),10)
    msg(7970,'ｶｷﾞｶﾞ あいたょ!!!',S('¡Se abrió la cerradura!'))
    msg(7980,'DIAMOND かﾞないとDOORは あかない!',S('Sin el diamante no se abre.'))
    msg(8660,'CUPかﾞ あるよ',S('Hay un vaso.'))
    msg(8670,'CANDLEかﾞ あるよ',S('Hay una vela.'))
    msg(8690,'HAMMERかﾞ あるよ',S('Hay un martillo.'))
    msg(8710,'LADDERかﾞ あるよ',S('Hay una escalera.'))
    msg(8780,'なにも ないよ !!!',S('¡No hay nada!'))
    msg(8790,'MEMO かﾞあるよ !!!',S('¡Hay una nota!'))
    msg(8910,'そちらには いけないんたﾞよ !!!',S('¡Por ahí no se puede ir!'))
    msg(20000,'ｶｾｯﾄの しﾞゅんひﾞは いいてﾞすか',S('¿Está lista la cinta?'))
    rep(20000,'"(Y/N)"','"(S/N)"')
    rep(20040,'(M$="Y")+(M$="y")','(M$="S")+(M$="s")')
    msg(20110,'  GAMEを つつﾞけますか (Y/N) ?',S('  ¿Sigues jugando? (S/N)'),32)
    rep(20150,'(M$="Y")+(M$="y")','(M$="S")+(M$="s")')
    msg(29010,'あなたは 2かいからおちてしまいました｡',S('Te caíste del primer piso.'),27)
    rep(29010,'PSET(88,170),4','PSET(76,170),4'); rep(29010,'"GAME END"','"FIN DEL JUEGO"')
    rep(29020,'PSET(40,160):PRINT#1,"あなたは RACKにあたまをふﾞつけてしにました｡"','PSET(16,160):PRINT#1,"%s"'%S('Golpe mortal contra un mueble.'))
    rep(29020,'PSET(88,170),4','PSET(76,170),4'); rep(29020,'"GAME END"','"FIN DEL JUEGO"')
    rep(30000,'PSET(60,20),4:PRINT#1,"おめてﾞとう こﾞさﾞいます"','PSET(76,20),4:PRINT#1,"%s"'%S('¡Enhorabuena!'))
    rep(30030,'PRINT#1,"あなたは おおかﾞねもちに なりました"','PRINT#1,"%s"'%S('¡Ahora eres millonario!'))
    rep(30030,'PSET(82,140),4:COLOR6:PRINT#1,"GAME END"','PSET(76,140),4:COLOR6:PRINT#1,"FIN DEL JUEGO"')
    rep(50000,'PSET(50,182),8:COLOR1:PRINT#1,"HIT ANY KEY TO START"','PSET(70,182),8:COLOR1:PRINT#1,"PULSA UNA TECLA"')
    # errores de presentación del original que se corrigen
    rep(2770,':CO=15:',':COL=15:')
    # al salir del juego se devuelve la fuente de la ROM
    rep(60030,'RETURN','POKE&HF91F,PEEK(&HFCC1):POKE&HF920,PEEK(4):POKE&HF921,PEEK(5):RETURN')
    # quedan restos japoneses?
    for n,t in L.items():
        for s in re.findall(r'"([^"]*)"',t):
            if re.search(r'[぀-ヿ｡-ﾟ]',s): print('AVISO: japonés en',n,s)
    # mantener el orden original (con 65535 en su sitio) e insertar las líneas nuevas por número
    nuevas=sorted(n for n in L if n not in orden and n is not None)
    res=[];pend=list(nuevas)
    for n in orden:
        while pend and pend[0]<n and n!=65535: res.append(pend.pop(0))
        res.append(n)
    res+=pend
    return [(n,esc2(L[n])) for n in res]

def arregla_poke65535(lines,base=0x8001,lineas_poke=None):
    """recalcula la dirección del número de línea 65535 (lo cambia el propio programa con POKE)"""
    addr=base
    for n,t in lines:
        if n==65535: target=addr+2; break
        addr+=2+2+len(tokline(t))+1
    out=[]
    for n,t in lines:
        t=re.sub(r'POKE&H80CC,(&H[0-9A-F]+):POKE&H80CD,(&H[0-9A-F]+)',lambda m:'POKE&H%X,%s:POKE&H%X,%s'%(target,m.group(1),target+1,m.group(2)),t)
        out.append((n,t))
    return out,target

# ---------------------------------------------------------------- cargador
def traduce_loader(lines,fuente=True):
    L={n:leg2(t) for n,t in lines}
    orden=[n for n,t in lines]
    def rep(n,old,new):
        if old not in L[n]: raise Exception('no está en %d: %s'%(n,old))
        L[n]=L[n].replace(old,new,1)
    rep(60,'PSET(80,182),8:PRINT#1,"HIT ANY KEY !!!"','PSET(68,182),8:PRINT#1,"%s"'%S('¡PULSA UNA TECLA!'))
    rep(66,'"ﾌﾟﾛｸﾞﾗﾏ- ....おかﾞわ かすﾞひこ"','"%s"'%S('Programa ....Kazuhiko Ogawa'))
    rep(67,'"せ い さ く .....ARROW SOFT"','"%s"'%S('Producción ..Arrow Soft'))
    rep(67,'"はつはﾞいもと .....ﾏｲｸﾛ ｷｬﾋﾞﾝ"','"%s"'%S('Distribuye ..Micro Cabin'))
    texto=['Estás ante la puerta de la',
           'Mystery House. Encuentra el',
           'DIAMANTE escondido en ella.',
           'Escribe las órdenes en',
           'castellano: a «Orden:» con un',
           'verbo y a «¿Qué?» con un',
           'nombre (sin tildes). Muévete',
           'con N S E O, SUBIR y BAJAR.',
           'No puedes llevar más de dos',
           'cosas. ¡Piénsalo bien!']
    ps=[]
    for i,t in enumerate(texto):
        check_len(t,29,'instrucciones'); ps.append('PSET(24,%d),4:PRINT#1,"%s"'%(40+10*i,S(t)))
    L[130]=':'.join(ps[0:4]); L[140]=':'.join(ps[4:7]); L[150]=':'.join(ps[7:])
    rep(160,'PSET(80,182),8:PRINT#1,"HIT F1 KEY !!!"','PSET(68,182),8:PRINT#1,"PULSA LA TECLA F1"')
    if fuente:
        # fuente propia en RAM: 0x20-0x7F copiados de la ROM + letras españolas; CGPNT apunta a ella
        rep(10,'CLEAR1000','FH=PEEK(&HFC4A)+256*PEEK(&HFC4B)-768:CLEAR1000,FH:FH=PEEK(&HFC4A)+256*PEEK(&HFC4B):FA=PEEK(4)+256*PEEK(5)')
        L[13]='FORFI=0TO767:POKEFH+FI,PEEK(FA+256+FI):NEXT:RESTORE18:FORFI=1TO%d:READFC,FG$:FORFJ=0TO7:POKEFH+(FC-32)*8+FJ,VAL("&H"+MID$(FG$,FJ*2+1,2)):NEXTFJ,FI'%len(GLIFOS)
        L[14]='FP=(INP(&HA8)\\64)AND3:FS=0:IFPEEK(&HFCC1+FP)AND128THENFS=((((NOTPEEK(&HFFFF))AND255)\\64)AND3)*4OR128'
        L[16]='FH=FH-256:POKE&HF91F,FPORFS:POKE&HF920,FH-INT(FH/256)*256:POKE&HF921,INT(FH/256)'
        ds=['%d,%s'%(c,g.replace(' ','')) for c,g in GLIFOS.items()]
        L[18]='DATA '+','.join(ds[:5]); L[19]='DATA '+','.join(ds[5:])
    for n,t in L.items():
        for s in re.findall(r'"([^"]*)"',t):
            if re.search(r'[぀-ヿ｡-ﾟ]',s) and n>5: print('AVISO: japonés en cargador',n,s)
    nuevas=sorted(n for n in L if n not in orden)
    res=[];pend=list(nuevas)
    for n in orden:
        while pend and pend[0]<n and n!=65535: res.append(pend.pop(0))
        res.append(n)
    res+=pend
    return [(n,esc2(L[n])) for n in res]

SHA_ORIG='14117c418f2a83d1a506a33c873e8cd252542da7'

def main():
    src,dst=sys.argv[1],sys.argv[2]
    d=open(src,'rb').read()
    import hashlib
    if hashlib.sha1(d).hexdigest()!=SHA_ORIG:
        sys.exit('La cinta no es la original esperada (SHA-1 %s)'%SHA_ORIG)
    b=blocks(d)
    prog1=b[1]; prog3=b[3]
    l1,_=detok(prog1); l3,_=detok(prog3)
    ld=traduce_loader([(n,t) for n,t,p in l1])
    mn=traduce_main([(n,t) for n,t,p in l3])
    mn,tgt=arregla_poke65535(mn)
    p1=build(ld); p3=build(mn)
    os.makedirs(os.path.dirname(os.path.abspath(dst)),exist_ok=True)
    open(dst.replace('.cas','_listado_cargador.txt'),'w').write('\n'.join('%d %s'%(n,leg2(t)) for n,t in ld)+'\n')
    open(dst.replace('.cas','_listado_juego.txt'),'w').write('\n'.join('%d %s'%(n,leg2(t)) for n,t in mn)+'\n')
    # cinta: mismos bloques que la original, cambiando solo los dos programas
    H_=bytes.fromhex('1FA6DEBACC137D74')
    pos=[];i=0
    while (j:=d.find(H_,i))>=0: pos.append(j); i=j+8
    out=d[:pos[1]+8]+p1+b'\x00'*(len(prog1)-len(p1) if len(p1)<len(prog1) else 7)
    out=out[:]  # bloque 2 (cabecera del juego)
    out+=d[pos[2]:pos[3]+8]+p3+b'\x00'*7
    out+=d[pos[4]:]
    open(dst,'wb').write(out)
    print('cargador %d bytes (orig %d), juego %d bytes (orig %d), 65535 en %04X'%(len(p1),len(prog1),len(p3),len(prog3),tgt))
if __name__=='__main__': main()
