"""One-time projection from the archived research journal. Only row-index parities
for edges used in the cycle basis are released. The main replay uses the packaged
projection and does not need the original journal or its arithmetic payloads."""
import gzip,struct,sys,zlib
from pathlib import Path
from array import array
assert sys.byteorder=='little'
def getint(data,pos):
    x=shift=0
    while True:
        b=data[pos]
        pos+=1
        x|=(b&127)<<shift
        if b<128:return x,pos
        shift+=7
u32=struct.Struct('<I').unpack_from
def main(source,work,dest):
    roles=memoryview((Path(work)/'roles.bin').read_bytes()).cast('I')
    labels=memoryview((Path(work)/'events.bin').read_bytes()).cast('I')
    total=used=entries=blocks=0
    with open(source,'rb') as f,gzip.GzipFile(dest,'wb',compresslevel=3,mtime=0) as g:
        f.seek(f.read(4096).index(b'MPUSIQJ\0')+16)
        while h:=f.read(56):
            magic,kind,serial,n,m,r,date,elapsed,hcrc,crc=struct.unpack('<IIQIIQQQII',h)
            assert magic==0x4b4c424a and zlib.crc32(h[:48])==hcrc
            b=f.read(n)
            assert len(b)==n and zlib.crc32(b,zlib.crc32(h[:52]))==crc
            if kind!=3:continue
            blocks+=1
            i=256
            for event in range(m):
                kind,count=b[i],b[i+1]
                i+=2
                if kind==2:
                    i+=4*count
                    continue
                assert kind==1 and count<=2
                x=y=1
                if count==2:x,y=struct.unpack_from('<II',b,i);i+=8
                if count==1:y=u32(b,i)[0];i+=4
                assert x==labels[total*8] and y==labels[total*8+1]
                i+=4+u32(b,i)[0]
                nf=u32(b,i)[0]
                i+=4
                if roles[total*3+2]:
                    rows=[];row=0
                    for j in range(nf):
                        a,i=getint(b,i)
                        row+=a>>1
                        exp=1
                        if a&1:exp,i=getint(b,i)
                        assert row<=75678 and exp>=1
                        if exp&1:rows.append(row)
                    g.write(array('I',[total,len(rows),*rows]).tobytes())
                    used+=1;entries+=len(rows)
                else:
                    for j in range(nf):
                        extra=b[i]&1
                        while b[i]>=128:i+=1
                        i+=1
                        if extra:
                            while b[i]>=128:i+=1
                            i+=1
                total+=1
            assert i==len(b)
    print('verified blocks, total edges, used edges, parity entries',blocks,total,used,entries)
    assert (blocks,total,used)==(7113,1494108,216036)
if __name__=='__main__':main(*sys.argv[1:])
