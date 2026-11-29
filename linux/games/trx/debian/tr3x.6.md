% tr3x(6) Version 1.12 | TRX User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NAME
**tr3x** - open source reimplementation of Tomb Raider III

# SYNOPSIS
**tr3x** [*options*]

# DESCRIPTION
**tr3x** starts *Tomb Raider III* (1998) with the TRX engine of
LostArtefacts: it runs **trx \--mod tr3** with the given options. TRX fixes
many bugs of the original game and adds a modern renderer, widescreen and high
resolutions, enhanced graphics and many options.

The original game data is needed (Tomb Raider III PC CD-ROM, GOG or Steam):
copy the *.tr2* files of *data/* into *~/.local/share/trx/games/tr3/levels/*,
*data/main.sfx* into *~/.local/share/trx/games/tr3/*, *audio/cdaudio.wad*
into *~/.local/share/trx/games/tr3/audio/*, and the *cuts/* and *fmv/*
directories into *~/.local/share/trx/games/tr3/*. The levels of The Lost
Artifact expansion go into *~/.local/share/trx/games/tr3-la/levels/* and its
*main.sfx* into *~/.local/share/trx/games/tr3-la/*; run **tr3x \--mod tr3-la** to play it.

# OPTIONS
The options of **trx**(6). An option **\--mod** given to **tr3x** replaces
**tr3**.

# FILES
See **trx**(6) and */usr/share/doc/trx/README.Debian*.

# SEE ALSO
**trx**(6), **tr1x**(6), **tr2x**(6)

# AUTHORS
TRX is developed by LostArtefacts.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
