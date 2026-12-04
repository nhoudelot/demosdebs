% jade-by-eclipse(6) Jade User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Eclipse
% 2026-12-03

# NAME
jade-by-eclipse - run the MS-DOS intro Jade by Eclipse in DOSBox-X

# SYNOPSIS
**jade-by-eclipse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Jade** is a 64k intro for MS-DOS made by the French group Eclipse for
the 64k intro competition of The Party 1994, where it was not shown. It
then ranked 1st in the combined intro competition at Volcanic 1995.
The music is played by GusPlay 1.5 by Robban/Cascada, and needs a
Gravis UltraSound.

Code: Light Show. Graphics: Zany Bird, Profil. Music: Rez.

**jade-by-eclipse** starts the intro in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum.
The intro first asks for the port of the card: the launcher answers
**4** (240h) with the **AUTOTYPE** command of DOSBox-X. DOSBox-X quits
at the end of the intro.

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
    **JADE** to start it, then **4** at the port prompt.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/jade-by-eclipse/JADE.EXE*
:   The MS-DOS executable of the intro.

*/usr/share/jade-by-eclipse/jade-by-eclipse.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/jade-by-eclipse/JADE.DOC*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=95

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Eclipse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
