% 40partyintro-by-facetspussyanddesire(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Facet's Pussy and Desire
% 2026-12-06

# NAME
40partyintro-by-facetspussyanddesire - launcher for the Amiga intro 40K Party Intro by Facet's Pussy and Desire

# SYNOPSIS
**40partyintro-by-facetspussyanddesire** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**40K Party Intro** is a 40k intro for Amiga OCS/ECS by Facet's Pussy
and Desire, ranked 19th in the Amiga 40k intro competition at The Party
1994, with code by Infant, Riox and Sacha, and graphics by Facet.

**40partyintro-by-facetspussyanddesire** starts the intro with
**fs-uae**(1). The emulated machine is an Amiga 1200 with 4 MiB of fast
memory, booted with the free AROS ROM from the **amiga-kickstartaros**
package: no Commodore Kickstart is needed. The boot disk is the WHDLoad
hard disk image of the **amiga-whdloadharddisk** package, and the intro
is read from a second, read-only hard disk (*DH1.zip*). When the intro
exits, fs-uae is closed.

By default the intro runs in full screen.

# OPTIONS
**\--fullscreen**
:   Start the intro in full screen. This is the default.

**\--window**
:   Start the intro in a 720x576 window.

**\--help**
:   Display a short help message and exit.

**\--version**
:   Display version and author information and exit.

Only one option can be given.

# KEYS
**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/40partyintro-by-facetspussyanddesire/40partyintro-by-facetspussyanddesire.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/40partyintro-by-facetspussyanddesire/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=32352>

# AUTHORS
40K Party Intro was made by Facet's Pussy and Desire.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
