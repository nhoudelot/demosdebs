% funzy_enterkey(1) | funzyto770 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sylvain Huet
% 2026-11-22

# NAME

funzy_enterkey - interactively define the keyboard layout for funzyto770

# SYNOPSIS

**funzy_enterkey** [*file*]

**funzy_enterkey** **-h** | **\-\-help**

# DESCRIPTION

**funzy_enterkey** is an interactive X11 utility that creates the keyboard
layout file **keyto7** used by **funzyto770**(1). It prompts the user to
press each of the 68 keys one by one: 58 TO7 keyboard keys and 10 joystick
directions and buttons (5 per joystick).

The program opens an empty X11 window. Keep the mouse pointer inside that
window during the entire procedure. The name of each key to press is
printed in the terminal.

Without argument, the file is written to
*$XDG_CONFIG_HOME/funzyto770/keyto7* (*~/.config/funzyto770/keyto7* by
default); the directory is created if needed. **funzyto770**(1) reads this
file automatically. The path of the written file is printed at the end.

The package already ships a default layout, so this program is only needed
when the keys do not match your keyboard.

# OPTIONS

*file*
:   Write the layout to *file* instead of the default location. Use it
    later with **funzyto770 -k** *file*.

**-h**, **\-\-help**
:   Print a short help and exit.

# FILES

*$XDG_CONFIG_HOME/funzyto770/keyto7*
:   Keyboard layout written by default: 68 X11 key codes, one per line.

*/usr/share/funzyto770/keyto7*
:   Default layout shipped by the Debian package, used by
    **funzyto770**(1) when no user layout exists.

# EXAMPLES

Define your own keyboard layout:

    funzy_enterkey

Write a second layout and use it:

    funzy_enterkey ~/qwerty.keyto7
    funzyto770 -k ~/qwerty.keyto7

# SEE ALSO

**funzyto770**(1)

# BUGS

Key codes depend on the X server: a layout created on one system may not
work on another.

# AUTHORS

Written by Sylvain Huet in 1994. Packaged for Debian by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
