% fr031fadedmemories-by-farbrausch-win32(6) fr-031: faded memories User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Farbrausch
% 2026-12-09

# NAME
fr031fadedmemories-by-farbrausch-win32 - launcher for the demo fr-031: faded memories by Farbrausch

# SYNOPSIS
**fr031fadedmemories-by-farbrausch-win32** [**\--help** | **\--version**]

# DESCRIPTION
**fr031fadedmemories-by-farbrausch-win32** starts *fr-031: faded
memories*, a Windows demo by Farbrausch, ranked 12th in the combined
demo compo at Assembly 2003.

The Windows executable is run with **wine**(1), in the Wine prefix
*~/.wine*. The dxvk library replaces the Direct3D 9 of Wine (Direct3D 9
over Vulkan).

A configuration window, "Werkkzeug", opens first:

- *Screen Resolution*: the screen mode of the demo; 1024x768 is
  recommended.
- *Multisampling / Anti-Aliasing*: off by default.
- *Monitor Aspect Ratio*: 4:3, 16:10 or 16:9. Choose the ratio of your
  screen: the picture then keeps its proportions, even when a 4:3 screen
  mode is stretched to the width of a wide screen.
- *Loop Demo*, *Wait for VBlank* and *Windowed*.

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
    Example: `APP_RES=1024x768 fr031fadedmemories-by-farbrausch-win32`

**APP_DXVK_DEBUG**
:   When set to any value, display the dxvk HUD (DXVK_HUD=full).

# FILES
*/usr/share/win32/apps/fr031fadedmemories-by-farbrausch-win32/*
:   The demo executable, fr-031.exe, and the link d3d9.dll to the DLL of
    dxvk.

*/etc/fr031fadedmemories-by-farbrausch-win32.conf*
:   Name, description and executable of the demo, read by the launcher.

*/usr/share/doc/fr031fadedmemories-by-farbrausch-win32/*
:   The release notes of Farbrausch, fr-031.txt and file_id.diz.

# BUGS
The screen switches to the chosen resolution, and if the demo is killed,
the screen can stay in that mode: restore it with **xrandr**(1).

# SEE ALSO
**wine**(1), https://www.pouet.net/prod.php?which=10542

# AUTHORS
fr-031: faded memories was made by Farbrausch: graphics by Visualice,
code by Chaos, music by Vic.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
