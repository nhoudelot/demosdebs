% dunelegacy(6) Version 0.99.5 | Dune Legacy User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Richard Schaller
% 2026-11-29

# NAME
**dunelegacy** - modern reimplementation of the strategy game Dune II

# SYNOPSIS
**dunelegacy** [**\--showlog**] [**-f** | **\--fullscreen** | **-w** | **\--window**] [**\--PlayerName=***name*] [**\--ServerPort=***port*]

# DESCRIPTION
**Dune Legacy** is a reimplementation of *Dune II*, the first real-time
strategy game. It stays as close as possible to the original gameplay, but
adds the user interface features of modern real-time strategy games, such as
selecting multiple units, and network multiplayer.

Lead one of three interplanetary houses, Atreides, Harkonnen or Ordos, in an
attempt to harvest the largest amount of spice from the sand dunes. Exchange
your spice stockpiles for credits through refinement and build an army capable
of thwarting the other houses.

The PAK files of the original Dune II (graphics, sounds and scenarios) are
needed. Copy them into *~/.local/share/games/dunelegacy/data/* (or into
*/usr/share/games/dunelegacy/* for all users).

# OPTIONS
**\--showlog**
:   Print the log on the console instead of writing it to the log file.

**-f**, **\--fullscreen**
:   Run in fullscreen mode.

**-w**, **\--window**
:   Run in a window.

**\--PlayerName=***name*
:   Set the name of the player.

**\--ServerPort=***port*
:   Set the port of the multiplayer server.

The settings given on the command line are saved in the configuration file.

# FILES
*$XDG_DATA_HOME/games/dunelegacy/*
:   the user directory (default *~/.local/share/games/dunelegacy/*):
    configuration *Dune Legacy.ini*, log *Dune Legacy.log*, PAK files of the
    original game in *data/*, saved games in *save/* and *mpsave/*, maps in
    *maps/*, replays in *replay/* and mods in *mods/*.

*/usr/share/games/dunelegacy/*
:   the data of Dune Legacy (LEGACY.PAK, OPENSD2.PAK, GFXHD.PAK, maps, locales).

# BUGS
No known bugs. The original Dune II data files are not included.

# SEE ALSO
Project page: <https://sourceforge.net/projects/dunelegacy>

# AUTHORS
Dune Legacy was written by Richard Schaller and the Dune Legacy team.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
