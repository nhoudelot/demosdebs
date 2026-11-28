% tr1x(6) Version 1.0.3 | TR1X User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-28

# NAME
**tr1x** - open source reimplementation of Tomb Raider 1

# SYNOPSIS
**tr1x** [*options*]

# DESCRIPTION
**TR1X** is an open source reimplementation of *Tomb Raider* (1996), made by
LostArtefacts with the TRX engine. It fixes many bugs of the original game and
adds a modern renderer, widescreen and high resolutions, enhanced graphics,
and many options set in the game or in the configuration file.

The original game data is needed (Tomb Raider PC CD-ROM): copy the *.phd*
levels and the other files into */usr/share/games/tr1x/data/*, the music into
*/usr/share/games/tr1x/music/* and the videos into
*/usr/share/games/tr1x/fmv/*, or into the same directories under
*~/.local/share/games/tr1x/*. See */usr/share/doc/tr1x/README.Debian*.

# OPTIONS
**-g**, **\--gold**
:   Launch The Unfinished Business expansion pack.

**\--demo-pc**
:   Launch the level of the PC demo.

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
*/usr/lib/\<multiarch\>/tr1x/*
:   the executable, with links to the data of */usr/share/games/tr1x/*.

*/usr/share/games/tr1x/*
:   the free files of TR1X (configuration, game flow, shaders, scripts) and
    the original game data copied by the administrator.

*$XDG_DATA_HOME/games/tr1x/*
:   the files of the user (default *~/.local/share/games/tr1x/*): the
    configuration *cfg/TR1X.json5*, the console history, the saved games in
    *saves/*, the screenshots in *screenshots/* and the log *TRX.log*. Game
    data put there is read before the system one. The configuration of the
    older packages (*~/.config/tr1x/*) is copied there on the first run.

# BUGS
No known bugs. The original game data is not included.

# SEE ALSO
**tr2x**(6)

Project page: <https://github.com/LostArtefacts/TRX>

# AUTHORS
TR1X is developed by LostArtefacts.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
