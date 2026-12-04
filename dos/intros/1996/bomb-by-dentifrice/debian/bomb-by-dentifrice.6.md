% bomb-by-dentifrice(6) Bomberman Attitude User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Dentifrice
% 2026-12-03

# NAME
bomb-by-dentifrice - run the MS-DOS intro Bomberman Attitude by Dentifrice in DOSBox-X

# SYNOPSIS
**bomb-by-dentifrice** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Bomberman Attitude** is a 64k intro for MS-DOS made by the French
group Dentifrice. A preview was shown at the Saturne Party 1996, where
it ranked 5th in the PC intro competition; the package contains the
final version. The music is played on a Gravis UltraSound.

Code: Remdy, Kezax. Graphics: NTSC. Additional graphics: Easy,
Exocet/JFF. Music: JD/Implant. Sound system: Mikmak.

**bomb-by-dentifrice** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. DOSBox-X mounts
a working directory private to the user as drive X:, where the intro
can write its file REMDYSUX.TMP. DOSBox-X quits at the end of the intro.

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
    **DEN-BOMB** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/bomb-by-dentifrice/DEN-BOMB.EXE*
:   The MS-DOS executable of the intro.

*$XDG_RUNTIME_DIR/bomb-by-dentifrice/*
:   The working directory of the user mounted as drive X:, with links to
    the files of the intro and the file REMDYSUX.TMP written by the
    intro, removed when DOSBox-X quits.

*/usr/share/bomb-by-dentifrice/bomb-by-dentifrice.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/bomb-by-dentifrice/DEN-BOMB.TXT*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=1126

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Dentifrice.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
