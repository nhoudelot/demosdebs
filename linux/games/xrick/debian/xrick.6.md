% xrick(6) Version 021212 | xrick User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,BigOrno
% 2026-11-28

# NAME
**xrick** - clone of the platform game Rick Dangerous

# SYNOPSIS
**xrick** [**-fullscreen**] [**-keys** *left*-*right*-*up*-*down*-*fire*]
[**-map** *num*] [**-submap** *num*] [**-speed** *num*] [**-zoom** *num*]
[**-vol** *num*] [**-nosound**] [**-data** *path*]

**xrick** **-h** | **-help**

# DESCRIPTION
**xrick** is a clone of *Rick Dangerous*, the platform game released by Core
Design in 1989. Walk through the maps, avoid traps, kill the Bad Guys... and
try to stay alive long enough to accomplish your mission!

Rick can fire bullets, lay sticks of dynamite, walk, crawl, climb, and also
poke walls or Bad Guys with his stick. Poking walls can trigger traps, open
doors, etc. although sometimes a dynamite stick or a bullet is needed. Rick
starts with six bullets in his gun and six sticks of dynamite, as shown by the
icons at the top of the screen.

## Controls
**Left**, **Z**
:   move Rick left.

**Right**, **X**
:   move Rick right.

**Up**, **O**
:   jump or climb up.

**Down**, **K**
:   crouch or climb down.

**Space**
:   fire.

Hold down *fire* and press *left* or *right* to poke a wall (or anything else)
with the stick, *down* to lay a stick of dynamite, and *up* to fire a bullet.
The keys can be redefined with the **-keys** option.

## Miscellaneous keys
**P**
:   pause.

**E**
:   end the current game.

**Esc**
:   quit.

**F1**
:   toggle fullscreen mode.

**F2**, **F3**
:   zoom out, zoom in (only in a window).

**F4**
:   mute.

**F5**, **F6**
:   decrease, increase the sound volume.

## Cheats
**F7**
:   trainer mode (always six bullets, six sticks, six Ricks).

**F8**
:   "never die" mode: nothing can kill Rick. Use with care: some Bad Guys are
    meant to be killed, and a block of bricks moving over Rick traps him.

**F9**
:   "expose" mode: see all entities.

# OPTIONS
**-fullscreen**
:   Run in fullscreen mode. The default is to run in a window.

**-h**, **-help**
:   Print the help on the standard error and exit with a non-zero value.

**-keys** *left*-*right*-*up*-*down*-*fire*
:   Override the default key bindings. Each key is a name of the SDL 1.2 key
    table, for example **a** to **z**, **0** to **9**, **UP**, **DOWN**,
    **LEFT**, **RIGHT**, **SPACE**, **RETURN**, **TAB**, **LCTRL**, **RCTRL**,
    **LSHIFT**, **RSHIFT**, **LALT**, **RALT**, **KP0** to **KP9**, **F1** to
    **F15**, **INSERT**, **HOME**, **END**, **PAGEUP**, **PAGEDOWN**, or a
    punctuation name such as **COMMA**, **PERIOD**, **SLASH**, **SEMICOLON**.
    The full list is in */usr/share/doc/xrick/KeyCodes*.
    Example: **-keys LEFT-RIGHT-UP-DOWN-LCTRL**.

**-map** *num*
:   Start at the beginning of map *num* (1 to 4).

**-submap** *num*
:   Start at the beginning of submap *num* (1 to 47).

**-speed** *num*
:   Run at speed *num*, from 1 (fastest) to 100 (slowest). The default is 75.

**-zoom** *num*
:   Zoom factor of the window, from 1 to 4. The default is 2.

**-vol** *num*
:   Sound volume, from 1 to 10. The default is 10 (maximum).

**-nosound**
:   Disable the sound.

**-data** *path*
:   Use another data archive (or directory) instead of
    */usr/share/games/xrick/data.zip*.

# FILES
*/usr/share/games/xrick/data.zip*
:   the sound archive of the game.

*/usr/share/doc/xrick/KeyCodes*
:   the key names accepted by **-keys**.

xrick does not write any file.

# BUGS
No known bugs.

# SEE ALSO
xrick home page: <https://www.bigorno.net/xrick/>

# AUTHORS
xrick was written by BigOrno <bigorno@bigorno.net>. The graphics, maps and
sounds are those of the original Rick Dangerous game by Core Design.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, from the original xrick manual page, and reviewed by
Nicolas HOUDELOT <nicolas@demosdebs.org>.
