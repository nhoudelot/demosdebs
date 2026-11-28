% retrovibes-by-noxwings(6) Version 1.0 | Retro-Vibes User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,NoxWings
% 2026-11-28

# NAME
**retrovibes-by-noxwings** - run the Retro-Vibes intro by NoxWings

# SYNOPSIS
**retrovibes-by-noxwings**

**retrovibes-by-noxwings** *WIDTH* *HEIGHT* [*SCALING* [**fullscreen**]]

**retrovibes-by-noxwings** **-h**|**\--help**

# DESCRIPTION
**Retro-Vibes** is a 21-kilobyte Linux x86-64 intro released by NoxWings
in July 2020. It ranked 2nd in the combined intro competition at
Euskal 2020. This is the first production of its author.

Everything is drawn procedurally with OpenGL 3.3 shaders (signed distance
fields and raymarching), and the music is played by a small real-time
synthesizer. The window and the audio use SDL2.

Without argument, a launcher opens: choose the window size among the
resolutions of your screens, the display mode (windowed or fullscreen),
then click **Launch Intro**. The choices are saved for the next run.

With arguments, the intro starts directly, without the launcher.

# OPTIONS
*WIDTH* *HEIGHT*
:   Size of the window in pixels (positive integers).

*SCALING*
:   Scaling of the render target, as a positive floating-point number
    (default: 1.0). A value below 1.0 renders fewer pixels, which is
    faster on a slow graphics card.

**fullscreen**
:   Any fourth argument runs the intro in fullscreen.

**-h**, **\--help**
:   Display a short help and exit.

# FILES
*\$XDG_CONFIG_HOME/retrovibes-by-noxwings/settings.json*
:   Settings saved by the launcher (default:
    *~/.config/retrovibes-by-noxwings/settings.json*).

*/usr/lib/x86_64-linux-gnu/retrovibes-by-noxwings/retro-vibes.out*
:   The intro itself, unpacked from its self-extracting shell dropper.

# EXAMPLES
**retrovibes-by-noxwings 1920 1080 1.0 fullscreen**
:   Run the intro in fullscreen at 1920x1080.

**retrovibes-by-noxwings 1280 720 0.5**
:   Run the intro in a 1280x720 window, rendered at half resolution.

# BUGS
The intro needs OpenGL 3.3. The resolution list of the launcher comes from
Qt (6.7 or later) or from **xrandr**(1); under Wayland with an older Qt,
only the current resolution of each screen may be listed.

# SEE ALSO
https://www.pouet.net/prod.php?which=86467,
https://github.com/NoxWings/retro-vibes-executable

# AUTHORS
Retro-Vibes was made by NoxWings (code, graphics and music).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
