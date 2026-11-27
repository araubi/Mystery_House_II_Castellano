H=bytes.fromhex('1FA6DEBACC137D74')
def bas_cas(name,prog):
    return H+b'\xd3'*10+name.encode('latin1').ljust(6)[:6]+H+prog+b'\x00'*7
