% fit039boy-by-fit(6) Version 1.0+1 | fit-039: Boy User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-12-01

# NAME
**fit039boy-by-fit** - fit-039: Boy, demo by Fit

# SYNOPSIS
**fit039boy-by-fit** [**-w**] [**-nofsaa**] [**-nosound**] [**-text**]
[**-pink**] [**-res** *X* *Y*]

# DESCRIPTION
**fit-039: Boy** is a demo by Fit, released in June 2008. It ranked 1st in the
demo competition of Icons 2008.

The demo starts in fullscreen, unless **-w** is given. The window can be
resized, and the 4:3 ratio is kept.

# OPTIONS
**-w**
:   Run in a window.

**-nofsaa**
:   Do not use full-scene antialiasing (ugly but fast).

**-nosound**
:   Run without sound.

**-text**
:   Also print the picture as text in the terminal.

**-res** *X* *Y*
:   Set the size of the window. Use a 4:3 size.

**-pink**
:   Run the alternative version of the demo. It needs *carrot_porn.mp3*, which
    is not in the package.

# KEYS
**f**
:   Switch between fullscreen and window.

**q**, **Escape**
:   Quit.

# EXAMPLES
Run the demo as text in the terminal:

    fit039boy-by-fit -w -text -res $COLUMNS $LINES

# FILES
*/usr/share/fit039boy-by-fit/data/carrot_porn.mp3*
:   The music of **-pink**, to be downloaded from
    <http://ftp.kameli.net/pub/fit/boy/carrot_porn.mp3>.

# BUGS
No known bugs.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=50696>

# AUTHORS
fit-039: Boy was made by Marq (code, graphics) and roz (music).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
