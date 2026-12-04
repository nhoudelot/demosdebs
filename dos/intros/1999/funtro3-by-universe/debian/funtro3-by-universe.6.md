% funtro3-by-universe(6) Funtro-3 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,UniVerse
% 2026-12-04

# NAME
funtro3-by-universe - run the MS-DOS intro Funtro-3 by UniVerse in DOSBox-X

# SYNOPSIS
**funtro3-by-universe** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Funtro-3** is a 64k intro for MS-DOS made by the group UniVerse,
released in March 1999. It ranked 3rd in the PC 64k intro competition
of ByteFall 1999. As its text says, it shows some music, a 3D effect and
a picture. Music: Manwe.

**funtro3-by-universe** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound at port 240h, IRQ 5 and DMA 3, and the CPU speed set
to the maximum. The intro first shows a sound card menu, then asks for
the settings of the card: the launcher answers **1** (Gravis
UltraSound), **n** (no default settings), **4** (240h), **5** (IRQ 5)
and **3** (DMA 3) with the **AUTOTYPE** command of DOSBox-X. DOSBox-X
quits at the end of the intro.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the intro in a window.

**\-\-fullscreen**
:   Start the intro in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the intro, without running it. Type
    **FUNTRO3!** to start it, then **1**, **n**, **4**, **5** and **3**
    at the sound card questions.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/funtro3-by-universe/FUNTRO3!.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/funtro3-by-universe/funtro3-by-universe.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/funtro3-by-universe/*
:   The working directory of the user mounted as drive X:, with links to
    the files of the intro, removed when DOSBox-X quits.

*$XDG_RUNTIME_DIR/funtro3-by-universe/MUSIC2.S3M*
:   The music written by the intro when it starts.

*/usr/share/doc/funtro3-by-universe/FILE_ID.DIZ*
:   The description released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=6618

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by UniVerse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
