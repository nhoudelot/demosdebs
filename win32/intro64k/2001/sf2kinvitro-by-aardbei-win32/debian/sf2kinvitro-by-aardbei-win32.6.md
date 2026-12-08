% sf2kinvitro-by-aardbei-win32(6) SF2K Invitro User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Aardbei
% 2026-12-08

# NAME
sf2kinvitro-by-aardbei-win32 - launcher for the SF2K Invitro demo by Aardbei

# SYNOPSIS
**sf2kinvitro-by-aardbei-win32** [**\--help** | **\--version**]

# DESCRIPTION
**sf2kinvitro-by-aardbei-win32** starts *SF2K Invitro*, the Windows
invitation demo for the sf2k 2001 party by Aardbei, ranked 3rd in the PC
demo compo at Ambience 2001.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 8 and Direct3D 9 of
Wine (Direct3D over Vulkan). The music is played with the FMOD 3.20a
library shipped with the demo. The demo runs in a 640x480 window.

When **gamescope**(1) is installed, the demo runs inside gamescope, which
shows its window in full screen with its 4:3 aspect ratio kept (black
borders), without changing the screen mode.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**
:   When set to a size such as *800x600*, run the demo inside a Wine
    virtual desktop of that size, without gamescope.

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo runs in a
    640x480 window.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/sf2kinvitro-by-aardbei-win32/*
:   The demo executable, sf2k_invitro.exe, its fmod.dll, its pictures
    (Gfx), music (Music) and objects (Objects), and the links to the
    d3d8.dll and d3d9.dll of dxvk.

*/etc/sf2kinvitro-by-aardbei-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
The demo writes a log file, *Unicorn - LOG.html*, next to its
executable. The installed directory is read-only, so no log is written;
the demo runs anyway.

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1493

# AUTHORS
SF2K Invitro was made by Aardbei: code by Ile and Rob, graphics by
Mirage, music by Screes, sync by Joegi, comments by JAL.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
