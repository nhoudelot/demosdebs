% fr025thepopulardemo-by-farbrausch-win32(6) fr-025: the.popular.demo User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-09

# NAME
fr025thepopulardemo-by-farbrausch-win32 - launcher for the demo fr-025: the.popular.demo by Farbrausch

# SYNOPSIS
**fr025thepopulardemo-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr025thepopulardemo-by-farbrausch-win32** starts *fr-025:
the.popular.demo* (final version), a Windows demo by Farbrausch, ranked
1st in the PC demo compo at Breakpoint 2003.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 9 of Wine (Direct3D 9
over Vulkan).

A configuration window, "fr-025: the.popular.demo", opens first:

- *Screen Resolution*: the screen mode of the demo; 1024x768 is
  recommended by Farbrausch.
- *Multisampling / Anti-Aliasing*: off by default.
- *Monitor Aspect Ratio*: 4:3, 16:10 or 16:9, preselected from the
  desktop. Keep the ratio of your screen: the picture then keeps its
  proportions, even when a 4:3 screen mode is stretched to the width of a
  wide screen.
- *Loop Demo*, *Benchmark*, *Low Image Quality*, *Wait for VBlank* and
  *Windowed*.

Click "Start" to run the demo, or "Cancel" to quit.

Without option, the demo is started.

# OPTIONS
**\--help**
:   Display the help and exit.

**\--version**
:   Display the name of the launcher and the copyright of the demo, then exit.

# ENVIRONMENT
**APP_RES**=*width*x*height*
:   Start the demo in a Wine virtual desktop of this size, instead of full
    screen. Tick "Windowed" in the configuration window, or choose the
    size of the virtual desktop.
    Example: `APP_RES=1024x768 fr025thepopulardemo-by-farbrausch-win32`

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/fr025thepopulardemo-by-farbrausch-win32/*
:   The demo executable, fr-025-final2.exe, and the link d3d9.dll to the
    DLL of dxvk.

*/etc/fr025thepopulardemo-by-farbrausch-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

*/usr/share/doc/fr025thepopulardemo-by-farbrausch-win32/fr-025-final2.txt*
:   The release notes of Farbrausch: credits and settings.

# BUGS
The screen switches to the chosen resolution, and if the demo is killed,
the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=9450

# AUTHORS
fr-025: the.popular.demo was made by Farbrausch: direction and visuals by
Fiver2, code by Chaos, music by Wayfinder, character rig, animation and
choreography by Sarah Hill, character design, modelling and weighting by
giZmo, vocals by Mike May, character bones by Tiberius, additional
graphics by Phaser.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
