% dynablasterrevenge-client(6) Version 1.0.2 | Dynablaster Revenge User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Matthias Varnholt
% 2026-11-28

# NAME
**dynablasterrevenge-client** - remake of the game Dynablaster in 3D

# SYNOPSIS
**dynablasterrevenge-client**

# DESCRIPTION
**Dynablaster Revenge** is a remake of *Dynablaster* (*Bomberman*), released
by Hudson Soft in 1991. It keeps the original gameplay and adds networked
multiplayer and real-time 3D rendering with OpenGL. Bomb all the other players
from the screen: collect flame extras to increase the bomb radius and bomb
extras to drop more bombs, and blow your enemies away with chain reactions.

The client can host a game itself, with computer-controlled players, or join
a game server on the network, such as a dedicated
**dynablasterrevenge-server**(6). The keyboard and SDL game controllers are
supported.

# OPTIONS
The program has no options.

# FILES
*$XDG_CONFIG_HOME/dynablasterrevenge/client/game.ini*
:   the settings of the client (default
    *~/.config/dynablasterrevenge/client/game.ini*).

*/usr/share/games/dynablasterrevenge/*
:   the data of the game (models, textures, sounds, music, levels).

# BUGS
No known bugs.

# SEE ALSO
**dynablasterrevenge-server**(6)

Project page: <https://github.com/varnholt/dynablaster_revenge>

# AUTHORS
Dynablaster Revenge was written by Matthias Varnholt and the Dynablaster
Revenge team.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
