% extension-by-pygmyprojects-amiga-whd(6) Version 1.0+1 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Pygmy Projects
% 2026-12-07

# NAME
extension-by-pygmyprojects-amiga-whd - launcher for the Amiga demo Extension by Pygmy Projects

# SYNOPSIS
**extension-by-pygmyprojects-amiga-whd** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Extension** is a demo for Amiga OCS/ECS released by Pygmy Projects in
August 1993, which won the Amiga demo competition at Assembly 1993.

**extension-by-pygmyprojects-amiga-whd** starts the demo with
**fs-uae**(1). The emulated machine is an Amiga 1200 with 4 MiB of fast
memory, booted with the free AROS ROM from the **amiga-kickstartaros**
package: no Commodore Kickstart is needed. The boot disk is the WHDLoad
hard disk image of the **amiga-whdloadharddisk** package. The demo is
run by WHDLoad, with the install made by Kyzer, Wepl and StingRay
(version 1.4): its files are extracted from *DH1.zip* into
*/tmp/extension-by-pygmyprojects-amiga-whd/*, mounted as DH1:, and
removed when fs-uae exits. When the demo is quit, fs-uae is closed.

By default the demo runs in full screen.

# OPTIONS
**\--fullscreen**
:   Start the demo in full screen. This is the default.

**\--window**
:   Start the demo in a 720x576 window.

**\--help**
:   Display a short help message and exit.

**\--version**
:   Display version and author information and exit.

Only one option can be given.

# KEYS
**F10**
:   Quit the demo (WHDLoad quit key), then fs-uae.

**F12**
:   Open the fs-uae menu.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/extension-by-pygmyprojects-amiga-whd/extension-by-pygmyprojects-amiga-whd.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/extension-by-pygmyprojects-amiga-whd/DH1.zip*
:   WHDLoad install of the demo.

*/tmp/extension-by-pygmyprojects-amiga-whd/*
:   Temporary copy of DH1.zip, mounted as DH1: while the demo runs.

*~/.local/share/games/fs-uae/WHDSaves/*
:   Directory mounted as WHDSaves: on the emulated Amiga.

# BUGS
No known bugs.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=3038>

# AUTHORS
Extension was made by Pygmy Projects.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
