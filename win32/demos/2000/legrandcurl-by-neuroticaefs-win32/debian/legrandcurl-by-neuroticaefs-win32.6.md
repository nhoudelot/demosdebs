% legrandcurl-by-neuroticaefs-win32(6) Le grand curl User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Neurotica e.f.s
% 2026-12-08

# NAME
legrandcurl-by-neuroticaefs-win32 - launcher for the Le grand curl demo by Neurotica e.f.s

# SYNOPSIS
**legrandcurl-by-neuroticaefs-win32** [**\--help** | **\--version**]

# DESCRIPTION
**legrandcurl-by-neuroticaefs-win32** starts *Le grand curl*, a Windows
demo by Neurotica e.f.s, ranked 10th in the PC 3D accelerated demo compo
at Dreamhack 2000.

The Windows executable stub.exe is run with **wine**(1), in the Wine
prefix *~/.wine*, and draws with the Direct3D of Wine. A configuration
window, "Neurotica Demo System", opens first: keep the rendering device,
choose the resolution and the color depth, tick "Fullscreen" ("No Sound"
mutes the demo), then click "Run!".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose the
largest resolution offered there.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, instead of full
    screen, without gamescope.
    Example: `APP_RES=1024x768 legrandcurl-by-neuroticaefs-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the resolution chosen in the configuration window.

# FILES
*/usr/share/win32/apps/legrandcurl-by-neuroticaefs-win32/*
:   The demo files: stub.exe, b2k.dll, the parts of the demo (data),
    gfx, music.mp3 and the link bass.dll to the BASS 0.8a library of the
    bassdll08a-win32 package.

*/etc/legrandcurl-by-neuroticaefs-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen resolution, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=5150

# AUTHORS
Le grand curl was made by Neurotica e.f.s: .psp, Freaking Dooz,
Colorblind, S!r Charles, Silverstance and Arvid.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
