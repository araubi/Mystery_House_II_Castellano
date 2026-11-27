# Juego de caracteres japonés del MSX -> Unicode (para leer)
H1='をぁぃぅぇぉゃゅょっ'      # 86-8F
H2='あいうえおかきくけこさしすせそ'  # 91-9F
H3='たちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわん'  # E0-FD
K=' ｡｢｣､･ｦｧｨｩｪｫｬｭｮｯｰｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝﾞﾟ' # A0-DF
def ch(b):
    if 0x86<=b<=0x8F: return H1[b-0x86]
    if 0x91<=b<=0x9F: return H2[b-0x91]
    if 0xA0<=b<=0xDF: return K[b-0xA0]
    if 0xE0<=b<=0xFD: return H3[b-0xE0]
    return '♠♥♣♦○●'[b-0x80] if 0x80<=b<=0x85 else '{%02X}'%b
import re
def legible(s):
    return re.sub(r'\{([0-9A-F]{2})\}',lambda m:ch(int(m.group(1),16)),s)
if __name__=='__main__':
    import sys
    for l in open(sys.argv[1]): print(legible(l),end='')

INV={}
for b in range(0x80,0x100):
    if b==0xA0: continue
    c=ch(b)
    if not c.startswith('{'): INV[c]=b
def leg2(s):
    return re.sub(r'\{([0-9A-F]{2})\}',lambda m:(ch(int(m.group(1),16)) if int(m.group(1),16)!=0xA0 else m.group(0)),s)
ES={'á':0x5B,'é':0x5C,'í':0x5D,'ó':0x5E,'ú':0x5F,'ñ':0x60,'¿':0x7B,'¡':0x7C,'«':0x7D,'»':0x7E}
def esc2(s):
    out=''
    for c in s:
        if c in ES: out+='{%02X}'%ES[c]
        elif c in INV: out+='{%02X}'%INV[c]
        elif c in '{}' : out+=c
        else: out+=c
    return out
