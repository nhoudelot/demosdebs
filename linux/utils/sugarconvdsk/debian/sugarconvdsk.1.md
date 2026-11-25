% sugarconvdsk(1) SugarConvDsk 1.0.216 | User Commands
% Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-24

# NAME

sugarconvdsk - convert Amstrad CPC disk image formats

# SYNOPSIS

**sugarconvdsk** *source* [*destination*] [**-s=**_side_] [**-second=**_path_] [**-o=**_format_] [**-r**] [**-f=**_filter_]

**sugarconvdsk** **-cat=**_user_ [**-sort**] [**-l** | **-c** | **-col=**_x_**,**_y_] *source*

**sugarconvdsk** **-h** | **--help**

# DESCRIPTION

**sugarconvdsk** converts Amstrad CPC disk dump files between various formats.
It reads DSK, EDSK, HFE, IPF, SCP, CT-RAW and Kryoflux stream files, and
writes EDSK, HFE, IPF and SCP files.

Internally, every supported format is converted into an MFM-based
representation that handles weak bits, optional bits and multi-revolution
tracks, then written back in the chosen output format.

When **-cat** is not used, **sugarconvdsk** converts *source*. When **-cat**
is used, it only prints the CP/M directory of the disk image: *destination*
and all conversion options are ignored.

Options start with a single dash and their value is given after an equal
sign, without spaces. Option names are not case sensitive, but the format
names given to **-o** must be written in upper case.

# OPTIONS

## Conversion mode

**-s=**_side_
:   Keep only one side of the disk. *side* is **1** or **2**. By default,
    both sides are written when the output format supports it.

**-second=**_path_
:   Use the first side of the disk image *path* as the second side of the
    output. Only used when *source* is a single file.

**-o=**_format_
:   Output format, in upper case:

    **EDSK**
    :   Extended DSK (default; the file gets the **.DSK** extension).

    **HFE**
    :   HxC Floppy Emulator.

    **IPF**
    :   Interchangeable Preservation Format (CAPS/SPS).

    **SCP**
    :   SuperCard Pro flux image.

    An unknown format prints the usage and exits with an error.

**-r**
:   If *source* is a directory, also convert its subdirectories.

**-f=**_filter_
:   If *source* is a directory, only convert the files whose name matches
    *filter*. The wildcards **\*** and **?** are supported and the match is
    case sensitive; quote the filter so that the shell does not expand it.

## Catalog mode

**-cat=**_user_
:   Print the directory of the disk image for the CP/M *user* number, given
    in hexadecimal (**0** to **F**). Use **ALLUSERS** to list the files of
    all users. No conversion is done.

**-sort**
:   Sort the files in alphabetical order.

**-l**
:   Print one file per line, followed by the flag **H** for a hidden file
    and **R** for a read-only file (**-** otherwise).

**-c**
:   Print all the files on one line, each one followed by a semicolon.
    Ignored with **-l**.

**-col=**_x_**,**_y_
:   Print the files in *x* columns separated by *y* spaces (default: one
    column, 4 spaces). Ignored with **-l** or **-c**.

## General

**-h**, **--help**
:   Print a usage summary, including the formats supported by this build,
    and exit.

# OPERANDS

*source*
:   Disk image to read, or directory containing disk images. Supported
    input formats:

    **CTRAW** (CT-RAW), **DSK**, **EDSK** (Extended DSK), **HFE**, **IPF**,
    **SCP** (SuperCard Pro) and **KRYOFLUX** (Kryoflux stream files,
    *track00.0.raw*, *track00.1.raw*...).

    The format is detected from the content of the file, not from its
    extension.

*destination*
:   Output file name, **without extension**: the extension of the output
    format (**.DSK**, **.HFE**, **.IPF** or **.SCP**) is always appended.
    Without *destination*, the output is written next to *source*, with the
    same name and the new extension.

    If *source* is a directory, *destination* is the output directory and
    must end with a slash (**/**); each output file keeps the name of its
    source file.

# EXIT STATUS

**0**
:   Success, or help printed.

**1**
:   *source* was a Kryoflux stream file, converted with the other track
    files of the same dump.

**255**
:   Invalid arguments, missing *source*, or a disk image that cannot be
    read.

# EXAMPLES

Convert a DSK file to IPF, creating *output.IPF*:

    sugarconvdsk disk.dsk output -o=IPF

Convert the first side of a dump to HFE, next to the source file:

    sugarconvdsk game.scp -s=1 -o=HFE

Recursively convert all the **[CPC]\*.dsk** files of */dump* to IPF, in
*/result*:

    sugarconvdsk /dump /result/ -o=IPF -r '-f=[CPC]*.dsk'

Print the directory of a disk image for CP/M user 0:

    sugarconvdsk -cat=0 disk.dsk

Print the files of all users, sorted, one per line:

    sugarconvdsk -cat=ALLUSERS -sort -l disk.dsk

# BUGS

When *source* is a directory and *destination* does not end with a slash,
the last component of *destination* is replaced by the name of each source
file, so the files are written in its parent directory.

Report bugs to <https://github.com/Tom1975/SugarConvDsk/issues>.

# SEE ALSO

The upstream documentation in */usr/share/doc/sugarconvdsk/README.md*.

# AUTHORS

SugarConvDsk was written by Thomas Guillemin (Tom1975).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

SugarConvDsk is distributed under the MIT license.
