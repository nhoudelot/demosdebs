% iwgiwrm-by-dentifrice(6) If I was a Girl, I would rape myself User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Dentifrice
% 2026-12-03

# NAME
iwgiwrm-by-dentifrice - run the MS-DOS intro If I was a Girl, I would rape myself by Dentifrice in DOSBox-X

# SYNOPSIS
**iwgiwrm-by-dentifrice** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**If I was a Girl, I would rape myself** is a 64k intro for MS-DOS made
by the French group Dentifrice for the Volcanic Party 2 in March 1996,
where it ranked 3rd in the combined intro competition. It is written in
assembly language, and plays its music on a Gravis UltraSound.

Code: Remdy. Graphics: NTSC, Easy. GUS music: Gandbox. Sound system:
Mikmak.

**iwgiwrm-by-dentifrice** starts the intro in DOSBox-X, with an emulated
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
    **DEN-GIRL** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/iwgiwrm-by-dentifrice/DEN-GIRL.EXE*
:   The MS-DOS executable of the intro.

*$XDG_RUNTIME_DIR/iwgiwrm-by-dentifrice/*
:   The working directory of the user mounted as drive X:, with links to
    the files of the intro and the file REMDYSUX.TMP written by the
    intro, removed when DOSBox-X quits.

*/usr/share/iwgiwrm-by-dentifrice/iwgiwrm-by-dentifrice.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/iwgiwrm-by-dentifrice/DEN-GIRL.TXT.gz*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=905

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Dentifrice.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
