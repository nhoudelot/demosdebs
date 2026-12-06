% final-by-unknown-atari(6) final User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Zork of S.O.T.E.
% 2026-12-06

# NAME
final-by-unknown-atari - run the Atari ST scroller screen final by Zork of S.O.T.E. in Hatari

# SYNOPSIS
**final-by-unknown-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**final** is a small Atari ST screen with a three-bitplane bending
scroller. Its scroll text says that the code was written by Zork of
S.O.T.E. at the Mega-Leif convention in Uppsala, Sweden, in 1992, and
that the text was typed in January 1997 in the STonX emulator. The music
was ripped by Jacky of ACF.

**final-by-unknown-atari** starts the screen in the Hatari emulator, as
an Atari STe with 2 MB of memory and the EmuTOS ROM. The program is in
the AUTO folder of an emulated hard disk: EmuTOS starts it at boot.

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
*/usr/share/final-by-unknown-atari/harddrive/auto/final.prg*
:   The Atari ST program of the screen.

*/usr/share/hatari/tos.img*
:   The EmuTOS ROM image, from the package hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   The configuration of Hatari (sound, display, keyboard...). The
    options given by the launcher take precedence over it.

# BUGS
No known bugs. The name of the package says "unknown" because the
author was not known when it was made.

# SEE ALSO
**hatari**(1)

# AUTHORS
The screen was made by Zork of S.O.T.E.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
