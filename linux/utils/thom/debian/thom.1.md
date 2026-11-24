% thom(1) Version 1.6 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>; Claude Opus 5.5; Eric Botcazou; Sylvain Huet
% 2026-11-24

# NAME

thom - Thomson TO7-70 home computer emulator

# SYNOPSIS

**thom** [**-m** *file.m7*] [**-nodisk**] [**-fast**] [**-nosound**]
[**-geometry** *WxH+X+Y*] [**-noshm**] [**-display** *displayname*]
[**-xrm** *resourcestring*] [**\-\-enable-direct-write**]

**thom** **-help**

# DESCRIPTION

**thom** emulates the Thomson TO7-70, a French 8-bit home computer based on
the Motorola MC6809E processor. It reproduces the hardware of the TO7-70:
the MC6809E CPU, the memory card, the video card, and the following
peripherals: optical pen (light pen), joysticks, cassette tape reader,
Mémo7 cartridge reader and CD 90-640 floppy disk controller.

The emulator runs in a window under X11 and uses GTK+ 1.2 for its control
panel. Sound output is provided via PulseAudio. The user interface and the
messages are in French.

The TO7-70 ROM files are not included for copyright reasons and must be
obtained separately (see **FILES**). Without the floppy disk controller ROM
(*cd90-640.rom*), the emulator starts without floppy disk support.

## Control Panel

Pressing **Esc** suspends emulation and opens the control panel. From this
panel, the following operations are available:

- Reset the TO7-70 (equivalent to pressing the Reset button of the machine)
- Cold restart (power cycle)
- Adjust emulation speed: exact (MC6809E at 1 MHz) or maximum (full speed,
  disables sound)
- Manage the cartridge reader (Mémo7 format, *.m7*)
- Manage the cassette tape reader (*.k7* format), its counter and its
  write protection
- Manage up to four floppy disk drives (*.sap* format, Thomson 5"25
  floppy disks) and their write protection
- Quit the emulator

## Keyboard

The TO7-70 keyboard is emulated on an AZERTY layout. Key mappings:

- **STOP** → Tab
- **CNT** → Left Ctrl
- **RAZ** → End
- **ACC** → Alt
- **HOME** → Home
- **INS** → Insert
- **EFF** → Delete
- Arrow keys → Arrow keys
- **#** is mapped to **ù** (Shift+2)

## Joysticks

The numeric keypad emulates joystick 0 (8 directions); Fire is mapped to
Right Ctrl.
The left keyboard block (A–E, Q–D, W–C) emulates joystick 1 while still
sending the corresponding letters to the TO7-70; Fire is mapped to Left Ctrl.

## Optical Pen

The mouse emulates the TO7-70 optical pen. The left button acts as the pen
tip. The right button toggles the mouse cursor visibility.

## Sound

Both the internal 1-bit sound generator and the external 6-bit generator
(Musique et Jeux interface) are emulated. Sound is output via PulseAudio.

## Graphics Modes

The emulator supports 8, 16, 24 and 32-bit X11 color depths. The default
window size is 640x400; **-geometry 320x200** selects a smaller window,
which is faster to draw.

# OPTIONS

**-help**
:   Display a short help (in French) and exit.

**-m** *file.m7*
:   Insert the Mémo7 cartridge image *file.m7* at startup. Without this
    option, the default cartridge is loaded (see **FILES**).

**-nodisk**
:   Disable the floppy disk controller.

**-fast**
:   Start the emulator at maximum speed (sound is disabled in this mode).

**-nosound**
:   Disable sound emulation.

**-geometry** *WxH+X+Y*
:   Set the window size and position, in the standard X11 format. Only two
    sizes are accepted: **640x400** (default) and **320x200**. The size can
    be omitted to set only the position (for example **+0+0**).

**-noshm**
:   Disable the MIT-SHM X11 shared memory extension.

