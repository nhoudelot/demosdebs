% leveltwo-by-peon-win32(6) Level two User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Peon
% 2026-12-08

# NAME
leveltwo-by-peon-win32 - launcher for the Level two demo by Peon

# SYNOPSIS
**leveltwo-by-peon-win32** [**\--help** | **\--version**]

# DESCRIPTION
**leveltwo-by-peon-win32** starts *Level two*, a Windows demo by Peon,
ranked 8th in the PC demo compo at Demobit 2000. Its music comes from
the Lord of the Dance musical.

The Windows executable L2FULLSC.EXE, the full screen version of the demo,
is run with **wine**(1), in the Wine prefix *~/.wine*, and draws with
OpenGL. The demo has no configuration window: it starts directly in full
screen, in the resolution of the desktop.

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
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
    Example: `APP_RES=1024x768 leveltwo-by-peon-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo fills the whole
    screen, in its resolution.

# FILES
*/usr/share/win32/apps/leveltwo-by-peon-win32/*
:   The demo files: L2FULLSC.EXE (full screen), L2WINDOW.EXE (in a
    window) and L2COMPO.EXE (the compo version), which are not packed
    with UPX any more, the data directory, file_id.diz and the link
    bass.dll to the BASS 0.8 library of the bassdll08-win32 package.

*/etc/leveltwo-by-peon-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
L2WINDOW.EXE and L2COMPO.EXE are installed but not used by the
launcher: run them with **wine**(1) from the directory of the demo.

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1113

# AUTHORS
Level two was made by Peon.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
