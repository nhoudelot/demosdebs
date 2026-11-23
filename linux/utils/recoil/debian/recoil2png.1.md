% recoil2png(1) Version 7.0.0 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-23

## NAME

**recoil2png** - convert retro computer pictures to PNG

## SYNOPSIS

**recoil2png** [*options*] *inputfile* [[*options*] *inputfile* ...]

## DESCRIPTION

**recoil2png** converts pictures in native formats of vintage computers to
the PNG format. It is part of RECOIL (Retro Computer Image Library).
If several input files are given, each one is converted separately.

It recognizes over 500 formats native to the following computers: Amiga,
Amstrad CPC, Apple II, Atari 8-bit, Atari Portfolio, Atari ST/TT/Falcon,
BBC Micro, Commodore VIC-20, Commodore 64, Commodore 16/116/Plus4,
Commodore 128, Electronika BK, FM Towns, HP 48, Macintosh 128K, MSX,
NEC PC-80/88/98, Oric, Psion Series 3, SAM Coupe, Sharp X68000, Tandy 1000,
Timex 2048, TRS-80, TRS-80 Color Computer, Vector-06C, ZX81 and ZX Spectrum.
See <https://recoil.sourceforge.net/formats.html> for the full list.

The format is chosen from the filename extension, so input files must have
the extension that matches their format.

Some pictures are made of several files: they must share their name and
only differ by their extensions. Only pass the name of the "main" file.

Options are processed from left to right: an option only applies to the
input files that follow it.

## OPTIONS

**-o** *file*, **\--output**=*file*
:   Write the PNG picture to *file*. This option only applies to the next
    input file. Without it, the name of the input file is reused, with its
    extension replaced by **.png**.

**\--pal**
:   Emulate the PAL video standard if applicable. This is the default.

**\--ntsc**
:   Emulate the NTSC video standard if applicable.

**-p** *file*, **\--palette**=*file*
:   Use the RGB palette in *file* for Atari 8-bit, Commodore 64 or
    Commodore 16/116/Plus4 pictures. Atari 8-bit palette files must be 768
    bytes long, with the **.act** or **.pal** extension. Commodore 64 and 16
    palette files must be text files in the VICE palette format, with the
    **.vpl** extension.

**-h**, **\--help**
:   Display a help message.

**-v**, **\--version**
:   Display version information.

## EXIT STATUS

**0** if all the files were converted, **1** if a file could not be read,
decoded or written, if an option is unknown, or if no input file is given.

## EXAMPLES

Convert a Degas Elite picture to *picture.png*:

    recoil2png picture.pi1

Convert an Atari 8-bit picture with NTSC colors and choose the output name:

    recoil2png --ntsc -o title.png title.mic

## SEE ALSO

**gimp**(1), <https://recoil.sourceforge.net/>

## AUTHORS

RECOIL was written by Piotr Fusik \<fox@scene.pl\>.

This manual page was written by Claude Opus 5.5 \<noreply@anthropic.com\>
for the Debian package, and reviewed by Nicolas HOUDELOT
\<nicolas@demosdebs.org\>.

## COPYRIGHT

Copyright (C) 2009-2026 Piotr Fusik.

RECOIL is licensed under the MIT License.
