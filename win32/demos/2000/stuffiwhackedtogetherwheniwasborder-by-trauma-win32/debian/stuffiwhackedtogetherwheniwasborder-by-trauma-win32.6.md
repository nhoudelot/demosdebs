% stuffiwhackedtogetherwheniwasborder-by-trauma-win32(6) Stuff I whacked together when I was bored User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Trauma
% 2026-12-08

# NAME
stuffiwhackedtogetherwheniwasborder-by-trauma-win32 - launcher for the Stuff I whacked together when I was bored demo by Trauma

# SYNOPSIS
**stuffiwhackedtogetherwheniwasborder-by-trauma-win32** [**\--help** | **\--version**]

# DESCRIPTION
**stuffiwhackedtogetherwheniwasborder-by-trauma-win32** starts *Stuff I
whacked together when I was bored*, a Windows demo by Trauma, ranked 7th
in the combined demo compo at Assembly 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*, and draws with the DirectDraw of Wine. The demo has no
configuration window: it starts directly in full screen.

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
    Example: `APP_RES=800x600 stuffiwhackedtogetherwheniwasborder-by-trauma-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/stuffiwhackedtogetherwheniwasborder-by-trauma-win32/*
:   The demo files: stuff.exe, stuff.cfl, whacked.mp3 and the link
    fmod.dll to the FMOD 3.20a library of the fmoddll320a-win32 package.

*/etc/stuffiwhackedtogetherwheniwasborder-by-trauma-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=473

# AUTHORS
Stuff I whacked together when I was bored was made by Trauma: code and
design by Sol_HSA, music by Teque.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
