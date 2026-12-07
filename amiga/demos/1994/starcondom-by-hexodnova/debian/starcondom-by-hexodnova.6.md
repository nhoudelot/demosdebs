% starcondom-by-hexodnova(6) Version 1.0+5 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hexod & Nova
% 2026-12-07

# NAME
starcondom-by-hexodnova - launcher for the Amiga demo Star Condom by Hexod and Nova

# SYNOPSIS
**starcondom-by-hexodnova** [**\--fullscreen** | **\--window** | **\--help** | **\--version**]

# DESCRIPTION
**Star Condom** is a demo for Amiga OCS/ECS, written in AMOS, released by
Hexod and Nova in April 1994 at the Saturne Party 2, where it ranked 9th
in the Amiga demo competition.

**starcondom-by-hexodnova** starts the demo with **fs-uae**(1). The
emulated machine is an Amiga 4000/040 with 8 MiB of fast memory, booted
with the free AROS ROM from the **amiga-kickstartaros** package: no
Commodore Kickstart is needed. The boot disk is a read-only hard disk
(*DH0.zip*) made from the files of the original disk: its startup
sequence runs the intro (StarCondomIntro), then the demo (STARCONDOM).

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
**F12**
:   Open the fs-uae menu, which can also quit fs-uae.

**Alt+Enter**
:   Toggle between fullscreen and window mode.

**F12+G**
:   Release the mouse.

# FILES
*/usr/share/starcondom-by-hexodnova/starcondom-by-hexodnova.fs-uae*
:   fs-uae configuration of the demo.

*/usr/share/starcondom-by-hexodnova/DH0.zip*
:   Boot hard disk with the demo, mounted as DH0:.

# BUGS
fs-uae is not closed at the end of the demo: the boot disk is the
original one and has no command to quit the emulator. Use the fs-uae
menu (**F12**) or close the window.

# SEE ALSO
**fs-uae**(1)

Pouët page: <https://www.pouet.net/prod.php?which=92567>

# AUTHORS
Star Condom was made by Hexod and Nova.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
