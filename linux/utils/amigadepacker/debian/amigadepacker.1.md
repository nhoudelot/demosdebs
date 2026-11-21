% AMIGADEPACKER(1) amigadepacker 0.04 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Heikki Orsila <heikki.orsila@iki.fi>
% 2026-11-21

# NAME

amigadepacker - unpack files compressed with Amiga packers

# SYNOPSIS

**amigadepacker** [**-p**] [*FILE*...]

**amigadepacker** **-c** [**-p**] [*FILE*]

**amigadepacker** **-o** *OUTFILE* [**-p**] [*FILE*]

**amigadepacker** **-h** | **-v**

# DESCRIPTION

**amigadepacker** unpacks files compressed with the following Amiga packers:

**PowerPacker** (PP20 and encrypted PX20)
:   A popular packer of the Amiga era, widely used for music modules.

**XPK SQSH**
:   The squash method of the XPK (eXternal PacKer) library.

**MMCMP**
:   Music module compression, identified by the "ziRCONia" signature.

**StoneCracker 4.04** (S404)
:   A packer from the Amiga demoscene.

The format is detected from the content of the file, not from its name.
Among other things, the tool is useful to play packed Amiga music modules
with **uade123**(1).

If no *FILE* is given, the packed data is read from standard input and the
unpacked data is written to standard output.

If one or more *FILE*s are given, each file is unpacked in place: the
unpacked data is written to a temporary file in the same directory, which
then replaces the packed file. The file keeps its permissions. Files that
are not in a supported format are left untouched.

With **-c** or **-o**, only one *FILE* can be given, and it is not modified.

**amigadepacker** can also decrypt encrypted PowerPacker files (PX20) by
trying every possible key. This takes from a few seconds to about one hour.

# OPTIONS

**-c**, **\-\-stdout**
:   Write the unpacked data to standard output instead of replacing *FILE*.
    Cannot be used together with **-o**.

**-h**, **\-\-help**
:   Show a short help and exit.

**-o** *OUTFILE*, **\-\-output-file**=*OUTFILE*
:   Write the unpacked data to *OUTFILE* instead of replacing *FILE*.
    *OUTFILE* is removed if unpacking fails.

**-p**, **\-\-pretend**
:   Do not unpack anything. Print the name and the format of every packed
    file on standard error. Useful to search for packed files.

**-v**, **\-\-version**
:   Show the version and exit.

The name and the format of each packed file are always printed on standard
error.

# EXIT STATUS

**0**
:   All files were unpacked, or **-p**, **-h** or **-v** was given with valid
    arguments.

**1**
:   At least one file was not in a supported format, was corrupted or could
    not be written, or the options were invalid.

# EXAMPLES

Unpack a file in place:

    amigadepacker mod.foo

Unpack from standard input to standard output:

    amigadepacker < mod.foo > mod.foo.unpacked

Unpack to another file, keeping the packed one:

    amigadepacker -o mod.foo.unpacked mod.foo

Find all packed files under a directory without unpacking them:

    find /path/ -type f -print0 | xargs -0 amigadepacker --pretend --

# BUGS

Corrupted files are detected only when the format allows it: a damaged
file may unpack without error into wrong data.

Report bugs in the program to <https://gitlab.com/heikkiorsila/amigadepacker/-/issues>.

# SEE ALSO

**uade123**(1), **lha**(1), **unadf**(1), **unlzx**(1), **xdms**(1)

# COPYRIGHT

**amigadepacker** is Copyright (C) 2005-2008 Heikki Orsila, and is distributed
under the terms of the GNU General Public License, version 2 or later.

- XPK SQSH decruncher by Bert Jahn, with changes by Claudio Matsuoka and
  Sipos Attila (GPL).
- MMCMP decruncher by Olivier Lapicque, with changes by Claudio Matsuoka
  (GPL version 2 or later).
- PowerPacker decruncher and decrypter by Stuart Caie (public domain).
- StoneCracker S404 decruncher by Jouni "Mr.Spiv" Korhonen (public domain).

This manual page was written for the Debian project.
