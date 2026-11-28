% rawgl(6) Version 0.2.1 | rawgl User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Gregory Montoir
% 2026-11-28

# NAME
**rawgl** - Another World engine reimplementation

# SYNOPSIS
**rawgl** [*options*]

# DESCRIPTION
**rawgl** is a re-implementation of the engine used in the game *Another World*
(*Out of This World*), by Eric Chahi and Delphine Software. It needs the
original data files of one of these versions:

- Amiga and Atari ST (*Bank\**);
- Atari demo (*AW.TOS*);
- DOS (*Bank\**, *memlist.bin*) and DOS demo (*Demo\**, *memlist.bin*);
- 15th Anniversary Edition (*Data/Pak01.pak*, *Menu/*, *Music/*);
- 20th Anniversary Edition (*game/*);
- Windows 3.1 (*Bank*, *\*.mid*);
- 3DO (*GameData/* or an ISO image).

By default, the data files are read from the current directory.

# OPTIONS
**\--datapath=***path*
:   Read the data files from *path* (default: the current directory).

**\--language=***lang*
:   Language of the texts: **fr**, **us**, **de**, **es** or **it**.

**\--part=***num*
:   Start from game part *num* (0 to 35, or 16001 to 16009).

**\--render=***name*
:   Renderer: **original**, **software** or **gl**. By default, the original
    software graphics are used for the 1990s and 3DO versions, and OpenGL for
    the anniversary editions.

**\--window=***W***x***H*
:   Size of the window (default **640x400**). The window can be resized.

**\--fullscreen**
:   Fullscreen display, stretched to the whole screen.

**\--fullscreen-ar**
:   Fullscreen display keeping the 16:10 aspect ratio.

**\--scaler=***name***@***factor*
:   Multiply the internal resolution (320x200) by *factor*. No scaling filter
    is built in this version, so *name* is ignored, but it must be present.

**\--ega-palette**
:   Use the EGA palette with the DOS version.

**\--demo3-joy**
:   Play the inputs of *demo3.joy* (DOS demo).

**\--difficulty=***diff*
:   Difficulty: **easy**, **normal** or **hard**.

**\--audio=***audio*
:   Music and sounds: **original** or **remastered** (20th Anniversary
    Edition).

**\--mt32**
:   Use the MT-32 sound mapping with the DOS version.

**\--help**
:   Print the help and exit.

# KEYS
**Arrow keys**
:   move Lester.

**Enter**, **Space**
:   run, shoot.

**Shift**
:   jump.

**C**
:   enter a code to start at a specific position.

**P**
:   pause the game.

**Esc**
:   go back (menu of the anniversary editions).

**S**
:   save a screenshot (software renderers).

**Ctrl+F**
:   toggle the fast mode.

**Alt+X**
:   quit the game.

# FILES
*screenshot-N.tga*
:   screenshots, written in the current directory.

*gamecontrollerdb.txt*
:   optional SDL game controller mappings, read from the current directory.

# BUGS
No known bugs. The game data files are not included and must be bought.

# SEE ALSO
Project page: <https://github.com/cyxx/rawgl>

# AUTHORS
rawgl was written by Gregory Montoir (cyx).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
