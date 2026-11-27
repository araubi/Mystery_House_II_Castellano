# Tokenizador MSX-BASIC compatible con msxbas.detok (formato {XX}, {S:..}, {D:..}, {L}n)
import re,struct
from msxbas import T1,T2
W=[]
for c,w in T1.items(): W.append((w,bytes([c])))
for c,w in T2.items(): W.append((w,bytes([0xFF,c])))
W.sort(key=lambda x:-len(x[0]))
LINENUM={'GOTO','GOSUB','THEN','ELSE','RESTORE','RUN','LIST','DELETE','RESUME','RENUM','LLIST'}
def bcdenc(s,n):
    # 0.ddddddE±x
    m=re.match(r'(-?)0\.([0-9a-f]+)E(-?\d+)',s)
    neg,dig,e=m.groups(); e=int(e)
    b=bytes([(e+0x40)|(0x80 if neg else 0)])+bytes.fromhex(dig.ljust((n-1)*2,'0'))
    return b
def unesc(s):
    out=b'';i=0
    while i<len(s):
        if s[i]=='{' and re.match(r'\{[0-9A-F]{2}\}',s[i:i+4]): out+=bytes([int(s[i+1:i+3],16)]); i+=4
        else: out+=s[i].encode('latin1'); i+=1
    return out
def num(s,i,after_ln):
    m=re.match(r'\d+',s[i:]); t=m.group(0); v=int(t)
    if after_ln: return b'\x0e'+struct.pack('<H',v),len(t)
    if v<10: return bytes([0x11+v]),len(t)
    if v<256: return b'\x0f'+bytes([v]),len(t)
    if v<32768: return b'\x1c'+struct.pack('<h',v),len(t)
    raise Exception('numero '+t)
def tokline(s):
    out=b'';i=0;ln=False;ident=False
    while i<len(s):
        c=s[i]
        if c=='"':
            j=s.find('"',i+1)
            if j<0: out+=unesc(s[i:]); break
            out+=unesc(s[i:j+1]); i=j+1; continue
        if s.startswith('{S:',i) or s.startswith('{D:',i):
            j=s.find('}',i); n=5 if s[i+1]=='S' else 9
            out+=(b'\x1d' if n==5 else b'\x1f')+bcdenc(s[i+3:j],n-1+1)[:n-1]; i=j+1; continue
        if s.startswith('{L}',i):
            i+=3; m=re.match(r'\d+',s[i:]); out+=b'\x0d'+struct.pack('<H',int(m.group(0))); i+=len(m.group(0)); continue
        if s.startswith('{',i) and re.match(r'\{[0-9A-F]{2}\}',s[i:i+4]): out+=bytes([int(s[i+1:i+3],16)]); i+=4; continue
        if c=="'": out+=b':\x8f\xe6'+unesc(s[i+1:]); break
        if s.startswith('ELSE',i): out+=b':\xa1'; i+=4; ln=True; continue
        if s.startswith('&H',i):
            m=re.match(r'[0-9A-Fa-f]+',s[i+2:]); out+=b'\x0c'+struct.pack('<H',int(m.group(0),16)); i+=2+len(m.group(0)); continue
        if s.startswith('&O',i):
            m=re.match(r'[0-7]+',s[i+2:]); out+=b'\x0b'+struct.pack('<H',int(m.group(0),8)); i+=2+len(m.group(0)); continue
        hit=None
        for w,b in W:
            if s.startswith(w,i): hit=(w,b); break
        if hit:
            w,b=hit; out+=b; i+=len(w); ident=False
            if w=='REM': out+=unesc(s[i:]); break
            if w=='DATA':
                # literal hasta ':' fuera de comillas
                q=False;j=i
                while j<len(s) and (q or s[j]!=':'):
                    if s[j]=='"': q=not q
                    j+=1
                out+=unesc(s[i:j]); i=j; continue
            ln = w in LINENUM
            continue
        if c.isdigit():
            # numero dentro de identificador? (p.ej. M1$, E1) -> literal
            if ident:
                out+=c.encode(); i+=1; continue
            # numero con punto -> no soportado salvo {S:}
            b,l=num(s,i,ln); out+=b; i+=l; continue
        if c==',' and ln: out+=b','; i+=1; continue
        if c not in ' ,': ln=False if c not in ' ' else ln
        ident = c.isalpha() or (ident and c in '$%!#')==False and ident and c.isalpha()
        ident = c.isalpha()
        out+=c.encode('latin1'); i+=1
    return out
def build(lines,base=0x8001):
    prog=b'';addr=base
    for ln,txt in lines:
        body=struct.pack('<H',ln)+tokline(txt)+b'\x00'
        addr+=2+len(body)
        prog+=struct.pack('<H',addr)+body
    return prog+b'\x00\x00'
def parse(text):
    L=[]
    for l in text.split('\n'):
        if not l.strip(): continue
        n,t=l.split(' ',1); L.append((int(n),t))
    return L
