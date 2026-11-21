% analyze-x86(1) Version 1.0+git20181231 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alexey Shvetsov,Ivan Shapovalov
% 2026-11-21

# NAME

analyze-x86 - guess the minimum x86 instruction set used by a binary

# SYNOPSIS

**analyze-x86** *binary*

# DESCRIPTION

**analyze-x86** disassembles an x86 or x86-64 ELF executable or library with
**objdump**(1), and counts how many of its instructions belong to each x86
instruction set extension. The result shows which CPU features the binary
really uses, and therefore the oldest processor able to run it.

Each instruction is counted in the first class that contains it, in the order
listed below. Only instructions explicitly present in the code are seen: a
program that selects its code path at run time (with **cpuid**) can contain
instructions that are never executed on an older processor.

# OPTIONS

**analyze-x86** has no option. It expects exactly one argument:

*binary*
:   Path of the x86 or x86-64 file to analyse. Any file name is accepted,
    including names with spaces, quotes or a leading dash.

# OUTPUT

Each line of the standard output is made of three fields separated by tabs:

    binary<TAB>class<TAB>count

*binary* is the path given on the command line, *class* is one of the
instruction classes below, and *count* is the number of instructions of this
class. Only classes with a non-zero count are printed. A last line, with the
class **total**, gives the number of instructions disassembled.

The recognised classes, in detection order, are:
**cpuid**, **nop**, **call**, **i486**, **i586**, **i686**, **3dnow!**,
**3dnowext**, **mmx**, **sse**, **sse2**, **sse3**, **ssse3**, **sse4.1**,
**sse4.2**, **sse4a**, **aes**, **pclmul**, **avx** and **avx2**.

Error messages, including those of **objdump**(1), go to the standard error.

# ENVIRONMENT

**OBJDUMP**
:   Program used to disassemble the binary. When it is not set,
    **x86_64-linux-gnu-objdump** is tried first, then **objdump**. On a
    non-x86 host (arm64, armhf, riscv64...), the native **objdump** cannot
    disassemble x86 code: the package therefore depends on
    **binutils-x86-64-linux-gnu** or **binutils-multiarch**.

**PATH**
:   Searched for the **objdump** program.

# EXIT STATUS

**0**
:   Success. Nothing is printed when the file contains no instruction.

**1**
:   Wrong number of arguments, **objdump**(1) cannot be started, or it failed
    (missing or unreadable file, unknown format, non-x86 architecture).

# EXAMPLES

Analyse a system program:

    analyze-x86 /usr/bin/ls

List the programs of a directory that use AVX2, the most demanding first:

    for f in /usr/bin/*; do analyze-x86 "$f" 2>/dev/null; done \
        | awk -F'\t' '$2=="avx2" {print $3, $1}' | sort -rn | head

Analyse an x86 binary from an arm64 machine with the multiarch objdump:

    OBJDUMP=objdump analyze-x86 game.x86_64

# BUGS

Instructions newer than AVX2 (FMA, AVX-512, AMX...) are not recognised and are
only counted in the total.

Report upstream bugs at <https://github.com/alexxy/analyze-x86/issues>.

# SEE ALSO

**objdump**(1), **readelf**(1), **file**(1)

# AUTHORS

Meya Argenta <fierevere@ya.ru> wrote the original program in 2010. It was then
maintained by Alexey Shvetsov <alexxy@gentoo.org> and rewritten by Ivan
Shapovalov <intelfx@intelfx.name>.

This manual page was written by Nicolas HOUDELOT <nicolas@demosdebs.org> with
Claude Opus 5.5, for the Debian packaging.

# COPYRIGHT

Copyright 2010 Meya Argenta, 2012 Alexey Shvetsov, 2016 Ivan Shapovalov.

This program is free software; you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation; either version 2 of the License, or (at your option) any later
version.
