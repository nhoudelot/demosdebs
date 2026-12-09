% further-by-moppiproductions-win32(6) further User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Moppi Productions
% 2026-12-08

# NAME
further-by-moppiproductions-win32 - launcher for the further demo by Moppi Productions

# SYNOPSIS
**further-by-moppiproductions-win32** [**\--help** | **\--version**]

# DESCRIPTION
**further-by-moppiproductions-win32** starts *further*, a Windows demo by
Moppi Productions, shown in the combined demo compo at Assembly 2000 (not
ranked). The demo is played by Demopaja, the demo system of Moppi.

The Windows executable demopaja.exe is run with **wine**(1), in the Wine
prefix *~/.wine*, and draws with OpenGL. Demopaja needs MFC42.DLL, the
Microsoft Foundation Classes library, which Wine does not provide: before
each start, the launcher runs `winetricks -q mfc42`, which downloads and
installs it in the Wine prefix the first time (an Internet connection is
needed then), and does nothing afterwards.

The Demopaja window opens first: click "Show Demo" to start the demo
("Close" quits).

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
    Example: `APP_RES=800x600 further-by-moppiproductions-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

# FILES
*/usr/share/win32/apps/further-by-moppiproductions-win32/*
:   The demo files: demopaja.exe, further.dmo, 56kb_m.mp3, MSVCP60.DLL,
    the Demopaja plugins, the link bass.dll to the BASS 0.8a library of
    the bassdll08a-win32 package and the link ijl11.dll to the Intel JPEG
    Library 1.1.2 of the ijldll112-win32 package.

*/etc/further-by-moppiproductions-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

*~/.wine/drive_c/windows/syswow64/mfc42.dll*
:   The MFC42 library installed by **winetricks**(1).

# BUGS
In a screen larger than 640x480 (for example 1024x768 in gamescope), the
picture of the demo is misplaced.

Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **winetricks**(1), **gamescope**(1),
https://www.pouet.net/prod.php?which=157

# AUTHORS
further was made by Moppi Productions: code and design by Memon, music by
Sumo Lounge.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
