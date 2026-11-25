#!/usr/bin/python3
# Rebuild an i386 ELF executable from the memory image dumped after the UPX
# stub has unpacked it (and before ld.so has run), then add a minimal section
# header table computed from the dynamic section, so that objdump,
# dpkg-shlibdeps and lintian can read it.
# usage: rebuild.py <image.bin> <base address> <output>
# Written by Claude Opus 5.5 <noreply@anthropic.com>, reviewed by Nicolas HOUDELOT.
import struct
import sys

img = open(sys.argv[1], "rb").read()
base = int(sys.argv[2], 0)
(phoff,) = struct.unpack_from("<I", img, 28)
(phnum,) = struct.unpack_from("<H", img, 44)

phdrs = [struct.unpack_from("<8I", img, phoff + i * 32) for i in range(phnum)]
loads = [p for p in phdrs if p[0] == 1]
size = max(p[1] + p[4] for p in loads)
out = bytearray(size)
for t, off, va, pa, fs, ms, fl, al in loads:
    out[off:off + fs] = img[va - base:va - base + fs]


def v2o(va):
    for t, off, pva, pa, fs, ms, fl, al in loads:
        if pva <= va < pva + fs:
            return va - pva + off
    raise ValueError(hex(va))


def u32(va):
    return struct.unpack_from("<I", out, v2o(va))[0]


interp = next(p for p in phdrs if p[0] == 3)
dynamic = next(p for p in phdrs if p[0] == 2)
dyn = {}
o = dynamic[1]
while True:
    tag, val = struct.unpack_from("<iI", out, o)
    o += 8
    if tag == 0:
        break
    dyn.setdefault(tag, val)
dyn_size = o - dynamic[1]

nchain = u32(dyn[4] + 4)            # DT_HASH: nbucket, nchain
nbucket = u32(dyn[4])

names = b"\0"
shdrs = [(0,) * 10]


def add(name, stype, flags, addr, sz, link=0, info=0, align=4, entsize=0):
    global names
    idx = len(names)
    names += name + b"\0"
    shdrs.append((idx, stype, flags, addr, v2o(addr), sz, link, info, align, entsize))
    return len(shdrs) - 1


A, W, X, INFO_LINK = 2, 1, 4, 0x40
add(b".interp", 1, A, interp[2], interp[4], align=1)
DYNSYM, DYNSTR = 3, 4  # indexes fixed by the order below
add(b".hash", 5, A, dyn[4], (2 + nbucket + nchain) * 4, link=DYNSYM, entsize=4)
add(b".dynsym", 11, A, dyn[6], nchain * 16, link=DYNSTR, info=1, entsize=16)
add(b".dynstr", 3, A, dyn[5], dyn[10], align=1)
if 0x6ffffff0 in dyn:                # DT_VERSYM
    add(b".gnu.version", 0x6fffffff, A, dyn[0x6ffffff0], nchain * 2,
        link=DYNSYM, align=2, entsize=2)
if 0x6ffffffe in dyn:
    # DT_VERNEED = 0x6ffffffe, DT_VERNEEDNUM = 0x6fffffff:
    # walk the Verneed and Vernaux entries to get the size of the section
    vn = dyn[0x6ffffffe]
    count = dyn[0x6fffffff]
    end = vn
    e = vn
    for _ in range(count):
        vn_version, vn_cnt, vn_file, vn_aux, vn_next = struct.unpack_from("<HHIII", out, v2o(e))
        a = e + vn_aux
        for _ in range(vn_cnt):
            vna = struct.unpack_from("<IHHII", out, v2o(a))
            end = max(end, a + 16)
            a += vna[4]
        end = max(end, e + 16)
        e += vn_next
    add(b".gnu.version_r", 0x6ffffffe, A, vn, end - vn, link=DYNSTR, info=count)
if 17 in dyn:
    add(b".rel.dyn", 9, A, dyn[17], dyn[18], link=DYNSYM, entsize=8)
gotplt = None
if 23 in dyn:
    relplt = add(b".rel.plt", 9, A | INFO_LINK, dyn[23], dyn[2], link=DYNSYM, entsize=8)
add(b".dynamic", 6, A | W, dynamic[2], dyn_size, link=DYNSTR, entsize=8)
if 3 in dyn:
    gotplt = add(b".got.plt", 1, A | W, dyn[3], 4 * (3 + dyn.get(2, 0) // 8))
    if 23 in dyn:
        s = list(shdrs[relplt]); s[7] = gotplt; shdrs[relplt] = tuple(s)

shstrndx = len(shdrs)
names_idx = len(names)
names += b".shstrtab\0"
shstr_off = len(out)
out += names
while len(out) % 4:
    out += b"\0"
shdrs.append((names_idx, 3, 0, 0, shstr_off, len(names), 0, 0, 1, 0))
shoff = len(out)
for s in shdrs:
    out += struct.pack("<10I", *s)
struct.pack_into("<I", out, 32, shoff)
struct.pack_into("<HHH", out, 46, 40, len(shdrs), shstrndx)
open(sys.argv[3], "wb").write(out)
print("written %d bytes, %d sections" % (len(out), len(shdrs)))
