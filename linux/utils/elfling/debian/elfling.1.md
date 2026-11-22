% elfling(1) Version 1.0 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Minas ^ Calodox
% 2026-11-22

# NAME

elfling - compressing linker for Linux 4k and 64k intros

# SYNOPSIS

**elfling** [**-o***output*] [**-c***params*] [**-l***library*]... [**-f***flag*]... *file.o*

# DESCRIPTION

**elfling** is a context-modeling compressing linker in the spirit of
**Crinkler**, the compressing linker of the Windows demoscene. It transforms a
single relocatable ELF object file (*.o*) into a minimal self-decompressing ELF
executable, for intros where every byte counts.

**elfling** reads an i386 or x86-64 object file, lays out its sections, applies
the relocations, builds an import jump table whose entries are resolved by
hash at run time, then compresses the result with an adaptive arithmetic
coder. The context models used by the coder are chosen by a genetic search,
whose progress is printed on standard output. The output file is made of a
small uncompressed loader stub followed by the compressed code and data.

**elfling** runs on any architecture, but always generates i386 or x86-64
executables, depending on the architecture of the input object file.

## Input object file

- The entry point is the **\_start** symbol. There is no C runtime: **\_start**
  must never return and has to end the program itself, for example with the
  **exit** system call.
- Only one object file is linked. Build the whole intro as a single
  compilation unit.
- Position-independent code is not supported for i386 objects: compile them
  with **-fno-pic** (most distributions enable PIE by default).
- The uncompressed linked image must not exceed 64 KiB.

## Generated executable

The executable is loaded at address 0x08000000 and always requests
**libGL.so.1** and **libSDL-1.2.so.0** (which also pulls in the C library);
all imported functions are looked up in these libraries and their
dependencies. Running it requires these libraries for the architecture of
the executable, for example the **:i386** packages on an amd64 system. The
output file is not made executable: use **chmod**(1).

# OPTIONS

Option values are attached to the option letter, without any space:
**-o***output*, not **-o** *output*. When an option is given several
times, only the first value in alphabetical order is used. Unknown options
are silently ignored.

**-o***output*
:   Write the compressed executable to *output*. Default: **c.out**.

**-c***params*
:   Seed the genetic search with the context model configuration *params*,
    a hexadecimal string: the number of contexts on two digits, then for
    each context its weight and its context mask, on two digits each. The
    loader stub uses 8 contexts, so *params* must start with **08** and be
    34 digits long. The best configuration found is printed at the end of
    each run on the **Params:** line, and can be given back to **-c** to
    start the next run from it.
    Example: **-c0801010205070b0b0734273ac30403158d**

**-l***library*
:   Shared library to link with (for example **-llibc.so.6**). This option is
    accepted for compatibility but currently ignored: the generated
    executable always loads **libGL.so.1** and **libSDL-1.2.so.0**.

**-f***flag*
:   Enable a flag. Recognized flags:

    **-fverbose**
    :   Print details about the loaded sections, the imports and the
        relocations.

    **-fdump**
    :   Also write the uncompressed linked image to *output***.raw**
        (Debian addition: this image used to be written unconditionally to
        **test/tmp**).

# OUTPUT

**elfling** prints its progress on standard output:

**Arch: i386** or **Arch: x86\_64**
:   Architecture of the input object file.

**Section** *name* **@** *offset*
:   Offset of each section in the linked image.

**I[***iteration***,***rank***]:** *size* *weight***\****mask*...
:   Best compressed sizes found by the genetic search.

**Params:** *params*
:   Best context model configuration, to be reused with **-c**.

**Wrote** *N* **bytes**
:   Size of the final executable.

# EXIT STATUS

**0**
:   The executable was written.

**1**
:   No input file, unreadable or unsupported input, compression error or
    output file that could not be written.

# EXAMPLES

Build and compress a 32-bit SDL/OpenGL intro:

    gcc -m32 -fno-pic -Os -fomit-frame-pointer -fno-exceptions \
        -ffast-math -fsingle-precision-constant -c intro.c -o intro.o
    elfling intro.o -ointro
    chmod 755 intro

Build a 64-bit intro, starting the search from known parameters, and keep
the uncompressed image in **intro.raw**:

    gcc -Os -fomit-frame-pointer -fno-exceptions -c intro.c -o intro.o
    elfling intro.o -ointro -c080101020503070bc303c9361704030a2b -fdump
    chmod 755 intro

# FILES

*output***.raw**
:   Uncompressed linked image, written only with **-fdump**.

# BUGS

- Only one input object file can be linked.
- The **-l** options are ignored; SDL 1.2 and OpenGL are always loaded.
- Some relocation types or unusual section layouts are not supported and are
  reported as **Unknown type** or **Unknown section**.
- An import that cannot be found in the loaded libraries makes the generated
  executable crash at start-up.

Report upstream bugs at **https://github.com/google/elfling/issues**.

# SEE ALSO

**elfling-packer**(1), **gcc**(1), **ld**(1), **nasm**(1), **readelf**(1)

# AUTHORS

elfling was written by Minas ^ Calodox. This manual page was written by
Nicolas HOUDELOT <nicolas@demosdebs.org> with Claude Opus 5.5, for the
Debian packaging.

# COPYRIGHT

Copyright 2014 Google Inc. elfling is distributed under the Apache License,
Version 2.0.
