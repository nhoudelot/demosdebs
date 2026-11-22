% elfling-packer(1) Version 1.0 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Minas ^ Calodox
% 2026-11-22

# NAME

elfling-packer - compress or decompress a file with the elfling coder

# SYNOPSIS

**elfling-packer** *file*

**elfling-packer** *file***.pack**

# DESCRIPTION

**elfling-packer** compresses any file with the context-model arithmetic
coder of **elfling**(1), and decompresses it again. It is a test tool: it
shows how well some data would compress inside an intro, and checks that the
coder gives back the original data.

The mode depends on the file name:

- when the name does not contain **.pack**, *file* is compressed into
  *file***.pack**. The genetic search of the context models prints its
  progress, then the chosen configuration on the **Params:** line;
- when the name contains **.pack**, the file is decompressed into a file
  whose name ends with **.unpack** instead of **.pack**: **intro.pack**
  gives **intro.unpack**.

Output files are written next to the input file and overwritten without
warning. The compressed data cannot exceed 65526 bytes.

This program is installed as **packer** by the upstream Makefile. It is
renamed **elfling-packer** in Debian.

# OPTIONS

**elfling-packer** has no options.

# EXIT STATUS

**0**
:   The output file was written.

**1**
:   Missing argument, unreadable or invalid input file, data too large or
    output file that could not be written.

# EXAMPLES

Compress a file, decompress it and compare the result:

    elfling-packer intro.bin
    elfling-packer intro.bin.pack
    cmp intro.bin intro.bin.unpack

# FILES

*file***.pack**
:   Compressed file: the original size (32-bit little-endian), the number
    of contexts, their weights and masks, then the compressed data.

*file***.unpack**
:   Decompressed file.

# SEE ALSO

**elfling**(1)

# AUTHORS

elfling was written by Minas ^ Calodox. This manual page was written by
Nicolas HOUDELOT <nicolas@demosdebs.org> with Claude Opus 5.5, for the
Debian packaging.

# COPYRIGHT

Copyright 2014 Google Inc. elfling is distributed under the Apache License,
Version 2.0.
