% IDSK(1) iDSK User Manual | iDSK 0.20
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-22

# NAME

iDSK - command-line editor for Amstrad CPC DSK disk images

# SYNOPSIS

**iDSK** *DSKfile* [*OPTION*]... [*file*]...

# DESCRIPTION

**iDSK** edits DSK disk image files, the virtual floppy disks used by
Amstrad CPC emulators. The files stored on the image use the AMSDOS format
(8+3 file names, user numbers, optional 128-byte AMSDOS header).

It lists the disk catalog, imports, exports and removes files, and creates
new empty images. It can also display BASIC programs (stored in a tokenized
format, not plain ASCII), text files and binary files as hexadecimal dumps,
and disassemble Z80 binary files. AMSDOS headers are added and removed as
needed.

The first argument that is not an option is the DSK image. Every other
argument is a file to process with the selected operation. When no
operation is given, **iDSK** lists the catalog, as with **-l**. When the
image is missing, **iDSK** prints a short help and exits.

Progress messages are written on the standard error; catalogs and file
listings on the standard output.

# OPTIONS

## Disk operations

**-l**, **\--list**
:   List the disk catalog: name, extension and user number of each file.
    This is the default operation.

**-n**, **\--new**
:   Create a new empty DSK image (data format: 42 tracks of 9 sectors,
    first sector &C1). An existing file is overwritten.

**-i**, **\--import** *file*
:   Import *file* into the image. The AMSDOS name is made from the last
    component of the path (8+3 characters). The catalog is printed after
    the import.

**-g**, **\--get** *file*
:   Export *file* from the image. It is written under the same name, in
    the current directory, or at the given path if *file* contains one.

**-r**, **\--remove** *file*
:   Remove *file* from the image.

## Import settings (used with **-i**)

**-t**, **\--type** *type*
:   File type. **0** (ASCII): an AMSDOS header present in the file is
    removed. **1** (binary, default): an AMSDOS header is created when the
    file has none; a file that already has one keeps it.

**-c**, **\--load** *address*
:   Loading address of a binary file, in hexadecimal (for example
    **4000**). Implies **-t 1**.

**-e**, **\--exec** *address*
:   Execution address of a binary file, in hexadecimal (for example
    **C000**). Implies **-t 1**.

**-u**, **\--user** *number*
:   User number of the imported file (default **0**).

**-o**, **\--write-protect**
:   Mark the imported file as read-only.

**-s**, **\--system**
:   Mark the imported file as a system (hidden) file.

**-f**, **\--force**
:   Replace a file that already exists in the image without asking.
    Without this option, **iDSK** asks for a confirmation (Y/N) on the
    standard input.

## Display and analysis

**-b**, **\--basic** *file*
:   List a tokenized Locomotive BASIC program.

**-p**, **\--split-lines**
:   With **-b**, split the lines longer than 80 characters.

**-a**, **\--ascii** *file*
:   Display a text file.

**-h**, **\--hex** *file*
:   Display a file as a hexadecimal dump with its ASCII characters.

**-z**, **\--disassemble** *file*
:   Disassemble a Z80 binary file.

**-d**, **\--dams** *file*
:   List a DAMS assembler source file. Not implemented yet: **iDSK** only
    prints a message.

# EXIT STATUS

**0**
:   Success, or help printed because no DSK image was given.

**1**
:   Unknown option, unreadable or unsupported image, file not found in the
    image, or file that cannot be written.

# EXAMPLES

Create a new empty disk image:

    iDSK floppy.dsk -n

List the contents of a disk image:

    iDSK floppy.dsk -l

Import a binary file loaded at &4000 and started at &4000, replacing the
existing copy:

    iDSK floppy.dsk -i myprog.bin -t 1 -c 4000 -e 4000 -f

Import a text file:

    iDSK floppy.dsk -i readme.txt -t 0

Export a file from a disk image:

    iDSK floppy.dsk -g myprog.bas

List a BASIC program, splitting long lines:

    iDSK floppy.dsk -b myprog.bas -p

# BUGS

The DAMS listing (**-d**) is not implemented.

Only the data format is created by **-n**. Only single-sided images with
9 sectors per track (data, system or IBM format) and 64 directory entries
are supported. AMSDOS headers cannot be created for binary files of 64 KiB
or more.

Please report bugs at <https://github.com/cpcsdk/idsk/issues>.

# SEE ALSO

**cap32**(6)

# AUTHORS

**iDSK** was written by Jérôme Le Saux (Sid, from IMPACT) and is maintained
by Adrien Destugues (PulkoMandy, from the Shinra Team), with contributions
from Colin Pitrat, Thomas Bernard and Romain Giot. It includes code from
CPCemu by Marco Vieth and Rainer Loritz, and from ManageDSK by Ludovic
Deplanque (Demoniak).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

**iDSK** is distributed under the terms of the MIT (Expat) license.