**-display** *displayname*
:   Connect to the X server *displayname* (for example **:1**) instead of
    the one given by the **DISPLAY** environment variable. The GTK+ form
    **\-\-display** *displayname* is also accepted.

**-xrm** *resourcestring*
:   Set an X resource for this run, as if it were read from the resource
    database (see **X RESOURCES**). This option can be given several times.

**\-\-enable-direct-write**
:   Allow writing to real Thomson floppy disks in direct access mode
    (*/dev/fd0* and */dev/fd1*, 5"25 drives only). By default, direct
    access is read-only.

# X RESOURCES

The options can also be set as X resources, in the database loaded with
**xrdb**(1) or, if no database is loaded, in *~/.Xdefaults*. The command
line has priority.

**thom.memo7:** *file.m7*
:   Same as **-m**.

**thom.disk:** **on** | **off**
:   Enable or disable the floppy disk controller.

**thom.speed:** **true** | **fast**
:   Exact (**true**) or maximum (**fast**) emulation speed.

**thom.sound:** **on** | **off**
:   Enable or disable sound emulation.

**thom.geometry:** *WxH+X+Y*
:   Same as **-geometry**.

**thom.shm:** **on** | **off**
:   Enable or disable the MIT-SHM extension.

# FILES

*to770.rom*, *cd90-640.rom*
:   TO7-70 monitor ROM and CD 90-640 floppy disk controller ROM. They are
    looked for, in this order, in *$XDG_DATA_HOME/thom/* (by default
    *~/.local/share/thom/*), then in the *thom/* subdirectory of each
    directory of **XDG_DATA_DIRS** (by default */usr/local/share/thom/* and
    */usr/share/thom/*).

*./memo7/basic128.m7*, *./memo7/basic.m7*
:   Default cartridges (BASIC 128, or BASIC 1.0 without floppy disk
    controller), loaded when **-m** is not given. They are looked for in the
    *memo7/* subdirectory of the current directory, then in the *memo7/*
    subdirectory of the ROM directories listed above (for example
    *~/.local/share/thom/memo7/*).

*~/.Xdefaults*
:   X resources read when no resource database is loaded in the X server.

# ENVIRONMENT

**DISPLAY**
:   Default X server.

**HOME**
:   Location of *~/.Xdefaults* and of the default **XDG_DATA_HOME**.

**XDG_DATA_HOME**, **XDG_DATA_DIRS**
:   Directories where the ROM files and default cartridges are looked for
    (see **FILES**).

# EXAMPLES

Start the emulator with default settings:

    thom

Start the emulator with a Mémo7 cartridge:

    thom -m ~/thomson/memo7/basic128.m7

Start at maximum speed:

    thom -fast

Start in a 320x200 window at the top left corner of the screen:

    thom -geometry 320x200+0+0

Install the ROM files for the current user only:

    mkdir -p ~/.local/share/thom
    cp to770.rom cd90-640.rom ~/.local/share/thom/

# BUGS

The user interface and the messages are only available in French.

Report bugs of the Debian package to the package maintainer, and bugs of
the emulator to <https://sourceforge.net/p/thom/bugs/>.

# SEE ALSO

**xrdb**(1), **X**(7)

# AUTHORS

Written by Sylvain Huet in 1996 (FunzyTO7-70). Extended and ported to MS-DOS,
Windows and Linux by Eric Botcazou (1999-2003). Updated for modern Linux
systems in 2016.

This manual page was originally written by Nicolas HOUDELOT
<nicolas@demosdebs.org> for the Debian package, then updated by
Claude Opus 5.5 <noreply@anthropic.com> and reviewed by Nicolas HOUDELOT.

# COPYRIGHT

Copyright © 1996 Sylvain Huet, 1999-2003 Eric Botcazou.

This program is free software; you can redistribute it and/or modify it
under the terms of the GNU General Public License as published by the Free
Software Foundation; either version 2 of the License, or (at your option)
any later version.
