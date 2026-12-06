% babelfish-by-thesiriuscyberneticscorporation-atari(6) Babelfish User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Sirius Cybernetics Corporation
% 2026-12-06

# NAME
babelfish-by-thesiriuscyberneticscorporation-atari - run the Atari ST 4k intro Babelfish by TSCC in Hatari

# SYNOPSIS
**babelfish-by-thesiriuscyberneticscorporation-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Babelfish** is a 4k intro for the Atari ST made by The Sirius
Cybernetics Corporation (TSCC) for the Inter Jam 1998 party, where it
ranked 3rd in the Atari 4k intro competition.

Code: Llama. Music remix: Dynacore, 42 Bastian.

**babelfish-by-thesiriuscyberneticscorporation-atari** starts the intro
in the Hatari emulator, as an Atari STe with 2 MB of memory and the
EmuTOS ROM. The program is in the AUTO folder of an emulated hard disk:
EmuTOS starts it at boot.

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
*/usr/share/babelfish-by-thesiriuscyberneticscorporation-atari/harddrive/auto/FISH.PRG*
:   The Atari ST program of the intro.

*/usr/share/hatari/tos.img*
:   The EmuTOS ROM image, from the package hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   The configuration of Hatari (sound, display, keyboard...). The
    options given by the launcher take precedence over it.

*/usr/share/doc/babelfish-by-thesiriuscyberneticscorporation-atari/BABEL.TXT*
:   The text released with the intro (code page 437).

# INFOS
https://www.pouet.net/prod.php?which=979

# BUGS
No known bugs.

# SEE ALSO
**hatari**(1)

# AUTHORS
The intro was made by The Sirius Cybernetics Corporation.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
