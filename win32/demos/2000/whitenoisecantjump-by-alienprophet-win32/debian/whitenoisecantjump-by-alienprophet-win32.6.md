% whitenoisecantjump-by-alienprophet-win32(6) White noise can't jump User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alien Prophets
% 2026-12-08

# NAME
whitenoisecantjump-by-alienprophet-win32 - launcher for the White noise can't jump demo by Alien Prophets

# SYNOPSIS
**whitenoisecantjump-by-alienprophet-win32** [**\--help** | **\--version**]

# DESCRIPTION
**whitenoisecantjump-by-alienprophet-win32** starts *White noise can't
jump*, a Windows demo by Alien Prophets, ranked 1st in the PC demo compo
at TRSAC 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw of Wine (DirectDraw
over Vulkan). A configuration window opens first: keep the sound
options, tick "Fullscreen", then click "Run Demo" ("I'm a pussy" quits).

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
    Example: `APP_RES=800x600 whitenoisecantjump-by-alienprophet-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo changes the
    screen mode itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/whitenoisecantjump-by-alienprophet-win32/*
:   The demo files: demo.exe (no longer packed with UPX), drikmit.pis, the
    link bass.dll to the BASS 0.8a library of the bassdll08a-win32 package
    and the link to the ddraw.dll of d7vk.

*/etc/whitenoisecantjump-by-alienprophet-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the demo changes the screen mode, and if it is
killed, the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=775

# AUTHORS
White noise can't jump was made by Alien Prophets, music by Nudge.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
