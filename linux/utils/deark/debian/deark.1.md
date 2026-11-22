% deark(1) Version 1.7.3 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jason Summers
% 2026-11-22

## NAME

**deark** - extract data and images from old or obscure file formats

## SYNOPSIS

**deark** [*options*] [**-file**] *input-file* [*options*]

**deark** [*options*] **-mp** *input-file1* *input-file2* ...

**deark** **-h**|**-version**|**-modules**

## DESCRIPTION

**deark** is a portable command-line utility that can decode certain types of
files, and either convert them to a more modern or more readable format, or
extract embedded files from them.

The input format is normally detected automatically. Each format is handled
by a *module*; the list of modules and their specific options is in
*/usr/share/doc/deark/formats.txt.gz*.

By default, output files are written in the current directory and their names
start with **output.**, followed by a number and an extension
(for example *output.000.png*). Images are written as PNG files.

## OPTIONS

Options start with a single dash. Numeric arguments (*n*) are byte counts,
file counts or pixel counts, depending on the option.

### Format selection

**-m** *module*
:   The module to use to process the input file. The default is to
    autodetect. A module may represent one file format, a group of related
    formats, or have a special purpose (for example **copy**). See also
    **-onlydetect**.

**-id**
:   Stop after the format identification phase, and show which module
    **deark** would run.

**-nodetect** *module1,module2,...*
:   Disable autodetection of the formats in the list.

**-onlydetect** *module1,module2,...*
:   Disable autodetection of the formats *not* in the list.

**-disablemods** *module1,module2,...*
:   Completely disable the main functionality and the autodetection of the
    modules in the list. Modules often use other modules internally, so this
    can have unexpected side effects. Mainly meant to address security
    concerns in some workflows.

**-onlymods** *module1,module2,...*
:   Same as **-disablemods**, for the modules *not* in the list.

**-modcodes** *codes*
:   Run the module in a non-default "mode". Mainly for developers.

### What to extract

**-l**
:   Don't extract, but list the files that would be extracted.

**-main**
:   Extract only "primary" files (not thumbnail images, for example).

**-aux**
:   Extract only "auxiliary" files, such as thumbnail images.

**-a**, **-extractall**
:   Extract more data than usual, including things that are rarely of
    interest, such as comments.

**-firstfile** *n*
:   Don't extract the first *n* files found.

**-maxfiles** *n*
:   Extract at most *n* files. The default is 1000, or effectively
    unlimited with **-zip**.

**-get** *n*
:   Extract only the file identified by *n* (the first file is 0).
    Equivalent to **-firstfile** *n* **-maxfiles 1**. To show the file
    identifiers, use **-l -opt list:fileid**.

**-padpix**
:   Include "padding" pixels/bits in the image output. Not implemented for
    all formats.

**-maxdim** *n*
:   Allow image dimensions up to *n* pixels (default 10000).

### Input

**-file** *input-file*
:   Alternate syntax for the primary input file. Works even if the filename
    begins with "-".

**-file2** *file*
:   Secondary input file, for the formats that use two files.

**-mp**
:   Allow multiple input files. Only certain modules support it. Must appear
    before the second input filename.

**-fromstdin**
:   Read the input file from standard input. An input filename is then
    optional; if given, it is only used to help guess the format.

**-start** *n*
:   Pretend that the input file starts at byte offset *n*. For EXE files,
    **-start overlay** processes only the overlay segment, which handles
    several self-extracting DOS formats.

**-size** *n*
:   Pretend that the input file contains only (up to) *n* bytes.

**-inenc** *encoding*
:   Hint about the encoding of the text in the input file: **ascii**,
    **utf8**, **latin1**, **latin2**, **cp437**, **cp850**, **cp862**,
    **cp866**, **cp932**, **windows874**, **windows1250**, **windows1251**,
    **windows1252**, **windows1253**, **windows1254**, **macroman**,
    **palm**, **riscos**, **atarist**.

**-intz** *offset*
:   Time zone of the timestamps contained in the input file, in hours east
    of UTC (for example **-5.0**). Daylight saving time is not handled.

### Output files

**-o** *name*
:   Make output filenames start with *name*, which can include a directory.
    Default is **output**.

**-od** *directory*
:   Write the output files in *directory*, which must exist.

**-t** *name*
:   Use exactly this filename for the first (and presumably only) output
    file. Enables **-maxfiles 1**.

**-k**, **-k2**, **-k3**
:   Use the input filename as the initial part of the output filenames:
    base filename only (**-k**), full path but not as an actual path
    (**-k2**), or full path as-is (**-k3**). Incompatible with **-o**.

**-n**
:   Do not overwrite existing output files.

**-zip**
:   Write the output files to a ZIP file instead of individual files.

**-tar**
:   Write the output files to a tar file. Similar to **-zip**, but may work
    better with large files. Not compatible with **-tostdout**.

**-ta** *filename*, **-arcfn** *filename*
:   Name of the archive created by **-zip** or **-tar**. Default is
    *output.zip* or *output.tar*.

