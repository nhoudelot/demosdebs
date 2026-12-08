% zoom3-by-and-win32(6) Zoom 3 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,AND
% 2026-12-08

# NAME
zoom3-by-and-win32 - launcher for the Zoom 3 intro by AND

# SYNOPSIS
**zoom3-by-and-win32** [**\--help** | **\--version**]

# DESCRIPTION
**zoom3-by-and-win32** starts *Zoom 3 (trance generation)* (final version
1.02), a 64k Windows intro by AND and Cybermag, ranked 1st in the
combined 64k intro compo at Assembly 2003.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 9 of Wine (Direct3D 9
over Vulkan).

At start, the "ZOOM III v1.02" dialog offers:

- **Fullscreen** (checked by default) and the video mode, up to
  1024x768 (640x480 by default);
- **Show FPS**, to display the frame rate;
- **Disable blur**, to disable the motion blur on slow graphics cards;
- **Loop demo**, to run the intro again and again.

**Start** runs the intro, **Exit** quits.

When **gamescope**(1) is installed, the intro runs inside gamescope, which
shows it in full screen with its 4:3 aspect ratio kept (black borders),
without changing the screen mode. A mode smaller than 1024x768 is scaled
up by gamescope.

Without option, the intro is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the intro, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the intro in a Wine virtual desktop of this size, instead of full
    screen and without gamescope. Example:
    `APP_RES=800x600 zoom3-by-and-win32`

**APP_NOKEEPRATIO**
:   When set to any value, do not use gamescope: the intro switches the
    screen to the chosen mode itself.

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/zoom3-by-and-win32/*
:   The intro executable, zoom3_v1_02.exe, and the link to the d3d9.dll of
    dxvk.

*/etc/zoom3-by-and-win32.conf*
:   Name, description and executable of the intro, read by the launcher.

# BUGS
Without gamescope, a 4:3 screen mode is stretched to the width of a wide
screen, and if the intro is killed, the screen can stay in this mode:
restore it with **xrandr**(1).

The voice of the intro uses the Microsoft Speech API with the voice
"Microsoft Sam", which Wine does not have: Wine uses its own default
voice, or none.

# SEE ALSO
**wine**(1), **gamescope**(1), https://www.pouet.net/prod.php?which=10545

# AUTHORS
Zoom 3 was made by AND (Dmitry Andreev): code, idea, design, 3D
modelling, softsynth, speech trick and additional music, and Cybermag
(Kyril Neznamov): main music.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
