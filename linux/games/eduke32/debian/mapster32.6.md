% mapster32(6) Version 20250704 | EDuke32 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,EDuke32 team
% 2026-11-28

# NAME
**mapster32** - map editor for Duke Nukem 3D and EDuke32

# SYNOPSIS
**mapster32** [*file.map*] [*options*]

# DESCRIPTION
**Mapster32** is the Build map editor of EDuke32. It edits the maps of
*Duke Nukem 3D* in 2D and 3D modes, with the textures and sounds of the game
data (*DUKE3D.GRP*), which is not included.

# OPTIONS
**-g** *file.grp*, **-grp** *file.grp*
:   Load an extra group file.

**-h** *file.def*
:   Load an alternate definitions file.

**-x** *game.con*
:   Load a custom CON script, to get the sound definitions.

**-mh** *file.def*, **-mx** *file.con*
:   Include an additional definitions module, or CON module.

**-cachesize** *N*
:   Set the cache size in kB.

**-check**, **-nocheck**
:   Enable or disable (default) the map pointer checking when saving.

**-clipmap** *file.map*
:   Load an additional clipping map for use with clipshape.

**-namesfile** *file.h*
:   Load a custom NAMES.H for the tile names.

**-setup**
:   Display the configuration dialog.

**-usecwd**
:   Read the game data and the configuration from the current directory.

# FILES
*~/.config/eduke32/*
:   the configuration (*mapster32.cfg*), the game data and the maps of the
    user, shared with **eduke32**(6).

*/usr/share/games/eduke32/*
:   system-wide game data.

# BUGS
No known bugs.

# SEE ALSO
**eduke32**(6)

Mapster32 documentation: <https://wiki.eduke32.com/wiki/Mapster32>

# AUTHORS
Mapster32 is developed by the EDuke32 team, from the Build editor by Ken
Silverman.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
