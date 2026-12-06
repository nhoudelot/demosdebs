% kannykkamafia-by-revengetheperse(6) kännykkä mafia User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Revenge The Perse
% 2026-12-05

# NAME
kannykkamafia-by-revengetheperse - run the MS-DOS demo kännykkä mafia by Revenge The Perse in DOSBox-X

# SYNOPSIS
**kannykkamafia-by-revengetheperse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**kännykkä mafia** ("mobile phone mafia") is a demo for MS-DOS made by
the Finnish group Revenge The Perse (RTP), ranked 10th in the PC demo
competition of Elevator 2000. The music is played by MIDAS on a Gravis
UltraSound or a Sound Blaster.

Code and graphics: Jans-peter. Music: Dalai laama.

**kannykkamafia-by-revengetheperse** starts the demo in DOSBox-X, with
an emulated Gravis UltraSound and the CPU speed set to the maximum.
After the loading of the music and the graphics, the demo waits for a
key ("All done - hit anykey"): the launcher answers it with Enter.
DOSBox-X quits at the end of the demo, after about two minutes.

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
    **MAFIA** to start it, then press a key after the loading.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/kannykkamafia-by-revengetheperse/MAFIA.EXE*, */usr/share/kannykkamafia-by-revengetheperse/CWSDPMI.EXE*
:   The MS-DOS executable of the demo (DJGPP) and its DPMI host.

*/usr/share/kannykkamafia-by-revengetheperse/MAFIA.DAT*
:   The data of the demo.

*/usr/share/kannykkamafia-by-revengetheperse/kannykkamafia-by-revengetheperse.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/kannykkamafia-by-revengetheperse*
:   The working directory private to the user, with links to the files
    of the demo, mounted by DOSBox-X: the demo writes its music to
    TEMP.XM there. It is removed when DOSBox-X quits.

# INFOS
https://www.pouet.net/prod.php?which=4727

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Revenge The Perse.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
