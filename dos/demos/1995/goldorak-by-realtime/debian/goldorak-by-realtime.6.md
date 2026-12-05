% goldorak-by-realtime(6) Goldorak User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Realtime
% 2026-12-04

# NAME
goldorak-by-realtime - run the MS-DOS demo Goldorak by Realtime in DOSBox-X

# SYNOPSIS
**goldorak-by-realtime** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Goldorak** is a demo for MS-DOS made by the French group Realtime,
released on 23 June 1995, which ranked 1st in the PC demo competition of
Somewhere in Holland 1995. Its four parts (intro, takeoff, fight, end)
tell the story of the robot Goldorak. The music needs a Gravis
UltraSound.

Code, graphics and sound system: Mythos and Scarfman. Music: The Tac-Tac
Family (TOF and Vlad), Mythos, Scarfman.

**goldorak-by-realtime** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. During the demo,
**Enter** jumps to the next part and **Esc** quits. DOSBox-X quits at
the end of the demo.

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
    **GOLDORAK** to start it, or **GOLDORAK** followed by a number from
    1 to 4 to start it from that part.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/goldorak-by-realtime/GOLDORAK.EXE.init*
:   The MS-DOS executable of the demo. It opens itself in read-write
    mode: the launcher puts a writable copy, named GOLDORAK.EXE, in a
    working directory private to the user,
    *$XDG_RUNTIME_DIR/goldorak-by-realtime*, removed when DOSBox-X quits.

*/usr/share/goldorak-by-realtime/goldorak-by-realtime.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/goldorak-by-realtime/GOLDORAK.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=3404

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Realtime.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
