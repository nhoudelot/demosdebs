% unshieldv3(1) Version 0.2.2 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Wolfgang Frisch
% 2026-11-25

# NAME
**unshieldv3** - extract InstallShield V3 (Z) archives

# SYNOPSIS
**unshieldv3** **info** *ARCHIVE.Z*\
**unshieldv3** **list** [**-v**] *ARCHIVE.Z*\
**unshieldv3** **extract** *ARCHIVE.Z* *DESTDIR*\
**unshieldv3** **help** | **-h** | **\-\-help**\
**unshieldv3** **version** | **\-\-version**

# DESCRIPTION
**unshieldv3** shows the metadata of InstallShield V3 archives (Z format),
lists their contents and extracts them.

InstallShield Z format is a compressed archive format used by version 3 of
the InstallShield installation software, found on many Windows 3.x and
Windows 95 era installation disks. Z files can be recognised by their
magic marker `13 5D 65 8C 3A 01 02 00`. Contained files are compressed with
the PKWare Data Compression Library "implode" algorithm, or stored
uncompressed.

The first argument is a command. Only the **list** command takes an option.

# COMMANDS

**info** *ARCHIVE.Z*
:   Show the metadata of *ARCHIVE.Z*: file count, compressed size,
    uncompressed size, and volume information for a multi-volume archive.

**list** [**-v**] *ARCHIVE.Z*
:   List the files of *ARCHIVE.Z*, with their path inside the archive
    (directories are separated by a backslash).

**extract** *ARCHIVE.Z* *DESTDIR*
:   Extract all files of *ARCHIVE.Z* into *DESTDIR*, which must already
    exist, recreating the directory structure of the archive. Existing files
    are overwritten. For each file, the path and the compressed and
    uncompressed sizes are printed. Entries with an absolute path or a
    **..** component are refused, so nothing can be written outside of
    *DESTDIR*.

**help**, **-h**, **\-\-help**
:   Print a usage summary on standard output and exit.

**version**, **\-\-version**
:   Print the version and exit.

# OPTIONS

**-v**
:   With **list**: also display the uncompressed size and the date and time
    of each file. It must come right after **list**.

# EXAMPLES

Show the metadata of an archive:

    unshieldv3 info DATA.Z

List the files of an archive with their size and date:

    unshieldv3 list -v DATA.Z

Extract an archive into a new directory:

    mkdir out && unshieldv3 extract DATA.Z out

# EXIT STATUS

**0**
:   Success.

**1**
:   Invalid usage (the usage summary is then printed on standard error),
    archive not found, file that is not an InstallShield V3 archive,
    corrupted archive, unsafe file name, missing destination directory, or
    write failure.

# BUGS
Multi-volume archives are detected by **info**, but each volume is read on
its own: a file split across several volumes is not reassembled.

Only little-endian systems are supported.

Please report issues at <https://github.com/wfr/unshieldv3/issues>.

# SEE ALSO
**unshield**(1), which extracts later InstallShield cabinet files.

# AUTHORS
**unshieldv3** was written by Wolfgang Frisch <wfrisch@riseup.net>.
The "implode" decompressor (blast) is by Mark Adler.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT
Copyright © 2019-2025 Wolfgang Frisch. Licensed under the Apache License,
Version 2.0.
