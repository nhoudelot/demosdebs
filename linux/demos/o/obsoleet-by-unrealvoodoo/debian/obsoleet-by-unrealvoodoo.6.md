% obsoleet-by-unrealvoodoo(6) obsoleet User Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Unreal Voodoo
% 2026-12-02

# NAME
**obsoleet-by-unrealvoodoo** - the command to run obsoleet, a demo by Unreal Voodoo

# SYNOPSIS
**obsoleet-by-unrealvoodoo** [**\-\-help**]

# DESCRIPTION
obsoleet is a demo released by the Finnish group Unreal Voodoo in August
2004 at Assembly, where it won the combined demo competition. It is a
tribute to the people who kept the demoscene alive.

Code by hiteck, graphics and modeling by ninza and hybrid, music by
cairbre.

The command starts the original Linux player (i386, OpenGL, SDL 1.2
through sdl12-compat) with the timeline *obsoleet.d3m0*. The Debian
package runs the demo in a 1024x768 window instead of fullscreen at
640x480.

# OPTIONS
**\-\-help**
:   Display a short help and exit.

# FILES
*/usr/lib/i386-linux-gnu/obsoleet-by-unrealvoodoo/*
:   The player (*bin/player*) and the engine modules (*modules/*.so*).

*/usr/share/obsoleet-by-unrealvoodoo/obsoleet.d3m0*
:   The timeline of the demo (XML). The window size, the fullscreen mode
    and the colour depth are set by the *Screen* module at its top.

*/usr/share/obsoleet-by-unrealvoodoo/data/*
:   Scenes, textures, fonts and music of the demo.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=13033

https://unrealvoodoo.org/prods/obsoleet/

# AUTHORS
obsoleet was made by Unreal Voodoo.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
