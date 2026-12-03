% vip2(6) Version 1.2 | VIP 2 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Popsy Team
% 2026-12-03

# NAME
vip2 - VIP 2, demo by Popsy Team ranked 1st at Takeover 2000

# SYNOPSIS
**vip2** [**-windowed** | **-fullscreen**] [**-***WIDTH***x***HEIGHT*] [**-16** | **-32**] [**-z16** | **-z24** | **-z32**]

**vip2** **-help**

# DESCRIPTION
**VIP 2** is an OpenGL demo by the French group Popsy Team, released in
June 2000. It ranked 1st in the PC demo competition at Takeover 2000.

This is the Linux port (version 1.2) by Sesse/Excess, ported to SDL2 for
the Debian package. The window can be resized: the picture keeps its 4:3
ratio, with black bars around it.

# OPTIONS
**-windowed**
:   Run in a window (default).

**-fullscreen**
:   Run in full screen mode, at the desktop resolution.

**-640x480**, **-800x600**, **-1024x768**, **-1152x864**, **-1280x720**, **-1280x960**, **-1280x1024**, **-1400x1050**, **-1440x900**, **-1600x1200**, **-1920x1080**, **-3840x2160**
:   Set the initial window size (default: 640x480).

**-16**, **-32**
:   Set the colour depth (default: 32).

**-z16**, **-z24**, **-z32**
:   Set the depth of the Z-buffer (default: 16).

**-help**
:   Display the list of options and exit. Any unknown option does the same.

# KEYS
**Escape**, **q**, mouse click
:   Quit the demo. Closing the window also quits.

**f**
:   Toggle between full screen and window.

# FILES
*/usr/share/vip2/datas/*
:   Textures, 3D scenes and music of the demo.

# SEE ALSO
https://www.pouet.net/prod.php?which=10

https://www.sesse.net/vip2-linux/

# AUTHORS
VIP 2 was made by Popsy Team <u2popsy@free.fr>. The Linux port was made by
Sesse/Excess.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
