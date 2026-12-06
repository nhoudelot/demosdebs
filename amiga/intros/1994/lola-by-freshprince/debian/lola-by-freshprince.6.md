% lola-by-freshprince(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fresh Prince
% 2026-12-06

# NAME
lola-by-freshprince - launcher for the Amiga intro Lola (McIntro) by Fresh Prince

# SYNOPSIS
**lola-by-freshprince** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Lola (McIntro)** is a 40k intro for Amiga AGA by Fresh Prince, ranked
2nd in the Amiga 40k intro competition at The Party 1994, with music by
Slide of Polka Brothers and a replayer by Kata of Balance.

**lola-by-freshprince** starts the intro with **fs-uae**(1). The
emulated machine is an Amiga 1200 with 4 MiB of fast memory, booted with
the free AROS ROM from the **amiga-kickstartaros** package: no Commodore
Kickstart is needed. The boot disk is the WHDLoad hard disk image of the
**amiga-whdloadharddisk** package, and the intro is read from a second,
read-only hard disk (*DH1.zip*). When the intro exits, fs-uae is closed.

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
*/usr/share/lola-by-freshprince/lola-by-freshprince.fs-uae*
:   fs-uae configuration of the intro.

*/usr/share/lola-by-freshprince/DH1.zip*
:   Hard disk with the intro, mounted as DH1:.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=9267>

# AUTHORS
Lola (McIntro) was made by Fresh Prince.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
