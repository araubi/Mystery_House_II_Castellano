import struct,sys
def tsx_blocks(d):
    assert d[:7]==b'ZXTape!'
    i=10;out=[]
    while i<len(d):
        bid=d[i];i+=1
        if bid==0x4B:
            L=struct.unpack('<I',d[i:i+4])[0]; body=d[i+4:i+4+L]
            out.append(('4B',body[12:])); i+=4+L
        elif bid==0x10:
            L=struct.unpack('<H',d[i+2:i+4])[0]; out.append(('10',d[i+4:i+4+L])); i+=4+L
        elif bid==0x30:
            L=d[i]; out.append(('30',d[i+1:i+1+L])); i+=1+L
        elif bid==0x32:
            L=struct.unpack('<H',d[i:i+2])[0]; out.append(('32',d[i+2:i+2+L])); i+=2+L
        elif bid==0x20: out.append(('20',d[i:i+2])); i+=2
        elif bid==0x35:
            L=struct.unpack('<I',d[i+16:i+20])[0]; out.append(('35',d[i:i+16])); i+=20+L
        elif bid==0x21:
            L=d[i]; out.append(('21',d[i+1:i+1+L])); i+=1+L
        elif bid==0x22: out.append(('22',b''))
        else: raise Exception('bloque %02x en %d'%(bid,i))
    return out
if __name__=='__main__':
    for t,b in tsx_blocks(open(sys.argv[1],'rb').read()):
        print(t,len(b),b[:24])
