% PROJECTX(1) Project X 0.91.0.10 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% November 2026

# NAME

projectx - DVB stream demultiplexer and repair tool

# SYNOPSIS

**projectx**

**projectx** [*OPTION*...] *FILE*...

# DESCRIPTION

**Project X** is a Java tool that demultiplexes, cleans up and repairs DVB
(Digital Video Broadcasting) recordings. It reads MPEG-1/2 transport streams
(TS), program streams (PS, VOB, MPG), PVA files and recordings from various
set-top boxes (Dreambox, Topfield, VDR), shows what went wrong during
reception, and writes elementary streams (video, audio, subtitles, teletext)
or remultiplexed files.

Without any argument, **projectx** opens its graphical user interface.

When arguments are given, **projectx** works on the command line: it
processes the input *FILE*s with the current settings, prints its
messages on the standard output and exits. The graphical interface is not
loaded, unless **-gui** is given. Options and input files can be written
in any order.

An input file whose name ends with **.bfl** or **.tpl** is read as a batch
list: each line of the file is the name of an input file.

In command line mode, the settings are not saved on exit unless
**-saveini** is given.

# OPTIONS

## General options

**-?**
:   Print the version, the Java environment and a short usage summary,
    then exit.

**-gui**
:   Open the graphical user interface, with the input files and options
    given on the command line.

**-ini** *FILE*
:   Use the configuration file *FILE* instead of the default one. The file
    must exist, otherwise **projectx** stops with exit status 1.

**-saveini**
:   Save the settings changed on the command line to the active
    configuration file on exit.

**-set** *KEY*=*VALUE*
:   Set the configuration key *KEY* to *VALUE* for this run. The keys are
    the ones written in the configuration file, for example
    **-set ExportPanel.SplitSize.Value=4000**. This option may be repeated.

**-log**
:   Write the normal log file next to the output files.

**-webif**
:   Start the built-in web server, used to watch and control Project X
    remotely. Its port is the **NetPanel.WebServerPort** setting. In
    command line mode, **projectx** then keeps running as a server instead
    of processing the input files.

## Action

Only one action is used. Without any of these options, the action stored in
the configuration is used (demultiplexing by default).

**-demux**
:   Demultiplex the input into elementary streams.

**-tovdr**
:   Remultiplex the input into a VDR recording.

**-tom2p**
:   Remultiplex the input into an MPEG-2 program stream (M2P).

**-topva**
:   Remultiplex the input into a PVA file.

**-tots**
:   Remultiplex the input into an MPEG-2 transport stream (TS).

**-filter**
:   Only keep the packets of the selected streams, without
    remultiplexing.

## Input and output

**-out** *DIRECTORY*
:   Write the output files into *DIRECTORY*, which must already exist.

**-name** *NAME*
:   Use *NAME* as the base name of the output files.

**-id** *PID*[,*PID*...]
:   Only process the listed stream identifiers (PIDs). Each value is a
    decimal number or a hexadecimal number starting with **0x**.

**-cut** *FILE*
:   Read the cut points from the text file *FILE*, one point per line.
    Lines starting with **(** are ignored, and a **CutMode=***N* line sets
    the cut mode.

**-chp** *FILE*
:   Read the chapter points from the text file *FILE*, one point per
    line.

**-split** *SIZE*
:   Split the output files every *SIZE* megabytes.

## DVD2AVI project files

**-dvx1**
:   Create a DVD2AVI project file (**.d2v**) while demultiplexing.

**-dvx2**
:   Same as **-dvx1**, and add a RIFF WAVE header to the AC-3 audio files
    (**.ac3.wav**).

**-dvx3**
:   Same as **-dvx1**, and add a RIFF WAVE header to the MPEG audio files
    (**.mpa.wav**).

**-dvx4**
:   Same as **-dvx1**, and add a RIFF WAVE header to both the AC-3 and
    MPEG audio files.

# EXIT STATUS

**0**
:   Success.

**1**
:   The configuration file given with **-ini** was not found, an error
    stopped the processing, or an unexpected error occurred.

**2**
:   No input file was given in command line mode.

# FILES

*$XDG_CONFIG_HOME/project-x/projectx.conf*
:   User configuration file, *~/.config/project-x/projectx.conf* when
    **XDG_CONFIG_HOME** is not set. It is created on first start.

*$XDG_CONFIG_HOME/project-x/pjxresources_*\**.properties*
:   Additional or modified translations of the user interface.

*~/.projectx/*
:   Configuration directory of older versions. The Debian package moves it
    to *$XDG_CONFIG_HOME/project-x/* on first start. An older *~/X.ini*
    file is also moved to *projectx.conf*.

*/usr/share/doc/project-x/htmls/*
:   Upstream documentation, including the command line reference
    (*cli.html*) and a FAQ.

# ENVIRONMENT

**XDG_CONFIG_HOME**
:   Base directory of the configuration directory (default *~/.config*).

**JAVA_HOME**, **JAVA_BINDIR**
:   Java runtime used by the **java-wrappers** launcher.

**JAVA_ARGS**
:   Additional options given to the Java virtual machine, for example
    **JAVA_ARGS=-Xmx2g** to allow more memory.

# EXAMPLES

Demultiplex a recording into */tmp/out*:

    projectx -demux -out /tmp/out recording.ts

Convert a recording into an MPEG-2 program stream, split every 4000 MB:

    projectx -tom2p -split 4000 recording.ts

Open the graphical interface with two files loaded:

    projectx -gui part1.ts part2.ts

# BUGS

This version of Project X dates from February 2014. Bugs can be reported
to the upstream tracker at <https://sourceforge.net/p/project-x/bugs/>.

# SEE ALSO

**java**(1)

# AUTHORS

Project X was written by dvb.matt, with contributions from TheHorse,
java.lang, R-One, ghost, roehrist, pstorch, chrisg, jazzydane, Kano, RoEn,
catapult, Bonni, MartinR and others.

Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Project X is free software, released under the GNU General Public License,
version 2 or later.
