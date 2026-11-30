% bashoholics-by-boozoholics(6) Version 1.0 | Bashoholics User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Boozoholics
% 2026-11-30

# NAME
**bashoholics-by-boozoholics** - Bashoholics, demo by Boozoholics

# SYNOPSIS
**bashoholics-by-boozoholics** [**\--help**]

# DESCRIPTION
**Bashoholics** is a demo by Boozoholics, released in November 2006. It ranked
3rd in the combined demo competition of Kindergarden 2006.

The demo is a bash script, which runs in a terminal of at least 60 columns and
20 rows. It is designed for 80x24: it scales to larger sizes, with a different
look. The music is played by **mpg321**(1), and the computations are done by
**bc**(1).

The demo first precomputes its effects, while "Loading.." is displayed. Press
Ctrl+C to quit.

# OPTIONS
**\--help**
:   Print the help of the launcher and exit.

# FILES
*\$XDG_RUNTIME_DIR/bashoholics.XXXXXXXXXX*
:   Private temporary directory, removed at the end. It is created in */tmp*
    when **XDG_RUNTIME_DIR** is not set.

# BUGS
The effects are synchronized with the music: they are late on a slow computer.

# SEE ALSO
**bash**(1), **bc**(1), **mpg321**(1)

Pouët page: <https://www.pouet.net/prod.php?which=27080>

# AUTHORS
Boozoholics.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
