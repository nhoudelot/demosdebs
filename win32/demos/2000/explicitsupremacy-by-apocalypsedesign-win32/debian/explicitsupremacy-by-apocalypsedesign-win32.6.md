% explicitsupremacy-by-apocalypsedesign-win32(6) Explicit Supremacy User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Apocalypse Design
% 2026-12-08

# NAME
explicitsupremacy-by-apocalypsedesign-win32 - launcher for the Explicit Supremacy demo by Apocalypse Design

# SYNOPSIS
**explicitsupremacy-by-apocalypsedesign-win32** [**\--help** | **\--version**]

# DESCRIPTION
**explicitsupremacy-by-apocalypsedesign-win32** starts *Explicit
Supremacy*, a Windows demo by Apocalypse Design, ranked 15th in the
combined demo compo at Assembly 2000.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The d7vk library replaces the DirectDraw and Direct3D 7 of
Wine (Direct3D 7 over Vulkan). A configuration window, "Apocalypse Design
Demo System", opens first: keep the "D7VK HAL" device, choose the video
mode, "Full Screen", tick "No sound" to mute the demo, then click "OK".

When **gamescope**(1) is installed, the demo runs inside gamescope with a
1024x768 screen, which gamescope shows in full screen with its 4:3 aspect
ratio kept (black borders), without changing the screen mode. Choose the
largest video mode offered there.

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
    Example: `APP_RES=1024x768 explicitsupremacy-by-apocalypsedesign-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the demo switches the
    screen to the video mode chosen in the configuration window.

**APP_DXVK_DEBUG**
:   When set to any value, display the d7vk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/explicitsupremacy-by-apocalypsedesign-win32/*
:   The demo files: Explicit.exe, fmod.dll (FMOD 3.3), fby.mp3, info.txt,
    the scena directories and the link to the ddraw.dll of d7vk.

*/etc/explicitsupremacy-by-apocalypsedesign-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

# BUGS
Without gamescope, the screen switches to the chosen video mode, and if
the demo is killed, the screen can stay in that mode: restore it with
**xrandr**(1).

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=1541

# AUTHORS
Explicit Supremacy was made by Apocalypse Design: code by Turbo, Here and
Ska, graphics by Z3k, Here, Ska and Turbo, music by FBY.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
