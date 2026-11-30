% business-by-jumalauta(6) Version 1.0 | Business User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jumalauta
% 2026-11-30

# NAME
**business-by-jumalauta** - Business, demo by Jumalauta

# SYNOPSIS
**business-by-jumalauta** [*options*]

# DESCRIPTION
**Business** is a demo by Jumalauta, released in March 2012. It ranked 1st in
the combined demo competition of Instanssi 2012.

"The preacher man says it's the end of time... he says that america's rivers
are going dry. The interest is up, the stock markets are down."

Without **\--noMenu**, a window first asks for the resolution. Press Escape to
quit the demo.

# OPTIONS
**\--help**
:   Print the help of the launcher and exit. It must be the first option.

**\--noMenu**
:   Start the demo without the menu.

**\--resolution** *width*x*height*
:   Size of the image, for example **1024x768**. The default is 1280x720.

**\--fullscreen** *0*|*1*
:   Run in a window (0) or in fullscreen (1, the default).

**\--muteSound**
:   Do not play the music.

**\--changePosition** *seconds*
:   Start the demo at this position.

**\--resolution** and **\--fullscreen** are only meant to be used with
**\--noMenu**.

# BUGS
The executable is the upstream prebuilt one, for i386. It does not check that
the value of an option is present, and crashes when it is missing.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=58845>

# AUTHORS
Code by Haluttu maksullinen bisnesnainen, music by Anteeksi neiti, mutta
antaisitteko powerpointillisen slidejä?

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
