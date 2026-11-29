% trx(6) Version 1.12 | TRX User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NAME
**trx** - Tomb Raider I-III: Community Edition engine

# SYNOPSIS
**trx** [*options*]

# DESCRIPTION
**TRX** is an open source reimplementation of *Tomb Raider* (1996),
*Tomb Raider II* (1997) and *Tomb Raider III* (1998), made by LostArtefacts
from the decompilation of the original games. A single engine runs the three
games, their expansion packs and custom levels, each with the mechanics of its
own classic engine. It fixes many bugs and adds a modern renderer, widescreen
and high resolutions, photo mode, an updated moveset, a developer console,
Lua scripting and many options set in the game.

Without option, **trx** starts the last game played, or shows the list of the
available games. **tr1x**, **tr2x** and **tr3x** start a game directly.

The original game data is needed, see **FILES**.

# OPTIONS
**\--mod** *id*
:   Launch a game or a mod directly. The games of TRX are **tr1**,
    **tr1-ub** (Unfinished Business), **tr1-demo-pc** (PC demo), **tr2**,
    **tr2-gm** (Golden Mask), **tr3**, **tr3-la** (The Lost Artifact) and
    **tr4** (in progress); **tr1-level**, **tr2-level**, **tr3-level** and
    **tr4-level** play a single level given with **\--level**. **\--help**
    lists the games whose data is installed.

**-e**, **\--engine** *1*|*2*|*3*|*4*
:   Pick the game engine explicitly.

**-l**, **\--level** *path*|*num*
:   Launch a level file, or the level number *num* of the game.

**-s**, **\--save** *num*|**q**[*num*]
:   Load the saved game of slot *num* (starting at 1), or a quick save.

**-q**, **\--quiet**
:   Only show the errors in the log.

**\--test-record** *path*
:   Record the gameplay events to a file.

**\--test-replay** *path*, **\--test-play** *path*
:   Replay the gameplay events of a file.

**\--headless**
:   Replay without showing a game window.

**\--headless-fps** *num*
:   Frame rate of the replay in headless mode.

**\--check-lua-api**
:   Load and seal the Lua API, then exit.

**\--debug-render-performance**
:   Print diagnostic information after each frame.

**-g**, **\--gold**
:   Launch the Gold expansion of the selected game (deprecated, use
    **\--mod**).

**\--demo-pc**
:   Launch the TR1 PC demo (deprecated, use **\--mod tr1-demo-pc**).

**-h**, **\--help**
:   Print the available options and games, and exit.

# FILES
*/usr/share/games/trx/*
:   the free files of TRX (configuration, shaders, translations, game flows,
    scripts and level injections), installed by **trx-data**.

*$XDG_DATA_HOME/trx/*
:   the directory of TRX for the user (default *~/.local/share/trx/*). The
    launcher links the files of */usr/share/games/trx/* there at each start;
    a file of the user with the same name is used instead. It contains
    *games/\<id\>/* with the data of each game, the saved games in *saves/*,
    the screenshots in *screenshots/* and the log *TRX.log*.

*$XDG_DATA_HOME/trx/games/\<id\>/*
:   the original game data of the user, for example for Tomb Raider I:
    *levels/\*.phd*, *fmv/* and *music/*; for Tomb Raider II:
    *levels/\*.tr2*, *main.sfx*, *fmv/* and *music/*; for Tomb Raider III:
    *levels/\*.tr2*, *main.sfx*, *audio/cdaudio.wad*, *cuts/* and *fmv/*.
    Files put by the administrator in */usr/share/games/trx/games/\<id\>/*
    are linked there too. See */usr/share/doc/trx/README.Debian*.

*$XDG_CONFIG_HOME/trx/*
:   the configuration (default *~/.config/trx/*): *TR1X.json5*,
    *TR2X.json5*, *TR3X.json5*, *shell.json5* and the console histories.

*$XDG_CACHE_HOME/trx/*
:   the cache (default *~/.cache/trx/*).

The configuration, the saved games and the original game data of the older
**tr1x** and **tr2x** packages (*~/.local/share/games/tr1x/*,
*/usr/share/games/tr1x/*, and the same for tr2x) are copied or linked there
on the first start.

# ENVIRONMENT
**TRX_DIR**, **TRX_CONFIG_DIR**, **TRX_CACHE_DIR**
:   set by the launcher to the directories above.

**TRX_GAMES_DIR**, **TRX_SAVES_DIR**, **TRX_SCREENSHOTS_DIR**
:   directory of the games, saved games and screenshots (default *games/*,
    *saves/* and *screenshots/* in **TRX_DIR**).

# BUGS
The original game data is not included. The pictures of the menus come from
the asset packs of LostArtefacts, which are not included either.

# SEE ALSO
**tr1x**(6), **tr2x**(6), **tr3x**(6)

Project page: <https://github.com/LostArtefacts/TRX>

# AUTHORS
TRX is developed by LostArtefacts.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
