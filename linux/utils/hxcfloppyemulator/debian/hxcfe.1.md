% hxcfe(1) Version 2.17.1.1 | User Commands
% Jean-François DEL NERO; Nicolas HOUDELOT <nicolas@demosdebs.org>; Claude Opus 5.5
% 2026-11-22

# NAME

hxcfe - command-line floppy disk image converter and USB HxC floppy server

# SYNOPSIS

**hxcfe** [**-verbose**] **-finput:**[*file*]{} [**-ifmode:**[*INTERFACE_MODE*]{}] [**-uselayout:**[*DISKLAYOUT*]{}] **-conv:**[*FORMAT*]{} **-foutput:**[*file*]{} [**-reffile:**[*file*]{}] [**-conv:**[*FORMAT*]{} **-foutput:**[*file*]{} ...]

**hxcfe** **-finput:**[*file*]{} {**-infos** | **-list** | **-getfile:**[*path*]{} | **-putfile:**[*file*]{}}

**hxcfe** **-finput:**[*file*]{} [**-uselayout:**[*DISKLAYOUT*]{}] [**-ifmode:**[*INTERFACE_MODE*]{}] [**-singlestep** | **-doublestep**] **-usb:**[*DRIVE*]{}

**hxcfe** {**-modulelist** | **-rawlist** | **-interfacelist** | **-script:**[*file*]{} | **-help** | **-license**}

# DESCRIPTION

**hxcfe** is the command-line companion of the HxC Floppy Emulator hardware.
It gives access to the **libhxcfe** library: it converts floppy disk images
between many formats (HFE, ADF, IMG, DSK, IPF, SCP, KryoFlux streams, and
more than 190 loaders and writers), creates images from raw disk layouts,
lists, extracts or adds files in DOS/FAT and AmigaDOS images, and drives a USB
HxC Floppy Emulator as a floppy image server.

Options start with a single dash. An option that takes a value is written
**-option:**[*value*]{}, without spaces around the colon. Quote the value if it
contains spaces.

Several **-conv**/**-foutput** pairs may be given in one command to write
several output formats at once. Each **-foutput** (and **-reffile**) applies
to the **-conv** that precedes it.

# OPTIONS

## Information

**-help**
:   Display a summary of the options and usage examples.

**-license**
:   Print the full license text.

**-verbose**
:   Print the messages of the library while working.

**-modulelist**
:   List the supported image formats (the _FORMAT_ identifiers), with their
    access mode (R = read, W = write), description and file extension.

**-rawlist**
:   List the raw disk layouts (the _DISKLAYOUT_ identifiers).

**-interfacelist**
:   List the floppy interface modes (the _INTERFACE_MODE_ identifiers).

**-infos**
:   Print information about the input image: detected format, interface
    mode, number of tracks and sides.

## Conversion

**-finput:**[*file*]{}
:   Input floppy image or flux stream file.

**-conv:**[*FORMAT*]{}
:   Convert the input image to _FORMAT_. See **-modulelist** for the valid
    values (for example HXC_HFE, AMIGA_ADF, ATARIST_ST, RAW_LOADER,
    BMP_DISK_IMAGE).

**-foutput:**[*file*]{}
:   Output file of the preceding **-conv**.

**-reffile:**[*file*]{}
:   Sector-to-sector copy mode, used with **-conv**: _file_ is a reference
    image that gives the track layout, and its sectors are replaced by the
    sectors of the input image.

**-uselayout:**[*DISKLAYOUT*]{}
:   Read the input file as a raw sector dump with the layout _DISKLAYOUT_
    (see **-rawlist**). Without **-finput**, an empty formatted disk is
    created with this layout.

**-ifmode:**[*INTERFACE_MODE*]{}
:   Floppy interface mode stored in the output image or used by the USB
    emulator (see **-interfacelist**).

**-singlestep**
:   USB emulator: force the single step mode. Flux streams: load all the
    tracks of the dump.

**-doublestep**
:   USB emulator: force the double step mode. Flux streams: load only the
    even tracks of the dump (40-track disk dumped with an 80-track drive).

**-hfedoublestep**
:   Set the double step flag in the exported HFE files.

## Files inside an image

**-list**
:   List the content of the file system (DOS/FAT, AmigaDOS...) of the input
    image.

**-getfile:**[*path*]{}
:   Extract the file _path_ from the input image. The file is written in the
    current directory, under its base name.

**-putfile:**[*file*]{}
:   Copy the local _file_ into the input image.

## USB HxC Floppy Emulator

**-usb:**[*DRIVE*]{}
:   Start the USB HxC Floppy Emulator with the input image (or the
    **-uselayout** disk). _DRIVE_ is the drive select line, a single digit
    (0 to 3 for DS0 to DS3). The program then serves the image until it is
    interrupted.

## Scripts

**-script:**[*file*]{}
:   Execute the libhxcfe script _file_ (one command per line, for example
    **set** _VARIABLE_ _value_).

# FILES

*config.script*, *laststate.script*
:   Scripts executed by libhxcfe at startup when they are present in the
    current directory. They can set the library variables (see
    **-script**).

# EXIT STATUS

**hxcfe** returns 255 when the **-ifmode** value is unknown or when the
source image or disk layout of a **-conv** cannot be loaded, and 0 in the
other cases, including most errors: check its output.

# EXAMPLES

Convert a disk image to HFE:

    hxcfe -finput:"input.img" -conv:HXC_HFE -foutput:"output.hfe"

Convert a disk image to HFE and to a BMP picture of the tracks in one pass:

    hxcfe -finput:"input.img" -conv:HXC_HFE -foutput:"output.hfe" \
          -conv:BMP_DISK_IMAGE -foutput:"output.bmp"

Convert a raw dump to HFE with a specific disk layout:

    hxcfe -finput:"input.img" -uselayout:PUMA_ROBOT_DD_640KB \
          -conv:HXC_HFE -foutput:"output.hfe"

Create an empty HFE image from a disk layout:

    hxcfe -uselayout:PUMA_ROBOT_DD_640KB -conv:HXC_HFE -foutput:"output.hfe"

Sector-to-sector copy into a reference image:

    hxcfe -finput:"input.hfe" -conv:HXC_HFE -foutput:"output.hfe" \
          -reffile:"reference.hfe"

List an Amiga disk and extract a file from it:

    hxcfe -finput:"workbench.adf" -list
    hxcfe -finput:"workbench.adf" -getfile:"/s/startup-sequence"

Serve an image to the USB HxC Floppy Emulator on drive 0:

    hxcfe -finput:"game.hfe" -usb:0

# BUGS

Report bugs at <https://github.com/jfdelnero/HxCFloppyEmulator/issues>.

# SEE ALSO

**hxcfloppyemulator**(1)

Project website: <https://hxc2001.com>

# AUTHORS

HxCFloppyEmulator is written by Jean-François DEL NERO <hxc2001@hxc2001.com>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (C) 2006-2026 Jean-François DEL NERO / HxC2001.
License GPLv2+: GNU GPL version 2 or later <https://www.gnu.org/licenses/gpl-2.0.html>.
