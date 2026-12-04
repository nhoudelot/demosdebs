% pretaporter-by-concept(6) Prêt à porter User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Concept
% 2026-12-04

# NAME
pretaporter-by-concept - run the MS-DOS intro Prêt à porter by Concept in DOSBox-X

# SYNOPSIS
**pretaporter-by-concept** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Prêt à porter** is a 64k intro for MS-DOS made by the Spanish group
Concept. It won the 64k intro competition of Fallas Party 2000. This is
the final version. The music is played by the Useless Sound System 1.1
by FreddyV/Useless.

Code: Ago. Graphics: Bugnick. Music: Naif.

**pretaporter-by-concept** starts the intro in DOSBox-X, with an
emulated Gravis UltraSound at port 240h and the CPU speed set to the
maximum. The sound setup of the intro first asks for the sound card,
then for its port: the launcher presses **Enter** twice with the
**AUTOTYPE** command of DOSBox-X, to accept the Gravis UltraSound and
the port 240h. DOSBox-X quits at the end of the intro.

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
    **PRET** to start it, then press **Enter** at the two prompts of
    the sound setup.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/pretaporter-by-concept/pret.exe*
:   The MS-DOS executable of the intro.

*/usr/share/pretaporter-by-concept/pretaporter-by-concept.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/pretaporter-by-concept/pret.nfo*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=243

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Concept.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
