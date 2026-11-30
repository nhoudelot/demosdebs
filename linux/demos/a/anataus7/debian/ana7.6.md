% ana7(6) Version 1.0 | Anataus 7 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-11-30

# NAME
**ana7** - Anataus 7, demo by Fit

# SYNOPSIS
**ana7**

# DESCRIPTION
**Anataus 7** is a demo by Fit, released at Assembly 2000.

The program must be started from a terminal: it first asks for the sound
device, then for the video mode, on its standard input.

# OPTIONS
This program has no options.

# BUGS
The sound goes through OSS (*/dev/dsp*). When this device does not exist, the
demo can only be played without sound; the **osspd** package provides it.

The executable is the upstream prebuilt one, for i386.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=992>

# AUTHORS
Code by Pete and Marq, music by yzi.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
