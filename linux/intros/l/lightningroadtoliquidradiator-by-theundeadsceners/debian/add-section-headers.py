#!/usr/bin/python3
# Add a minimal section header table to an x86-64 ELF executable that has
# none (lr2lr was linked by hand and sstripped), computed from its program
# headers and dynamic section (.interp, .note, .gnu.hash, .dynsym, .dynstr,
# .gnu.version*, .rela.*, .dynamic, .got.plt, .init_array, .fini_array),
# so that objdump, dpkg-shlibdeps and lintian can read it. The loaded bytes
# are not modified: the table is only appended at the end of the file.
# usage: add-section-headers.py <input> <output>
# Written by Claude Opus 5.5 <noreply@anthropic.com>, reviewed by Nicolas HOUDELOT.
import struct
import sys

out = bytearray(open(sys.argv[1], "rb").read())
if out[:4] != b"\x7fELF" or out[4] != 2 or out[5] != 1:
    sys.exit("not a little-endian ELF64 file")
(shoff,) = struct.unpack_from("<Q", out, 0x28)
if shoff:
    sys.exit("the file already has a section header table")
(phoff,) = struct.unpack_from("<Q", out, 0x20)
phentsize, phnum = struct.unpack_from("<HH", out, 0x36)

# p_type, p_flags, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align
phdrs = [struct.unpack_from("<IIQQQQQQ", out, phoff + i * phentsize)
         for i in range(phnum)]
loads = [p for p in phdrs if p[0] == 1]


def v2o(va):
    for p in loads:
        if p[3] <= va < p[3] + p[5]:
            return va - p[3] + p[2]
    raise ValueError(hex(va))


def u32(va, n=0):
    return struct.unpack_from("<I", out, v2o(va) + 4 * n)[0]


def phdr(ptype):
    return next((p for p in phdrs if p[0] == ptype), None)


dynamic = phdr(2)
dyn = {}
o = dynamic[2]
while True:
    tag, val = struct.unpack_from("<qQ", out, o)
    o += 16
    if tag == 0:
        break
    dyn.setdefault(tag, val)
dyn_size = o - dynamic[2]

# Number of dynamic symbols, from DT_GNU_HASH (or DT_HASH)
if 0x6ffffef5 in dyn:
    gh = dyn[0x6ffffef5]
    nbuckets, symoffset, bloom_size, _ = (u32(gh, i) for i in range(4))
    buckets_va = gh + 16 + 8 * bloom_size
    last = max([symoffset] + [u32(buckets_va, i) for i in range(nbuckets)])
    chain_va = buckets_va + 4 * nbuckets
    if last >= symoffset:
        while not u32(chain_va, last - symoffset) & 1:
            last += 1
    nsyms = last + 1
    gnu_hash_size = chain_va + 4 * (nsyms - symoffset) - gh
else:
    nsyms = u32(dyn[4], 1)

names = b"\0"
shdrs = [(0,) * 10]
A, W, INFO_LINK = 2, 1, 0x40


def add(name, stype, flags, addr, sz, link=0, info=0, align=8, entsize=0):
    global names
    shdrs.append((len(names), stype, flags, addr, v2o(addr), sz, link, info,
                  align, entsize))
    names += name + b"\0"
    return len(shdrs) - 1


interp = phdr(3)
if interp:
    add(b".interp", 1, A, interp[3], interp[5], align=1)
note = phdr(4)
if note:
    add(b".note", 7, A, note[3], note[5], align=4)
DYNSYM, DYNSTR = len(shdrs) + 1, len(shdrs) + 2   # order of the next adds
if 0x6ffffef5 in dyn:
    add(b".gnu.hash", 0x6ffffff6, A, dyn[0x6ffffef5], gnu_hash_size,
        link=DYNSYM)
else:
    add(b".hash", 5, A, dyn[4], (2 + u32(dyn[4]) + nsyms) * 4, link=DYNSYM,
        align=4, entsize=4)
add(b".dynsym", 11, A, dyn[6], nsyms * 24, link=DYNSTR, info=1, entsize=24)
add(b".dynstr", 3, A, dyn[5], dyn[10], align=1)
if 0x6ffffff0 in dyn:                       # DT_VERSYM
    add(b".gnu.version", 0x6fffffff, A, dyn[0x6ffffff0], nsyms * 2,
        link=DYNSYM, align=2, entsize=2)
if 0x6ffffffe in dyn:                       # DT_VERNEED, DT_VERNEEDNUM
    vn = e = end = dyn[0x6ffffffe]
    count = dyn[0x6fffffff]
    for _ in range(count):
        vn_version, vn_cnt, vn_file, vn_aux, vn_next = \
            struct.unpack_from("<HHIII", out, v2o(e))
        a = e + vn_aux
        for _ in range(vn_cnt):
            vna_next = struct.unpack_from("<IHHII", out, v2o(a))[4]
            end = max(end, a + 16)
            a += vna_next
        end = max(end, e + 16)
        e += vn_next
    add(b".gnu.version_r", 0x6ffffffe, A, vn, end - vn, link=DYNSTR,
        info=count)
if 7 in dyn and dyn.get(8):                 # DT_RELA, DT_RELASZ
    add(b".rela.dyn", 4, A, dyn[7], dyn[8], link=DYNSYM, entsize=24)
relplt = None
if 23 in dyn:                               # DT_JMPREL, DT_PLTRELSZ
    relplt = add(b".rela.plt", 4, A | INFO_LINK, dyn[23], dyn[2],
                 link=DYNSYM, entsize=24)
if 25 in dyn:                               # DT_INIT_ARRAY(SZ)
    add(b".init_array", 14, A | W, dyn[25], dyn[27], entsize=8)
if 26 in dyn:                               # DT_FINI_ARRAY(SZ)
    add(b".fini_array", 15, A | W, dyn[26], dyn[28], entsize=8)
add(b".dynamic", 6, A | W, dynamic[3], dyn_size, link=DYNSTR, entsize=16)
if 3 in dyn:                                # DT_PLTGOT
    gotplt = add(b".got.plt", 1, A | W, dyn[3],
                 8 * (3 + dyn.get(2, 0) // 24), entsize=8)
    if relplt:
        s = list(shdrs[relplt])
        s[7] = gotplt
        shdrs[relplt] = tuple(s)

shstrndx = len(shdrs)
shdrs.append((len(names), 3, 0, 0, len(out), len(names) + 10, 0, 0, 1, 0))
names += b".shstrtab\0"
out += names
while len(out) % 8:
    out += b"\0"
shoff = len(out)
for s in shdrs:
    out += struct.pack("<IIQQQQIIQQ", *s)
struct.pack_into("<Q", out, 0x28, shoff)
struct.pack_into("<HHH", out, 0x3a, 64, len(shdrs), shstrndx)
open(sys.argv[2], "wb").write(out)
print("%s: %d dynamic symbols, %d sections" % (sys.argv[2], nsyms, len(shdrs)))
