% eduke32(6) Version 20250704 | EDuke32 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,EDuke32 team
% 2026-11-28

# NAME
**eduke32** - source port of the first-person shooter Duke Nukem 3D

# SYNOPSIS
**eduke32** [*files*] [*options*]

# DESCRIPTION
**EDuke32** is an enhanced source port of *Duke Nukem 3D*, released by 3D
Realms in 1996 on the Build engine. It adds an OpenGL renderer (Polymost)
with high resolution textures and models, widescreen modes, mouse look, an
extended scripting system for mods, and compatibility modes for NAM, NAPALM
and WWII GI.

The game data (*DUKE3D.GRP* of the registered, Atomic or shareware version)
is not included. Put it in *~/.config/eduke32/* or in
*/usr/share/games/eduke32/*. A startup window lets you choose the data and
the video settings.

Files given on the command line can be of type *grp*, *zip*, *map*, *con*
or *def*.

# OPTIONS
**-cfg** *file.cfg*
:   Use an alternate configuration file.

**-connect** *host*, **-server**
:   Connect to, or start, a multiplayer game.

**-c***N*
:   Multiplayer mode: 1 = deathmatch, 2 = co-op, 3 = deathmatch without
    spawn.

**-d** *file.edm*|*N*
:   Play a demo.

**-g** *file.grp*
:   Load additional game data.

**-game_dir** *dir*
:   Specify the game data directory.

**-gamegrp** *file.grp*
:   Select the main grp file.

**-h** *file.def*
:   Load an alternate definitions file.

**-j** *dir*
:   Add a directory to the search list.

**-l***N*, **-v***N*, **-s***N*
:   Start the game on level *N*, episode *N*, skill *N*.

**-map** *file.map*
:   Load an external map file.

**-mh** *file.def*, **-mx** *file.con*
:   Include an additional definitions module, or CON script module.

**-x** *game.con*
:   Load a custom CON script.

**-m**
:   Disable enemies.

**-noffire**
:   Disable friendly fire.

**-nam**, **-napalm**, **-ww2gi**
:   Run in NAM, NAPALM or WWII GI compatibility mode.

**-name** *name*
:   Player name in multiplayer.

**-noautoload**
:   Disable loading from the autoload directory.

**-nologo**
:   Skip the intro animation.

**-ns**, **-nm**
:   Disable sound, disable music.

**-q***N*
:   Fake multiplayer with *N* players (**-a**: fake player AI).

**-r**
:   Record a demo.

**-rts** *file.rts*
:   Load a custom Remote Ridicule sound bank.

**-setup**, **-nosetup**
:   Enable or disable the startup window.

**-t***N*
:   Respawn mode: 1 = enemies, 2 = weapons, 3 = items, x = all.

**-u***#########*
:   Favorite weapon order (default 3425689071).

**-usecwd**
:   Read the data and the configuration from the current directory.

**-cachesize** *N*
:   Set the cache size in kB.

**-conversion** *YYYYMMDD*
:   Select the CON script version, for compatibility with older mods.

**-rotatesprite-no-widescreen**
:   Stretch the screen drawing from scripts to fullscreen.

**-z***N*, **-condebug**
:   Enable line-by-line CON compile debugging at level *N*.

**-?**, **-help**, **\--help**
:   Print the help. **-debughelp** prints the debugging options.

# FILES
*~/.config/eduke32/*
:   the configuration (*eduke32.cfg*, *settings.cfg*), the saved games, the
    screenshots, and the game data of the user. This directory is created on
    the first run, unless **-usecwd** is used.

*/usr/share/games/eduke32/*, */usr/local/share/games/eduke32/*
:   system-wide game data.

# BUGS
No known bugs. The game data is not included.

# SEE ALSO
**mapster32**(6)

EDuke32 wiki: <https://wiki.eduke32.com/>

# AUTHORS
EDuke32 is developed by the EDuke32 team, from the Build engine by Ken Silverman and the
Duke Nukem 3D source code by 3D Realms.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
