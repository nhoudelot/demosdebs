% tr1x(6) Version 1.12 | TRX User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NAME
**tr1x** - open source reimplementation of Tomb Raider 1

# SYNOPSIS
**tr1x** [*options*]

# DESCRIPTION
**tr1x** starts *Tomb Raider* (1996) with the TRX engine of LostArtefacts:
it runs **trx \--mod tr1** with the given options. TRX fixes many bugs of the
original game and adds a modern renderer, widescreen and high resolutions,
enhanced graphics and many options.

The original game data is needed (Tomb Raider PC CD-ROM, GOG or Steam): copy
the *.phd* files of *data/* into *~/.local/share/trx/games/tr1/levels/*, and
the *fmv/* and *music/* directories into *~/.local/share/trx/games/tr1/*.
The four levels of the Unfinished Business expansion (*cat.phd*,
*egypt.phd*, *end.phd* and *end2.phd*) go into
*~/.local/share/trx/games/tr1-ub/levels/*; run **tr1x \--mod tr1-ub** to play
it.

# OPTIONS
The options of **trx**(6). An option **\--mod** given to **tr1x** replaces
**tr1**.

# FILES
See **trx**(6) and */usr/share/doc/trx/README.Debian*.

# SEE ALSO
**trx**(6), **tr2x**(6), **tr3x**(6)

# AUTHORS
TRX is developed by LostArtefacts.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
