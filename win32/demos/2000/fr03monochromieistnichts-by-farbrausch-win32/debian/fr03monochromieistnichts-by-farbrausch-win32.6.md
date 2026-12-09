% fr03monochromieistnichts-by-farbrausch-win32(6) fr-03: monochromie ist nichts User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-08

# NAME
fr03monochromieistnichts-by-farbrausch-win32 - launcher for the fr-03: monochromie ist nichts demo by Farbrausch

# SYNOPSIS
**fr03monochromieistnichts-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr03monochromieistnichts-by-farbrausch-win32** starts *fr-03:
monochromie ist nichts*, a Windows demo by Farbrausch, shown in the PC
demo compo at Mekka & Symposium 2000 (not ranked).

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the DirectDraw and Direct3D 7 of Wine. A setup
window opens first: keep the default settings ("DirectDraw HAL", the
Wine Direct3D 7 T&L device, 640x480x16), then start the demo.

The demo writes a debug log, fvs32dbg.txt, in its own directory. The
launcher copies an empty one to */tmp/fr03monochromieistnichts-by-farbrausch-win32/*,
where the installed file links to, and removes it when the demo ends:
the demo crashes when it cannot write this file.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
640x480 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode.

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
    Example: `APP_RES=800x600 fr03monochromieistnichts-by-farbrausch-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the mode chosen in the setup window.

# FILES
*/usr/share/win32/apps/fr03monochromieistnichts-by-farbrausch-win32/*
:   The demo files: fvs32.exe, IMS.DLL (the music player), OBJEKT.PAQ,
    Scene.scr, fvs32dbg.txt.init (the empty debug log) and the link
    fvs32dbg.txt.

*/tmp/fr03monochromieistnichts-by-farbrausch-win32/fvs32dbg.txt*
:   The debug log written by the demo while it runs.

*/etc/fr03monochromieistnichts-by-farbrausch-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen mode, and if the
demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1403

# AUTHORS
fr-03: monochromie ist nichts was made by Farbrausch: code by Torus,
Yoda, Ryg, Chaos and kb, graphics by ck and Fiver, music by rp.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
