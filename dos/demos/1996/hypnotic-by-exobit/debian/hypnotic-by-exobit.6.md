% hypnotic-by-exobit(6) Hypnotic User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Exobit
% 2026-12-05

# NAME
hypnotic-by-exobit - run the MS-DOS demo Hypnotic by Exobit in DOSBox-X

# SYNOPSIS
**hypnotic-by-exobit** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Hypnotic** is the first demo of the Spanish group Exobit, shown as a
beta version at the Euskal Party IV in July 1996, where it ranked 2nd in
the PC demo competition. This is the final version of February 1997,
with Sound Blaster support. It is written in assembler, with real time
3D scenes (transparent bubbles, a textured planet, a fire star, a girl,
fireworks) in a 320x240 mode, and the XM player of the group.

Code and 3D engine: Khroma. Music, XM player, fireworks: Mentat.
Graphics: Artqvo.

**WARNING:** some visual effects of this demo may be dangerous for
people with epilepsy.

**hypnotic-by-exobit** copies HYPNOTIC.DAT to a working directory of the
user, then starts the demo in DOSBox-X, with an emulated Gravis
UltraSound at port 240h and the CPU speed set to the maximum. DOSBox-X
quits at the end of the demo.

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
    **HYPNOTIC** to start it.

**\-\-version**
:   Display the launcher name and the copyright information, then exit.

**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/share/hypnotic-by-exobit/HYPNOTIC.EXE*
:   The MS-DOS executable of the demo, with the PMODE extender.

*/usr/share/hypnotic-by-exobit/HYPNOTIC.DAT.init*
:   The data of the demo, copied to the working directory.

*/usr/share/hypnotic-by-exobit/hypnotic-by-exobit.conf*
:   The DOSBox-X configuration used by the launcher.

*$XDG_RUNTIME_DIR/hypnotic-by-exobit/*
:   The working directory of the demo, removed when DOSBox-X quits.

*/usr/share/doc/hypnotic-by-exobit/HYPNOTIC.NFO*
:   The text released with the demo (SPANISH.NFO in Spanish).

# INFOS
https://www.pouet.net/prod.php?which=1645

https://github.com/khromalabs/Hypnotic (sources of the demo)

# BUGS
No known bugs.

# SEE ALSO
**dosbox-x**(1)

# AUTHORS
The demo was made by Exobit.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
