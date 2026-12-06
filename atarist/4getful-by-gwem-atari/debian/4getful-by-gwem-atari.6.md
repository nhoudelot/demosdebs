% 4getful-by-gwem-atari(6) 4getful User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,gwEm
% 2026-12-06

# NAME
4getful-by-gwem-atari - run the Atari STe 4k intro 4getful by gwEm in Hatari

# SYNOPSIS
**4getful-by-gwem-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**4getful** is a 4k intro for the Atari STe made by gwEm. It won the
combined 4k intro competition of the Outline 2006 party.

**4getful-by-gwem-atari** starts the STe version of the intro in the
Hatari emulator, as an Atari STe with 2 MB of memory and the EmuTOS
ROM. The program is in the AUTO folder of an emulated hard disk: EmuTOS
starts it at boot.

Hatari starts in full screen, without its status bar.
**F11** (or **AltGr+F**) toggles full screen, **F12** opens the options
of Hatari and **AltGr+Q** quits, without confirmation.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the intro in a window.

**\-\-fullscreen**
:   Start the intro in full screen (the default).

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/4getful-by-gwem-atari/harddrive/auto/out_ste.prg*
:   The Atari STe program of the intro.

*/usr/share/hatari/tos.img*
:   The EmuTOS ROM image, from the package hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   The configuration of Hatari (sound, display, keyboard...). The
    options given by the launcher take precedence over it.

# INFOS
https://www.pouet.net/prod.php?which=24961

# BUGS
No known bugs.

# SEE ALSO
**hatari**(1)

# AUTHORS
The intro was made by gwEm.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
