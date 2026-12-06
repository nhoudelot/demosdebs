% 4kker-by-checkpoint-atari(6) 4KKER User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Checkpoint
% 2026-12-06

# NAME
4kker-by-checkpoint-atari - run the Atari ST 4k intro 4KKER by Checkpoint in Hatari

# SYNOPSIS
**4kker-by-checkpoint-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**4KKER** is a 4k intro for the Atari ST made by Checkpoint at the
Outline 2006 party, from the source of a crack intro. It ranked 2nd in
the combined 4k intro competition.

**4kker-by-checkpoint-atari** starts the intro in the Hatari emulator,
as an Atari STe with 2 MB of memory and the EmuTOS ROM. The program is
in the AUTO folder of an emulated hard disk: EmuTOS starts it at boot.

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
*/usr/share/4kker-by-checkpoint-atari/harddrive/auto/4KKER.PRG*
:   The Atari ST program of the intro.

*/usr/share/hatari/tos.img*
:   The EmuTOS ROM image, from the package hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   The configuration of Hatari (sound, display, keyboard...). The
    options given by the launcher take precedence over it.

*/usr/share/doc/4kker-by-checkpoint-atari/4KKER.NFO*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=25104

# BUGS
No known bugs.

# SEE ALSO
**hatari**(1)

# AUTHORS
The intro was made by Checkpoint.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
