% magicbiniou-by-eclipse(6) Magic Biniou User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Eclipse
% 2026-12-05

# NAME
magicbiniou-by-eclipse - run the MS-DOS demo Magic Biniou by Eclipse in DOSBox-X

# SYNOPSIS
**magicbiniou-by-eclipse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Magic Biniou** is a demo for MS-DOS made by the French group Eclipse
for the Volcanic Party 2, in March 1996, where it won the combined demo
competition. This is version 1.01 of June 1996, which fixes the Gravis
UltraSound support. It runs on EOS 2.07, the DOS extender of Eclipse.

Music: Rez. Eclipse was then Hacker Croll and Light Show (code), Zany
Bird and Profil (graphics), and Rez (music).

**magicbiniou-by-eclipse** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h and the CPU speed set to the maximum.
DOSBox-X quits at the end of the demo.

DOSBox-X starts in full screen, without its menu bar. **F12+F**
toggles full screen and **Ctrl+F9** quits.

# OPTIONS
Only one option can be given.

**\-\-window**
:   Start the demo in a window.

**\-\-fullscreen**
:   Start the demo in full screen (the default).

**\-\-debug**
:   Start DOSBox-X on the drive of the demo, without running it. Type
    **MAGIC** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/magicbiniou-by-eclipse/MAGIC.EXE*
:   The MS-DOS executable of the demo, with its data.

*/usr/share/magicbiniou-by-eclipse/magicbiniou-by-eclipse.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/magicbiniou-by-eclipse/MAGIC.DOC*, */usr/share/doc/magicbiniou-by-eclipse/ECLIPSE.NFO*
:   The texts released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=209

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Eclipse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
