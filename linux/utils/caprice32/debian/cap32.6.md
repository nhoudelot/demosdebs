% cap32(6) Version 4.6.0 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Colin Pitrat
% 2026-11-21

## NAME

**cap32** - Caprice32, Amstrad CPC emulator

## SYNOPSIS

**cap32** [*OPTION*]... [*FILE*]...

## DESCRIPTION

**Caprice32** is an emulator of the Amstrad CPC 8-bit home computers. It
emulates the CPC464, CPC664 and CPC6128 models, and partially the Plus range
(464+, 6128+, GX4000).

### Media loading

The *FILE*s given as arguments are inserted in the slots of the emulated
machine. The slot is chosen from the file extension:

**.dsk**, **.ipf**, **.raw**
:   disk image (DSK, Interchangeable Preservation Format, CT-RAW). The first
    disk image goes into drive A, the second one into drive B.

**.cdt**, **.voc**
:   tape image.

**.cpr**
:   cartridge image (Plus range).

**.sna**
:   snapshot.

**.zip**
:   zip archive containing one of the files above.

The **cart_path**, **snap_path**, **dsk_path** and **tape_path** entries of the
configuration file only set the directory opened by the file selector of the
GUI. Files given on the command line must be given with their full path.

### Keys

The emulator functions use the function keys of the host. The CPC function
keys are emulated by the numeric keypad; without a keypad, they are available
from the virtual keyboard.

**F1**
:   show the menu (and pause the emulator)

**F2**
:   toggle fullscreen / windowed mode

**F3**
:   take a screenshot

**F4**
:   press the play key of the tape reader

**F5**
:   reset the emulator

**F6**
:   Multiface II stop (advanced users)

**F7**
:   toggle joystick emulation

**F8**
:   toggle the FPS display

**F9**
:   toggle speed limitation

**F10**
:   quit the emulator

**F12**
:   toggle debug mode

**Shift+F1**
:   show the virtual keyboard

**Shift+F3**
:   take a machine snapshot

This mapping can be changed in the host keyboard mapping file.

### Joystick

When joystick emulation is on (**F7**), real joysticks are disabled and the
arrow keys and the **X** and **Z** keys (fire buttons) emulate the first CPC
joystick. The **joystick_menu_button** and **joystick_vkeyboard_button**
configuration entries bind the menu and the virtual keyboard to buttons of a
real joystick, so that the emulator can be used from a joystick only.

### Keyboard layout

The CPC keyboard layout is set by the **keyboard** configuration entry
(0: English, 1: French, 2: Spanish). The host keyboard mapping file is set by
the **kbd_layout** entry and is searched in the **resources_path** directory
(*/usr/share/caprice32/resources*). Mapping files for US, UK, French, German
and Spanish keyboards are provided.

## OPTIONS

**-a**, **\-\-autocmd**=*COMMAND*
:   type *COMMAND* on the CPC keyboard as soon as the emulator has started.
    The option can be repeated, each command is followed by a new line.
    Example: **cap32 -a 'print "Hello"' -a 'print "World"'**

**-c**, **\-\-cfg_file**=*FILE*
:   use *FILE* as the configuration file instead of the default one.

**-h**, **\-\-help**
:   show a short help and exit.

**-i**, **\-\-inject**=*FILE*
:   load the binary *FILE* in memory once the CPC has started.

**-o**, **\-\-offset**=*ADDRESS*
:   address where the binary given with **-i** is loaded (default: 0x6000).

**-O**, **\-\-override**=*SECTION.KEY=VALUE*
:   override an entry of the configuration file. The option can be repeated.
    Example: **-O system.model=3**

**-s**, **\-\-sym_file**=*FILE*
:   read symbols and entry points from *FILE* for the disassembler of the
    developer tools.

**-V**, **\-\-version**
:   show the version and the build options, and exit.

**-v**, **\-\-verbose**
:   print more information on what the emulator does.

## FILES

*\$XDG_CONFIG_HOME/caprice32/cap32.cfg*
:   user configuration (*~/.config/caprice32/cap32.cfg* when XDG_CONFIG_HOME
    is not set). It is created at the first launch, as a copy of
    *~/.config/cap32.cfg* or *~/.cap32.cfg* used by previous versions if one
    exists, otherwise of */etc/cap32.cfg*. The configuration saved from the
    menu is written there; comments are then lost.

*/etc/cap32.cfg*
:   system default configuration, never modified by the emulator.

*\$XDG_DATA_HOME/caprice32/*
:   default directories **snap**, **cart**, **dsk** and **tape** opened by the
    file selector (*~/.local/share/caprice32/* when XDG_DATA_HOME is not set).
    They are created at startup.

*\$XDG_PICTURES_DIR*
:   default directory of the screenshots (*~/Pictures* if it is not defined
    in *~/.config/user-dirs.dirs*).

*\$XDG_DOCUMENTS_DIR/printer.dat*
:   default printer output (*~/Documents/printer.dat* if it is not defined).

*/usr/share/caprice32/rom/*
:   system ROMs of the CPC and Plus machines, and Multiface II ROM.

*/usr/share/caprice32/resources/*
:   GUI images, fonts and keyboard mapping files.

## EXAMPLES

**cap32 ~/cpc/sorcery.dsk ~/cpc/data.dsk**
:   start the emulator with *sorcery.dsk* in drive A and *data.dsk* in
    drive B.

**cap32 -O system.model=2 -a 'run"disc' game.dsk**
:   emulate a CPC6128 and run the program *disc* from *game.dsk*.

## BUGS

The CPC6128+ emulation is incomplete: vectored and DMA interrupts, analog
joysticks and the 8-bit printer port are not emulated.

Reported bugs are listed on <https://github.com/ColinPitrat/caprice32/issues>.

## SEE ALSO

<https://github.com/ColinPitrat/caprice32>

*/usr/share/doc/caprice32/README.md.gz*, */usr/share/doc/caprice32/README.Debian*

## AUTHORS

Caprice32 was originally written by Ulrich Doewich. It is maintained by
Colin Pitrat. The GUI is based on wGui by Rob Wiskow.

This manual page was written for the Debian package from the upstream
manual page.

## COPYRIGHT

Copyright 1997-2015 Ulrich Doewich, 2016-2025 Colin Pitrat.

This program is free software; you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation; either version 2 of the License, or (at your option) any later
version.
