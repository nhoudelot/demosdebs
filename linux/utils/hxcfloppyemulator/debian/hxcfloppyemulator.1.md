% hxcfloppyemulator(1) Version 2.17.1.1 | User Commands
% Jean-François DEL NERO; Nicolas HOUDELOT <nicolas@demosdebs.org>; Claude Opus 5.5
% 2026-11-22

# NAME

hxcfloppyemulator - graphical floppy disk image converter and USB HxC floppy server

# SYNOPSIS

**hxcfloppyemulator** [_image_]

# DESCRIPTION

**HxCFloppyEmulator** is the graphical companion software (built with FLTK) of
the HxC Floppy Emulator hardware (USB and SD card versions).

It loads, analyzes and converts floppy disk images in many formats (HFE, ADF,
IMG, DSK, IPF, SCP, KryoFlux streams and many more), shows the tracks and
sectors of a disk, browses and builds DOS/FAT and AmigaDOS disks, converts
whole directories in batch, creates the configuration file of the SD HxC
Floppy Emulator, and drives a USB HxC Floppy Emulator as a floppy image server.

Images can also be loaded by drag and drop on the main window. Use the
command-line tool **hxcfe**(1) to list all the supported formats.

# OPTIONS

_image_
:   Floppy image or flux stream file to load at startup.

**hxcfloppyemulator** has no other command-line option: everything is done
in its graphical user interface.

# FILES

*$XDG_STATE_HOME/hxcfloppyemulator/laststate.script*
:   State of the user interface (source and destination directories and
    target format of the batch converter), saved by the program. The default is
    *~/.local/state/hxcfloppyemulator/laststate.script*. A
    *laststate.script* in the current directory, the location used before
    the Debian package followed the XDG specification, is still read first.

*$XDG_CONFIG_HOME/hxcfloppyemulator/config.script*
:   Optional libhxcfe script executed at startup, after the state file of
    the current directory (default: *~/.config/hxcfloppyemulator/*). It
    holds **set** _VARIABLE_ _value_ commands. A *config.script* in the
    current directory is also read.

# BUGS

Report bugs at <https://github.com/jfdelnero/HxCFloppyEmulator/issues>.

# SEE ALSO

**hxcfe**(1)

Project website: <https://hxc2001.com>

# AUTHORS

HxCFloppyEmulator is written by Jean-François DEL NERO <hxc2001@hxc2001.com>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (C) 2006-2026 Jean-François DEL NERO / HxC2001.
License GPLv2+: GNU GPL version 2 or later <https://www.gnu.org/licenses/gpl-2.0.html>.
