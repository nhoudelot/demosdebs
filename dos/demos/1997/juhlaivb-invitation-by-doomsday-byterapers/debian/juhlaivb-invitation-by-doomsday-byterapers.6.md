% juhlaivb-invitation-by-doomsday-byterapers(6) Juhla IVb Invitation User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Doomsday & Byterapers
% 2026-12-05

# NAME
juhlaivb-invitation-by-doomsday-byterapers - run the MS-DOS invitation intro Juhla IVb Invitation in DOSBox-X

# SYNOPSIS
**juhlaivb-invitation-by-doomsday-byterapers** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Juhla IVb Invitation** is an invitation intro for MS-DOS made by the
Finnish groups Doomsday and Byterapers for their party Juhla IVb, "Koko
Perheen Multimediatapahtuma", held in Raahe (Finland) from 7 to 9 March
1997. Its music is played by the MIDAS Sound System.

Code: Doom, Micron, Wode. Music: Swallow.

**juhlaivb-invitation-by-doomsday-byterapers** starts the intro in
DOSBox-X, with an emulated Gravis UltraSound at port 240h and the CPU
speed set to the maximum. DOSBox-X quits at the end of the intro.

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
    **JUHLA** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/juhlaivb-invitation-by-doomsday-byterapers/juhla.exe*
:   The MS-DOS executable of the intro, with the DOS/32A extender.

*/usr/share/juhlaivb-invitation-by-doomsday-byterapers/juhla.xm*
:   The music of the intro.

*/usr/share/juhlaivb-invitation-by-doomsday-byterapers/juhlaivb-invitation-by-doomsday-byterapers.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/juhlaivb-invitation-by-doomsday-byterapers/juhla.nfo*
:   The information about the party, in Finnish.

# INFOS
https://www.pouet.net/prod.php?which=5532

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The intro was made by Doomsday and Byterapers. This product uses DOS/32
Advanced DOS Extender technology.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
