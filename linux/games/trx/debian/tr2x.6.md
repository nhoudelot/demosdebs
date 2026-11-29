% tr2x(6) Version 1.12 | TRX User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NAME
**tr2x** - open source reimplementation of Tomb Raider II

# SYNOPSIS
**tr2x** [*options*]

# DESCRIPTION
**tr2x** starts *Tomb Raider II* (1997) with the TRX engine of LostArtefacts:
it runs **trx \--mod tr2** with the given options. TRX fixes many bugs of the
original game and adds a modern renderer, widescreen and high resolutions,
enhanced graphics and many options.

The original game data is needed (Tomb Raider II PC CD-ROM, GOG or Steam):
copy the *.tr2* files of *data/* into *~/.local/share/trx/games/tr2/levels/*,
*data/main.sfx* into *~/.local/share/trx/games/tr2/*, and the *fmv/* and
*music/* directories into *~/.local/share/trx/games/tr2/*. The levels of the
Golden Mask expansion go into *~/.local/share/trx/games/tr2-gm/levels/* and
its *main.sfx* into *~/.local/share/trx/games/tr2-gm/*; run **tr2x \--mod tr2-gm** to play it.

# OPTIONS
The options of **trx**(6). An option **\--mod** given to **tr2x** replaces
**tr2**.

# FILES
See **trx**(6) and */usr/share/doc/trx/README.Debian*.

# SEE ALSO
**trx**(6), **tr1x**(6), **tr3x**(6)

# AUTHORS
TRX is developed by LostArtefacts.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
