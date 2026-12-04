% lemuseum-by-jff(6) Le Museum User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Just For Fun
% 2026-12-04

# NAME
lemuseum-by-jff - run the MS-DOS intro Le Museum by Just For Fun in DOSBox-X

# SYNOPSIS
**lemuseum-by-jff** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Le Museum** is a 64k intro for MS-DOS made by the French group Just
For Fun (JFF). It was coded in two days at the Slach 3 party in La Teste
de Buch, France, in July 2001, where it ranked 4th.

Code: Cleaner. Graphics: Exocet. Music: Benji.

The archive contains two versions. **MUSE-GUS.EXE** is the party
version, for the Gravis UltraSound only. **JFF-MUSE.EXE** is the final
version of December 2001, which supports the Gravis UltraSound and the
Sound Blaster cards, with some speed optimisations.

**lemuseum-by-jff** starts the party version in DOSBox-X, with an
emulated Gravis UltraSound at port 240h and the CPU speed set to the
maximum. The intro first asks for the port of the card: the launcher
answers **4** (240h) with the **AUTOTYPE** command of DOSBox-X. DOSBox-X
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
    **MUSE-GUS** to start the party version, then **4** at the port
    prompt, or **JFF-MUSE** to start the final version.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/lemuseum-by-jff/MUSE-GUS.EXE*
:   The MS-DOS executable of the party version.

*/usr/share/lemuseum-by-jff/JFF-MUSE.EXE.init*
:   The MS-DOS executable of the final version, copied to
    *$XDG_RUNTIME_DIR/lemuseum-by-jff/JFF-MUSE.EXE* at startup, as it
    opens itself in read-write mode.

*$XDG_RUNTIME_DIR/lemuseum-by-jff/*
:   The working directory of the user mounted as drive X:, with links to
    the files of the intro, removed when DOSBox-X quits.

*/usr/share/lemuseum-by-jff/lemuseum-by-jff.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/lemuseum-by-jff/JFF-MUSE.NFO*
:   The text released with the intro.

# INFOS
https://www.pouet.net/prod.php?which=3254

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Just For Fun.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
