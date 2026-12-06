% flashback-by-thecarebears-atari(6) Flashback User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Carebears
% 2026-12-06

# NAME
flashback-by-thecarebears-atari - run the Atari ST demo Flashback by The Carebears in Hatari

# SYNOPSIS
**flashback-by-thecarebears-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Flashback** is a demo for the Atari ST made by the Swedish group The
Carebears, released in 1993 on a floppy disk.

**flashback-by-thecarebears-atari** starts the demo in the Hatari
emulator, as an Atari ST with 2 MB of memory and the EmuTOS ROM, with
the floppy disk image in drive A:, write-protected. The demo boots from
the floppy disk: loading takes about 40 seconds on a black screen.

Hatari starts in full screen, without its status bar.
**F11** (or **AltGr+F**) toggles full screen, **F12** opens the options
of Hatari, **AltGr+X** toggles the maximum speed (to load faster) and
**AltGr+Q** quits, without confirmation.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the demo in a window.

**\-\-fullscreen**
:   Start the demo in full screen (the default).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/flashback-by-thecarebears-atari/FLASH.MSA*
:   The floppy disk image of the demo.

*/usr/share/hatari/tos.img*
:   The EmuTOS ROM image, from the package hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   The configuration of Hatari (sound, display, keyboard...). The
    options given by the launcher take precedence over it.

# INFOS
https://www.pouet.net/prod.php?which=11784

# BUGS
No known bugs.

# SEE ALSO
**hatari**(1)

# AUTHORS
The demo was made by The Carebears.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
