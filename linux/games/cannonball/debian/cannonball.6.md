% cannonball(6) Version 0.34 | CannonBall User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Chris White
% 2026-11-28

# NAME
**cannonball** - enhanced engine for the arcade racing game OutRun

# SYNOPSIS
**cannonball** [**-cfgfile** *file*] [**-file** *track*]

**cannonball** **-help**

# DESCRIPTION
**CannonBall** is a reimplementation of the engine of *OutRun*, the arcade
racing game by Yu Suzuki and Sega (1986). The original 68000 and Z80 code has
been rewritten in C++, which adds a higher frame rate, widescreen and high
resolution modes, time trial and continuous modes, and the tracks made with
the LayOut editor.

The OutRun revision B ROM set is needed. By default, it is read from
*/usr/share/games/cannonball/rom/*; another directory can be set with
**rompath** in the configuration file. Rename the files if necessary, or keep
**crc32** enabled to find them by their content.

# OPTIONS
**-cfgfile** *file*
:   Load and save the configuration from *file* instead of
    *~/.config/cannonball/config.xml*.

**-file** *track*
:   Load a track made with the LayOut editor.

**-help**
:   Print the help and exit.

# KEYS
The game keys can be redefined in the menu or in the configuration file.

**Arrow keys**
:   steer (left, right) and navigate the menu.

**Z**, **X**
:   accelerate, brake.

**Space**
:   change gear.

**1**, **5**
:   start, insert a coin.

**F1**
:   pause.

**F2**
:   advance one frame (while paused).

**F3**
:   toggle the timer.

**F5**
:   open the menu.

**Esc**
:   quit.

# FILES
*/etc/cannonball/config.xml*
:   the default configuration, copied to the user directory on the first run.

*$XDG_CONFIG_HOME/cannonball/config.xml*
:   the user configuration (default *~/.config/cannonball/config.xml*).
    It is written when the settings are changed in the menu.

*$XDG_DATA_HOME/cannonball/*
:   the hiscores (default *~/.local/share/cannonball/*), unless **savepath**
    is set to another directory in the configuration.

*/usr/share/games/cannonball/rom/*
:   the default directory of the OutRun ROMs.

*/usr/share/games/cannonball/res/*
:   the widescreen tilemaps and the SDL game controller mappings.

# BUGS
No known bugs. The ROMs are not included.

# SEE ALSO
CannonBall manual: <https://github.com/djyt/cannonball/wiki/Cannonball-Manual>

Project page: <https://github.com/djyt/cannonball>

# AUTHORS
CannonBall was written by Chris White (Reassembler).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, from the upstream manual page, and reviewed by
Nicolas HOUDELOT <nicolas@demosdebs.org>.
