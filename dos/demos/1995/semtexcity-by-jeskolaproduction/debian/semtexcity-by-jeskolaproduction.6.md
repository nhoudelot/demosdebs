% semtexcity-by-jeskolaproduction(6) Semtex City User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jeskola! Productions
% 2026-12-04

# NAME
semtexcity-by-jeskolaproduction - run the MS-DOS demo Semtex City by Jeskola! Productions in DOSBox-X

# SYNOPSIS
**semtexcity-by-jeskolaproduction** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Semtex City** is a demo for MS-DOS made by the Finnish group Jeskola!
Productions in the night before Juhla 1995, where it ranked 1st in the
PC demo competition. The music needs a Gravis UltraSound with at least
512 KB.

Code and music: Taika-Jim. Graphics: Kowtow, Jate. Vector logo:
Reward / Complex.

**semtexcity-by-jeskolaproduction** starts the demo in DOSBox-X, with an
emulated Gravis UltraSound and the CPU speed set to the maximum.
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
    **SEMTEX** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/semtexcity-by-jeskolaproduction/SEMTEX.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/semtexcity-by-jeskolaproduction/SEMTEX.MOD.init*
:   The music of the demo. The demo opens it in read-write mode: the
    launcher puts a writable copy, named SEMTEX.MOD, in a working
    directory private to the user,
    *$XDG_RUNTIME_DIR/semtexcity-by-jeskolaproduction*, removed when
    DOSBox-X quits.

*/usr/share/semtexcity-by-jeskolaproduction/semtexcity-by-jeskolaproduction.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/semtexcity-by-jeskolaproduction/SEMTEX.TXT*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=4741

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Jeskola! Productions.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
