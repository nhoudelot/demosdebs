% tr2x(6) Version 1.0.3 | TR2X User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-28

# NAME
**tr2x** - open source reimplementation of Tomb Raider II

# SYNOPSIS
**tr2x** [*options*]

# DESCRIPTION
**TR2X** is an open source reimplementation of *Tomb Raider II* (1997), made
by LostArtefacts with the TRX engine. It fixes many bugs of the original game
and adds a modern renderer, widescreen and high resolutions, enhanced
graphics, and many options set in the game or in the configuration file.

The original game data is needed (Tomb Raider II PC CD-ROM): copy the *.tr2*
levels and the other files into */usr/share/games/tr2x/data/*, the music into
*/usr/share/games/tr2x/music/* and the videos into
*/usr/share/games/tr2x/fmv/*, or into the same directories under
*~/.local/share/games/tr2x/*. See */usr/share/doc/tr2x/README.Debian*.

# OPTIONS
**-g**, **\--gold**
:   Launch The Golden Mask expansion pack.

**-l**, **\--level** *path*
:   Launch a specific level file.

**-s**, **\--save** *num*
:   Load the saved game of slot *num* (starting at 1).

**-q**, **\--quiet**
:   Only show the errors in the log.

**\--test-record** *path*, **\--test-replay** *path*
:   Record the gameplay events to a file, or replay them.

**\--headless**, **\--headless-fps** *fps*
:   Replay without showing a game window, at the given frame rate.

**\--debug-render-performance**
:   Print diagnostic information after each frame.

**-h**, **\--help**
:   Print the available options and exit.

# FILES
*/usr/lib/\<multiarch\>/tr2x/*
:   the executable, with links to the data of */usr/share/games/tr2x/*.

*/usr/share/games/tr2x/*
:   the free files of TR2X (configuration, game flow, shaders, scripts) and
    the original game data copied by the administrator.

*$XDG_DATA_HOME/games/tr2x/*
:   the files of the user (default *~/.local/share/games/tr2x/*): the
    configuration *cfg/TR2X.json5*, the console history, the saved games in
    *saves/*, the screenshots in *screenshots/* and the log *TRX.log*. Game
    data put there is read before the system one. The configuration of the
    older packages (*~/.config/tr2x/*) is copied there on the first run.

# BUGS
No known bugs. The original game data is not included.

# SEE ALSO
**tr1x**(6)

Project page: <https://github.com/LostArtefacts/TRX>

# AUTHORS
TR2X is developed by LostArtefacts.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
