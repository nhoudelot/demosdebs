% wierdditheringscreen-by-noand505-atari(6) Weird Dithering Screen User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Escape
% 2026-12-06

# NAME
wierdditheringscreen-by-noand505-atari - run the Atari ST demo screen Weird Dithering Screen by Escape in Hatari

# SYNOPSIS
**wierdditheringscreen-by-noand505-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Weird Dithering Screen** is a demo screen for the Atari ST, made as a
contribution to the DHS summer demo of 2001. It ranked 2nd in the Atari
demo competition of the DHS Summer Compo 2001.

Code and graphics: NO/Escape. Music: 505/Checkpoint.

**wierdditheringscreen-by-noand505-atari** starts the screen in the
Hatari emulator, as an Atari STe with 2 MB of memory and the EmuTOS
ROM. The program is in the AUTO folder of an emulated hard disk: EmuTOS
starts it at boot.

Hatari starts in full screen, without its status bar.
**F11** (or **AltGr+F**) toggles full screen, **F12** opens the options
of Hatari and **AltGr+Q** quits, without confirmation.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the screen in a window.

**\-\-fullscreen**
:   Start the screen in full screen (the default).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/wierdditheringscreen-by-noand505-atari/harddrive/auto/dither.prg*
:   The Atari ST program of the screen.

*/usr/share/hatari/tos.img*
:   The EmuTOS ROM image, from the package hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   The configuration of Hatari (sound, display, keyboard...). The
    options given by the launcher take precedence over it.

*/usr/share/doc/wierdditheringscreen-by-noand505-atari/dither.txt*
:   The text released with the screen.

# INFOS
https://www.pouet.net/prod.php?which=97817

# BUGS
No known bugs. The name of the package keeps the spelling "wierd" of its
first version.

# SEE ALSO
**hatari**(1)

# AUTHORS
The screen was made by NO/Escape, with music by 505/Checkpoint.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
