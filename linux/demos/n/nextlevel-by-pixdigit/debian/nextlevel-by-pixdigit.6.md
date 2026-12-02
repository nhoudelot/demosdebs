% nextlevel-by-pixdigit(6) Version 1.0 | Next Level User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Pixdigit
% 2026-12-02

# NAME
nextlevel-by-pixdigit - run Next Level, a demo by Pixdigit

# SYNOPSIS
**nextlevel-by-pixdigit** [**\-\-help** | **\-\-interactive**]

# DESCRIPTION
**Next Level** is a raymarching demo made with the Godot 3.1 engine by
Pixdigit, released in August 2019. It ranked 7th in the PC demo competition
at Evoke 2019. It runs in fullscreen and needs a fast GPU.

# OPTIONS
**\-\-help**
:   Display the help of the command and exit.

**\-\-interactive**
:   Interactive mode: the settings of the last scene can be changed. The
    camera movement is restricted in the first half because of the
    animation.

# KEYS
**Escape**
:   Quit the demo.

In interactive mode:

**Mouse**, **w**, **a**, **s**, **d**
:   Turn and move the camera.

**r**, **f**
:   Move the camera up and down.

**+**, **-**
:   Change the iteration count.

**o**, **l**
:   Change the maximum number of ray steps.

**i**, **k**
:   Change the minimum surface distance. Press the keys several times:
    holding them down has no effect.

# FILES
*/usr/lib/x86_64-linux-gnu/nextlevel-by-pixdigit/*
:   Executable of the demo (Godot 3.1 runtime), run from this directory.

*/usr/share/nextlevel-by-pixdigit/nextlevel_lin.pck*
:   Data of the demo (Godot resource pack).

*~/.local/share/godot/app_userdata/Evoke2019/*
:   Directory created by the Godot engine for the user data of the demo.

# CREDITS
Pixdigit (code, direction), Jeremy Blake Leaird-Koch aka RedMeansRecording
(music), Sora Sagano (Aileron font), ZESSTYPE (Black Han Sans font).

# SEE ALSO
https://www.pouet.net/prod.php?which=82674

# BUGS
No known bugs.

# AUTHORS
This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
