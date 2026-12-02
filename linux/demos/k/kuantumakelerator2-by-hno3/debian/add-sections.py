#!/usr/bin/python3
# Copy an i386 ELF executable which has no section header table, and add a
# minimal one computed from its dynamic section, so that objdump and
# dpkg-shlibdeps can read the copy. The copy is only used to compute the
# dependencies, it is never installed.
# usage: add-sections.py <input> <output>
# Written by Claude Opus 5.5 <noreply@anthropic.com>, reviewed by Nicolas HOUDELOT.
import struct
import sys

out = bytearray(open(sys.argv[1], "rb").read())
(phoff,) = struct.unpack_from("<I", out, 28)
(phnum,) = struct.unpack_from("<H", out, 44)
phdrs = [struct.unpack_from("<8I", out, phoff + i * 32) for i in range(phnum)]


def v2o(va):
    for t, off, pva, pa, fs, ms, fl, al in phdrs:
        if t == 1 and pva <= va < pva + fs:
            return va - pva + off
    raise ValueError(hex(va))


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
nbucket, nchain = struct.unpack_from("<II", out, v2o(dyn[4]))

names = b"\0"
shdrs = [(0,) * 10]


def add(name, stype, flags, addr, size, link=0, info=0, align=4, entsize=0):
    global names
    shdrs.append((len(names), stype, flags, addr, v2o(addr), size, link, info,
                  align, entsize))
    names += name + b"\0"


A, W = 2, 1
DYNSYM, DYNSTR = 3, 4  # indexes fixed by the order below
add(b".interp", 1, A, interp[2], interp[4], align=1)
add(b".hash", 5, A, dyn[4], (2 + nbucket + nchain) * 4, link=DYNSYM, entsize=4)
add(b".dynsym", 11, A, dyn[6], nchain * 16, link=DYNSTR, info=1, entsize=16)
add(b".dynstr", 3, A, dyn[5], dyn[10], align=1)
add(b".gnu.version", 0x6fffffff, A, dyn[0x6ffffff0], nchain * 2,
    link=DYNSYM, align=2, entsize=2)

# walk the Verneed and Vernaux entries to get the size of the section
entry = end = dyn[0x6ffffffe]
for _ in range(dyn[0x6fffffff]):
    _v, cnt, _f, aux, following = struct.unpack_from("<HHIII", out, v2o(entry))
    a = entry + aux
    for _ in range(cnt):
        end = max(end, a + 16)
        a += struct.unpack_from("<I", out, v2o(a) + 12)[0]
    end = max(end, entry + 16)
    entry += following
add(b".gnu.version_r", 0x6ffffffe, A, dyn[0x6ffffffe], end - dyn[0x6ffffffe],
    link=DYNSTR, info=dyn[0x6fffffff])

add(b".rel.dyn", 9, A, dyn[17], dyn[18], link=DYNSYM, entsize=8)
add(b".rel.plt", 9, A, dyn[23], dyn[2], link=DYNSYM, entsize=8)
add(b".dynamic", 6, A | W, dynamic[2], dyn_size, link=DYNSTR, entsize=8)

shstrndx = len(shdrs)
shdrs.append((len(names), 3, 0, 0, len(out), len(names) + 10, 0, 0, 1, 0))
out += names + b".shstrtab\0"
out += b"\0" * (-len(out) % 4)
struct.pack_into("<I", out, 32, len(out))
struct.pack_into("<HHH", out, 46, 40, len(shdrs), shstrndx)
for s in shdrs:
    out += struct.pack("<10I", *s)
open(sys.argv[2], "wb").write(out)
