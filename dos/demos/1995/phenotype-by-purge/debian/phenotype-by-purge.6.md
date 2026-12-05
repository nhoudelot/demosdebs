% phenotype-by-purge(6) Phenotype User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Purge
% 2026-12-04

# NAME
phenotype-by-purge - run the MS-DOS demo Phenotype by Purge in DOSBox-X

# SYNOPSIS
**phenotype-by-purge** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Phenotype** is a coder demo for MS-DOS made in three weeks by the
German group Purge, ranked 3rd in the PC demo competition of Wired 1995.
This is the fixed version of 27 December 1995. The music, a DMF module,
is played on the Gravis UltraSound or the Sound Blaster.

Code: Hoodoo, HSMF. Music: Faun. Graphics: The Räd-Äd.

**phenotype-by-purge** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound at port 240h, IRQ 5, DMA 3 and the speed of an
i486DX2-66. The demo first shows a sound setup menu: the launcher keeps
Gravis Ultrasound, selects port 240h, IRQ 5 and DMA 3, then starts the
demo, with the **AUTOTYPE** command of DOSBox-X. DOSBox-X quits at the
end of the demo.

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
    **PHENOTYP** to start it, then in the menu (arrow keys) keep Gravis
    Ultrasound, select port 240h, IRQ 5 and DMA 3, and press **Enter**.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/phenotype-by-purge/PHENOTYP.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/phenotype-by-purge/PHENOTYP.PUR*
:   The data of the demo.

*/usr/share/phenotype-by-purge/HER.DMF.init*
:   The music of the demo. The demo opens it in read-write mode: the
    launcher puts a writable copy, named HER.DMF, in a working directory
    private to the user, *$XDG_RUNTIME_DIR/phenotype-by-purge*, removed
    when DOSBox-X quits.

*/usr/share/phenotype-by-purge/phenotype-by-purge.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/phenotype-by-purge/PHENOTYP.INF*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=1522

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Purge.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
