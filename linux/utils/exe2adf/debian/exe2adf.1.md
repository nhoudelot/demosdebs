% exe2adf(1) Version 0.3e | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Bonefish/Reality
% 2026-11-22

# NAME

exe2adf - create a bootable Amiga ADF floppy image from an executable

# SYNOPSIS

**exe2adf** *program*

**exe2adf** **-i** *program* [**-a** *image.adf*] [**-l** *label*]
[**-t** *readme.txt* [**-c**]] [**-k**] [**-w**] [**-p** *colors*]
[**-d** *directory*] [**-b** *bootblock*] [**-0**]

# DESCRIPTION

**exe2adf** writes an AmigaDOS executable (hunk format, usually named
*.exe* in the demoscene) to a new ADF (Amiga Disk File) image. The image
is a bootable double density floppy (880 KB, OFS file system). Its
*S/startup-sequence* starts the program at boot time, so the image can be
used directly in an Amiga emulator such as **fs-uae**(1), written to a real
floppy disk, or copied to a Gotek floppy emulator.

Optional features add a text file displayed before the program starts, an
80 column console, a custom console and pointer palette, a whole directory
tree, or a custom bootblock.

In the first form (quick mode), the image is named after the program with
the *.adf* extension: **exe2adf Demo.exe** creates *Demo.adf*.

When run without any argument, **exe2adf** prints its usage and examples.

**exe2adf** was written by Bonefish of the demo group Reality. This package
ships the upstream Linux binary, version 0.3e.

# OPTIONS

**-i** *program*, **\-\-input** *program*
:   AmigaDOS executable to put on the floppy. Mandatory, except in quick
    mode.

**-a** *image.adf*, **\-\-adf** *image.adf*
:   Name of the ADF image to create. An existing file is overwritten
    without warning. Default: *exe2adf_floppy.adf*.

**-l** *label*, **\-\-label** *label*
:   Volume name of the floppy. Quote it if it contains spaces.
    Default: *exe2adf*.

**-t** *readme.txt*, **\-\-txt** *readme.txt*
:   Text file displayed in the AmigaDOS console (with the **type** command,
    copied to *C/*) before the program starts.

**-c**, **\-\-cls**
:   Clear the screen before displaying the text file. Only useful with
    **\-\-txt**; it copies a small **cls** command to *C/*.

**-k**, **\-\-add21k**
:   Free 21 KB of memory before loading the rest of the floppy, by running
    an **add21k** command (copied to *C/*) at boot time.

**-w**, **\-\-wide**
:   Use an 80 column AmigaDOS console instead of the default 60 columns.
    A *devs/system-configuration* file is written to the floppy.

**-p** *colors*, **\-\-palette** *colors*
:   Set the AmigaDOS console palette, written to
    *devs/system-configuration*. *colors* is a comma separated list of up
    to seven 12-bit RGB values in hexadecimal (**000** to **fff**), in this
    order:

    1. background (mandatory)
    2. foreground (mandatory)
    3. minimise icon
    4. cursor
    5. mouse pointer main color
    6. mouse pointer shadow
    7. mouse pointer highlight

**-d** *directory*, **\-\-directory** *directory*
:   Copy the contents of *directory*, recursively, to the root of the
    floppy, next to the program. Useful for data files loaded by the
    program.

**-b** *bootblock*, **\-\-bootblock** *bootblock*
:   Install the given file as the bootblock of the floppy, instead of the
    standard AmigaDOS bootblock.

**-0**
:   After creating the image, print the sector allocation map of the
    floppy.

# EXAMPLES

Quick mode, creates *intro.adf*:

    exe2adf intro.exe

Name the image and the volume:

    exe2adf -i intro.exe -l myfloppy -a floppy.adf
    exe2adf --input intro.exe --label myfloppy --adf floppy.adf

Display a text file on a cleared screen, and free 21 KB before loading:

    exe2adf -i intro.exe -l myfloppy -t readme.txt -a floppy.adf -k -c

Console colors only:

    exe2adf -i intro.exe -t readme.txt -a floppy.adf -p 000,fff,00f,f0f

Console and mouse pointer colors:

    exe2adf -i intro.exe -t readme.txt -a floppy.adf \
            -p 000,fff,00f,f0f,888,444,fff

Add the data files of a demo:

    exe2adf -i demo.exe -d data -a demo.adf

# EXIT STATUS

**exe2adf** returns 0, even when it reports an error (see **BUGS**).

# BUGS

There is no **\-\-help** nor **\-\-version** option: run **exe2adf** without
any argument to read its usage. The version is printed in the first line
of every run.

The exit status is always 0, even when the input file does not exist.
A missing **\-\-txt** file is silently ignored.

**exe2adf** crashes (segmentation fault) when the ADF image cannot be
written, for instance in a missing or read-only directory.

The source code is not available, so these bugs cannot be fixed in the
Debian package.

# SEE ALSO

**fs-uae**(1)

<https://www.exe2adf.com/>

# AUTHORS

exe2adf was written by Bonefish/Reality.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

exe2adf is Copyright 2015-2017 Bonefish/Reality. It is a free download from
the upstream web site, which states no license.
