"""Reproduce the 2.50 preview from the exact published upstream add-on, offline."""
import argparse
import hashlib
import math
from pathlib import Path
import struct
import struct as st
import zipfile

HERE = Path(__file__).resolve().parent
BASE = "b01a21ef6b5b3c5bb42eff6f1fc20a3a997dc2310ebe7a95d07f652a23d85c3c"
INTERMEDIATE = "1772367aa0cca6e991ddf4afd0f2b6e2bf9a434375dc4f05a370ae0017c7144e"
RESULT = "ea8177607a2739780dfd8255d8084b64e0cd764c74b7acecfa31c274f533e368"
VERSION = "v0.6.0-cp250.1"
EDITS = [
    # Camera matching data
    (0x469C5, "30488bd94881c130030000e800000000000000488d93b806000048833a"),
    # Camera matching data
    (0x46B60, "488bc4488958104889701848897820554154415541564157488d68984881ec400100000f2970c84d8be90f2978b84d8be0440f2940a84c8bf2440f294898488bf144"),
    # Camera matching data
    (0x46D42, "c8f6ffff4881ecf8090000f3410f10805c300000498d488bc44889580848897010488978184c8960205541554156488da858ffffff4881ec900100000f2970d8488bf10f2978"),
    # Look scan first-byte filter
    (0x36774, "48"),
    # Draw Ahead hotkey check A
    (0x2FD24, "00"),
    # Draw Ahead hotkey check B
    (0x2FD38, "00"),
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def compatibility(source):
    if digest(source) != BASE:
        raise ValueError("Expected the unmodified upstream v0.6.0 FrameWarp.addon64. No output written.")
    buf = bytearray(source)
    for offset, value in EDITS:
        chunk = bytes.fromhex(value)
        buf[offset:offset+len(chunk)] = chunk
    if digest(buf) != INTERMEDIATE:
        raise ValueError("2.50 compatibility stage mismatch")
    return bytes(buf)


def foreground(orig):
    # Reproduce the tested x64 camera helper and its PE unwind metadata.
    b=bytearray(orig)
    def read(i):return st.unpack_from('<I',b,i)[0]
    def write(i,v):st.pack_into('<I',b,i,v)
    start=0x42660
    site=0x1eed3
    assert b[site:site+6].hex()=='ff153f5e1600'
    ptr=site+6+read(site+2)
    code=bytearray()
    exits=[]
    def emit(s):code.extend(bytes.fromhex(s))
    def skip(op):
        emit(op+' 00')
        exits.append(len(code)-1)
    def rebuild():
        emit('ff15')
        code.extend(st.pack('<i',ptr-(start+len(code)+4)))
    # Windows x64, 32 bytes shadow, 16 bytes rotation, 8 bytes plane pointer
    emit('4883ec38 48894c2430 0f104110 0f29442420')
    rebuild()
    emit('488b4c2430')
    # Compare the two foreground zoom factors, require magnification.
    emit('8b412c 3d6666863f')
    skip('76')
    emit('3d00000042')
    skip('77')
    emit('3b810c040000')
    skip('75')
    # Same FOV, no nested cameras, original scene rotation still present.
    emit('8b4120 3b8100040000')
    skip('75')
    emit('f6817907000001')
    skip('75')
    emit('0f108150f8ffff 0f1089f0030000 660f76c1 660fd7c0 3dffff0000')
    skip('75')
    emit('4881c1e0030000 0f28442420 0f114110')
    rebuild()
    done=len(code)
    emit('4883c438 c3')
    for i in exits:
        assert 0<done-i-1<128
        code[i]=done-i-1
    assert not any(b[start:0x42800]) and read(0x208)==0x4225e
    b[start:start+len(code)]=code
    b[site:site+6]=b'\xe8'+st.pack('<i',start-site-5)+b'\x90'
    # AMD64 unwind descriptor for sub rsp, 56
    unwind=(start+len(code)+3)&~3
    assert unwind+8<=0x42800
    b[unwind:unwind+8]=bytes.fromhex('01040100 04620000')
    write(0x208,unwind+8-0x400)
    assert read(0x19c)==read(0x280)==0x2bd4
    assert not any(b[0x627d4:0x627e0])
    st.pack_into('<III',b,0x627d4,start+3072,start+len(code)+3072,unwind+3072)
    write(0x19c,0x2be0)
    write(0x280,0x2be0)
    assert len(b)==len(orig)
    assert b[0x42800:0x627d4]==orig[0x42800:0x627d4]
    if digest(b) != RESULT:
        raise ValueError("Final build mismatch")
    return bytes(b)


def validate(b, old):
    def i(p):return struct.unpack_from('<i',b,p)[0]
    site=0x1eed3
    p=site+5+i(site+1)
    assert p==0x42660 and b[site]==232
    s,e,u=struct.unpack_from('<III',b,0x627d4)
    assert s==p+3072 and e==s+130 and b[u-3072:u-3064]==bytes.fromhex('0104010004620000')
    assert i(0x19c)==i(0x280)==0x2be0
    assert all(i(j)<i(j+4)<=i(j+12) for j in range(0x5fc00,0x627d4,12))
    for pos in (p+18,p+119):
        assert b[pos:pos+2]==b'\xff\x15' and pos+6+i(pos+2)==site+6+struct.unpack_from('<i',old,site+2)[0]
    def case(zoom,other=None,fov=67.67,nested=0,different=False):
        a=bytearray(0x1100)
        gun=0x8a0; otherp=0xc80
        for q,z,f in [(gun,zoom,67.67),(otherp,zoom if other is None else other,fov)]:
            struct.pack_into('<f',a,q+0x2c,z)
            struct.pack_into('<f',a,q+0x20,f)
        a[otherp+0x399]=nested
        a[otherp+0x10]=int(different)
        a[gun+16:gun+32]=bytes(range(16))
        # Decode the comparison and branch operands directly from the candidate.
        k=p+29
        def take(h):
            nonlocal k
            x=bytes.fromhex(h);assert b[k:k+len(x)]==x;k+=len(x)
        def val():
            nonlocal k
            v=i(k);k+=4;return v
        def read(d):return struct.unpack_from('<I',a,gun+d)[0]
        def branch(op,condition):
            nonlocal k
            take(op);assert k+1+b[k]==p+125;k+=1;return condition
        take('8b412c3d');z=read(44)
        if branch('76',z<=val()):return False
        take('3d')
        if branch('77',z>val()):return False
        take('3b81')
        if branch('75',z!=read(val())):return False
        take('8b41203b81')
        if branch('75',read(32)!=read(val())):return False
        take('f681');flag=a[gun+val()];take('01')
        if branch('75',flag&1):return False
        take('0f1081');x=gun+val();take('0f1089');y=gun+val()
        assert x==0xf0 and y==otherp+16
        take('660f76c1660fd7c03dffff0000')
        if branch('75',a[x:x+16]!=a[y:y+16]):return False
        take('4881c1');assert gun+val()==otherp
        take('0f284424200f114110');assert k==p+119
        return True
    tests=[((2.6024,),True),((3.3835,),True),((1,),False),((1.05,),False),((2.6,2.7),False),((2.6,2.6,60),False),((2.6,2.6,67.67,1),False),((2.6,2.6,67.67,0,True),False),((math.nan,),False),((33,),False)]
    for args,want in tests:assert case(*args)==want
    print('PE layout and 10 synthetic camera cases passed')


def package(source):
    if not __debug__:
        raise RuntimeError("Run without -O so validation is enabled")
    old = compatibility(source)
    addon = foreground(old)
    validate(addon, old)
    out = HERE / "dist"
    out.mkdir(exist_ok=True)
    name = "FrameWarp-" + VERSION + ".zip"
    files = {"bin/x64/FrameWarp.addon64": addon}
    for path in ("LICENSE", "INSTALL.md"):
        files["FrameWarp-250/" + path] = (HERE / path).read_bytes().replace(b"\r\n", b"\n")
    # Stored entries keep the archive identical across zlib versions.
    with zipfile.ZipFile(out / name, "w") as archive:
        for path, data in files.items():
            entry = zipfile.ZipInfo(path, (2026, 12, 24, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
    with zipfile.ZipFile(out / name) as archive:
        assert archive.testzip() is None
        assert {k: archive.read(k) for k in archive.namelist()} == files
    checksum = digest((out / name).read_bytes()) + "  " + name + "\n"
    (out / "SHA256SUMS.txt").write_bytes(checksum.encode("ascii"))
    print(checksum.strip())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstream", type=Path)
    try:
        package(parser.parse_args().upstream.read_bytes())
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