**-ka**, **-ka2**, **-ka3**
:   With **-zip** or **-tar**, use the input filename as the initial part of
    the archive name (same variants as **-k**). Incompatible with **-arcfn**.

**-extrlist** *filename*
:   Also create a UTF-8 text file listing the names of the extracted files.
    Use **-opt extrlist:append** to append to it.

**-tostdout**
:   Write the output file (or the ZIP file) to standard output. Enables
    **-msgstostderr**, and **-maxfiles 1** without **-zip**.

**-maxfilesize** *n*
:   Do not write a file larger than *n* bytes (default 10 GiB). If the limit
    is exceeded, all processing stops.

**-maxtotalsize** *n*
:   Do not write files totaling more than about *n* bytes (default 15 GiB).

**-nobom**
:   Do not add a BOM to the UTF-8 files generated by **deark**.

**-nodens**
:   Do not record the original aspect ratio and pixel density in output
    images.

**-asciihtml**
:   Use ASCII instead of UTF-8 in generated HTML documents.

**-nonames**
:   Make output filenames more predictable, by not using names found in the
    input file.

**-modtime**
:   Use the timestamps contained in the input file to set the
    modification time of the output files (default).

**-nomodtime**
:   Do not use the timestamps contained in the input file to set the
    modification time of the output files.

**-tsopts** *codes*
:   Timestamp preservation codes: **a** also sets creation and access times;
    **n** is the same as **-nomodtime**; **p** uses the timestamps of the
    input file for the output files; **z** (with **-zip** or **-tar**) uses
    the timestamp of the input file for the archive.

**-opt** *module:option*=*value*
:   Module-specific and feature-specific options. Unrecognized options are
    silently ignored. The general ones include **font:output=font|image**,
    **font:charsperrow=***n*, **font:tounicode=0|1**,
    **char:output=html|image**, **char:charwidth=8|9**,
    **archive:subdirs=0**, **archive:zipcmprlevel=***n*,
    **pngcmprlevel=***n*, **archive:timestamp=***n*, **archive:repro**,
    **keepdirentries=0|1**, **list:fileid=0|1**, **extrlist:append**,
    **extractexif**, **extract8bim**, **extractiptc**, **extractplist**,
    **execomp**, **atari:palbits=9|12|15**, **macrsrc=raw|as|ad|mbin**,
    **macmeta**, **riscos:appendtype** and **deflatecodec=native**.
    See *readme.md* and *formats.txt* for details.

### Messages

**-h**, **-?**, **-help**
:   Print the help message. With **-m**, or with a filename, print the help
    of a specific module.

**-version**
:   Print the version number and other version information.

**-license**
:   Print the terms of use.

**-modules**
:   Print the names of the available modules. With **-a**, list all modules,
    including internal and incomplete ones.

**-noinfo**
:   Suppress informational messages.

**-nowarn**
:   Suppress warning messages.

**-q**
:   Suppress informational and warning messages.

**-d**, **-d2**, **-d3**, **-d4**
:   Print technical information about the contents of the file, more and
    more verbose.

**-dprefix** *msg*
:   Prefix of the lines printed by **-d**. Default is "DEBUG: ".

**-colormode** **none**|**auto**|**ansi**|**ansi24**
:   Use colors in the debug output (default **none**). **ansi24** also uses
    24-bit color codes. **-color** is the same as **-colormode auto**.

**-enc** **ascii**
:   Print only ASCII characters to the console. The default is UTF-8.

**-msgstostderr**
:   Print all messages to standard error instead of standard output. Should
    be placed early on the command line.

## EXIT STATUS

**deark** returns a nonzero exit status only if it was not able to do its
job, for example because of a read or write failure, or a fatal error. A
malformed input file usually still gives a zero exit status, even if an
error message was printed.

## EXAMPLES

Convert an Amiga IFF image to PNG:

    deark picture.iff

List the files contained in an old archive, then extract them in a ZIP file:

    deark -l archive.zoo
    deark -zip -ka archive.zoo

Extract the files in a separate directory, keeping the input name:

    deark -od /tmp/out -k disk.adf

## FILES

*/usr/share/doc/deark/readme.md.gz*
:   Full description of the options.

*/usr/share/doc/deark/formats.txt.gz*
:   List of the supported formats, modules and module options.

*/usr/share/doc/deark/technical.md.gz*
:   Technical notes about the output files.

## BUGS

Report bugs at <https://github.com/jsummers/deark/issues>.

## SEE ALSO

<https://entropymine.com/deark/>

## AUTHORS

**deark** was written by Jason Summers.

This manual page was written for the Debian package by Nicolas HOUDELOT
and Claude Opus 5.5, from the upstream *readme.md*.

## COPYRIGHT

Copyright (C) 2016-2026 Jason Summers. Distributed under an MIT-style
(Expat) license. Some files in the *foreign* directory of the source code
have their own terms of use; see */usr/share/doc/deark/copyright*.
