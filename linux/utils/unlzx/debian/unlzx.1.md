% UNLZX(1) unlzx 2.1 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-25

# NAME

unlzx - extract or list files from Amiga LZX archives

# SYNOPSIS

**unlzx** [**-v**|**-x**] [**-c**] [*archive* ...]

**unlzx** **-h**|**-V**

# DESCRIPTION

**unlzx** extracts or lists the contents of LZX archives, the archive
format of the LZX archiver written for the Amiga by Jonathan Forbes and
Tomi Poutanen.

LZX is a lossless compression format based on the LZ77 algorithm with
Huffman coding. An archive is made of entries that are either stored
(uncompressed) or packed. Several consecutive entries can be merged into a
single packed block, which improves the compression of small files.

Files are extracted into the current directory. Sub-directories stored in
the archive are created when needed, and each extracted file gets the
modification time stored in the archive. Every file is checked against the
CRC-32 checksum stored in its header: **crc good** or **crc bad** is
printed after its name. A bad checksum is reported but does not stop the
extraction of the following files.

For safety, leading slashes are removed from the stored names, and entries
whose path contains a **..** component are not written (their data is still
decoded and checked).

Without any option, **unlzx** extracts the archives (**-x**). When several
archives are given, they are processed one after the other.

# OPTIONS

**-c**, **\--stdin**
:   Read an archive from standard input. It is processed before the
    archives named on the command line, if any.

**-v**, **\--list**
:   List the contents of the archives without extracting anything: unpacked
    and packed sizes, timestamp in RFC 3339 format (local time with its UTC
    offset), Amiga protection bits (**hsparwed**), name and comment. Packed
    sizes of merged entries are shown as **n/a**, followed by a **Merged**
    line giving the total of the block.

**-x**, **\--extract**
:   Extract the files into the current directory. This is the default mode.

**-h**, **\--help**
:   Show a short help and exit.

**-V**, **\--version**
:   Show the version and exit.

# EXIT STATUS

**0**
:   All archives were processed successfully.

**1**
:   At least one archive could not be read or processed (missing file,
    not an LZX archive, corrupt header or data, I/O error).

**2**
:   Invalid usage (unknown option or no archive given).

# EXAMPLES

List the contents of an archive:

    unlzx -v game.lzx

Extract all files from an archive:

    unlzx game.lzx

Extract an archive read from standard input:

    unlzx -c < game.lzx

# BUGS

LZX stores dates without time zone, with a year between 1970 and 2033; they
are interpreted as local time. Some archives created recently contain
impossible dates (month 13 to 16): they are listed with **??????** in place
of the UTC offset, and the extracted files keep the current time.

Archive comments are only shown by **-v**; they are not restored, and
neither are the Amiga protection bits.

# SEE ALSO

**lha**(1), **unar**(1), **lsar**(1), **xdms**(1)

# AUTHORS

unlzx 1.0 (1998) was written by an unknown author, with the help of Dan
Fraser. Erik Meusel added reading from standard input in version 1.1 (2001).
Version 2.0 (2026) is a C11 rewrite by Nicolas HOUDELOT, version 2.1 fixes
the extraction of merged blocks and adds the safety checks.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
