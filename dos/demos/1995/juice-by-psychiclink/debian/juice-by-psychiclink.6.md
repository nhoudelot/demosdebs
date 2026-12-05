% juice-by-psychiclink(6) Juice User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Psychic Link
% 2026-12-04

# NAME
juice-by-psychiclink - run the MS-DOS demo Juice by Psychic Link in DOSBox-X

# SYNOPSIS
**juice-by-psychiclink** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Juice** (the second act) is a demo for MS-DOS made by the British
group Psychic Link, ranked 2nd in the PC demo competition of Assembly
1995. This is the party version, released on 11 August 1995. The music,
made with their own DisorderTracker 2.0, is played on the Gravis
UltraSound or the Sound Blaster.

Code: Statix, S-Cubed. Graphics: Statix. Music: Skywalker.

**juice-by-psychiclink** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound and the CPU speed set to the maximum. The demo first
shows the detected sound card: the launcher accepts it with **Enter**,
typed by the **AUTOTYPE** command of DOSBox-X. DOSBox-X quits at the end
of the demo.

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
    **JUICE** to start it, then press **Enter** to accept the sound card.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/juice-by-psychiclink/JUICE.EXE*
:   The MS-DOS executable of the demo.

*/usr/share/juice-by-psychiclink/juice-by-psychiclink.conf*
:   The DOSBox-X configuration used by the launcher.

*/usr/share/doc/juice-by-psychiclink/JUICE.NFO*
:   The text released with the demo.

# INFOS
https://www.pouet.net/prod.php?which=69

# BUGS
Without sound, the demo may never move on from the tunnel screen (known
bug of the party version, described in JUICE.NFO).

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Psychic Link.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
