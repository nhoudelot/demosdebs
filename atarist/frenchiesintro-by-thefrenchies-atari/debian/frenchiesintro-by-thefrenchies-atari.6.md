% frenchiesintro-by-thefrenchies-atari(6) Frenchies Intro User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Frenchies
% 2026-12-06

# NAME
frenchiesintro-by-thefrenchies-atari - run the Atari ST 96k intro Frenchies Intro in Hatari

# SYNOPSIS
**frenchiesintro-by-thefrenchies-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Frenchies Intro** is a 96k intro for the Atari ST made by The
Frenchies, a French cooperation of the groups Alive, Checkpoint, Dune,
MJJ Prod, Paradize and Sector One, for the Outline 2004 party. It
ranked 4th in the Atari 96k competition.

**frenchiesintro-by-thefrenchies-atari** starts the intro in the Hatari
emulator, as an Atari STe with 2 MB of memory and the EmuTOS ROM. The
program is in the AUTO folder of an emulated hard disk: EmuTOS starts it
at boot.

The intro first asks to press SPACE to enter it (any other key leaves
it). After 10 seconds, the launcher presses SPACE through the command
FIFO of Hatari. If a key is pressed before, the intro does not start:
quit and start the launcher again.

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
*/usr/share/frenchiesintro-by-thefrenchies-atari/harddrive/auto/96ko.prg*
:   The Atari ST program of the intro.

*/usr/share/hatari/tos.img*
:   The EmuTOS ROM image, from the package hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   The configuration of Hatari (sound, display, keyboard...). The
    options given by the launcher take precedence over it.

*$XDG_RUNTIME_DIR/frenchiesintro-by-thefrenchies-atari-<pid>.fifo*
:   The command FIFO of Hatari, created and deleted by Hatari (in */tmp*
    when **XDG_RUNTIME_DIR** is not set).

# INFOS
https://www.pouet.net/prod.php?which=12054

# BUGS
No known bugs.

# SEE ALSO
**hatari**(1)

# AUTHORS
The intro was made by The Frenchies.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
