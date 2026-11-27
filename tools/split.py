import sys
H=bytes.fromhex('1FA6DEBACC137D74')
def blocks(d):
    p=[];i=0
    while (j:=d.find(H,i))>=0: p.append(j); i=j+8
    return [d[b+8:(p[k+1] if k+1<len(p) else len(d))] for k,b in enumerate(p)]
