% insectjazz-by-damage(6) Insect Jazz User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Damage
% 2026-12-05

# NAME
insectjazz-by-damage - run the MS-DOS demo Insect Jazz by Damage in DOSBox-X

# SYNOPSIS
**insectjazz-by-damage** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Insect Jazz** is a "lo-fi" demo for MS-DOS made by the Finnish group
Damage, ranked 3rd in the PC demo competition of Elevator 2000. The
music, an Impulse Tracker module, is played by MIDAS on a Gravis
UltraSound or a Sound Blaster.

Code: ther. Graphics: teppo-. Music: db_.

**insectjazz-by-damage** starts the demo in DOSBox-X, with an emulated
Gravis UltraSound, the normal CPU core and the CPU speed set to the
maximum. MIDAS detects the Gravis UltraSound by itself. DOSBox-X quits
at the end of the demo, after about two minutes and a half.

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
    **INSECT** to start it, or **INSECT M** to choose the sound card in
    the setup of MIDAS.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/insectjazz-by-damage/INSECT.EXE*
:   The MS-DOS executable of the demo, with the DOS/32A extender.

*/usr/share/insectjazz-by-damage/JAZZ.DAT*, */usr/share/insectjazz-by-damage/KIMONO.KEU*, */usr/share/insectjazz-by-damage/ISOD.IT*
:   The data and the music of the demo.

*/usr/share/insectjazz-by-damage/insectjazz-by-damage.conf*
:   The DOSBox-X configuration used by the launcher.

# INFOS
https://www.pouet.net/prod.php?which=686

# BUGS
With the dynamic CPU core of DOSBox-X, the demo stops after 40 seconds:
the launcher uses the normal core.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Damage.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
