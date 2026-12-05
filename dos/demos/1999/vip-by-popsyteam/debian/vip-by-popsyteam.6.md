% vip-by-popsyteam(6) VIP 1 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Popsy Team
% 2026-12-05

# NAME
vip-by-popsyteam - run the MS-DOS invitation demo VIP 1 by Popsy Team in DOSBox-X

# SYNOPSIS
**vip-by-popsyteam** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**VIP 1** is a demo for MS-DOS made by the French group Popsy Team,
ranked 2nd in the PC demo competition of the Arf!Party 1999. It invites
to the Very Important Party, held in Saint-Priest near Lyon in July
1999. The music is played by MIDAS on a Gravis UltraSound or a Sound
Blaster.

Code: U2 and G-Hell. 2D graphics and design: G-Hell, KilliaN and U2. 3D
modelling: G-Hell and SirPsycho. Music: remix by U2 of Tiara by
Symbiote.

**vip-by-popsyteam** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. At startup, the
launcher accepts the sound setup of MIDAS and chooses the video mode 4
(320x200, 32 bits per pixel). At the end, the demo shows the invitation
text in a loop: **Escape** quits it, and DOSBox-X with it.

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
    **VIP** to start it, or **POPSY** to see the members of Popsy Team.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/vip-by-popsyteam/VIP.EXE.init*
:   The MS-DOS executable of the demo, with its data. It opens itself in
    read-write mode: the launcher puts a writable copy, named VIP.EXE,
    in a working directory private to the user,
    *$XDG_RUNTIME_DIR/vip-by-popsyteam*, removed when DOSBox-X quits.

*/usr/share/vip-by-popsyteam/POPSY.COM*
:   A small program that shows the members of Popsy Team.

*/usr/share/vip-by-popsyteam/vip-by-popsyteam.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=47

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Popsy Team.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
