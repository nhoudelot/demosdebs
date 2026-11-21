% ArkosTracker3(1) Version 3.7 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Julien Névo
% 2026-11-21

# NAME

**ArkosTracker3** - music tracker for the AY-3-8912/YM2149 soundchip

# SYNOPSIS

**ArkosTracker3** [*song*]

**ArkosTracker3** **-h**|**\-\-help**

# DESCRIPTION

**Arkos Tracker** is a music tracker for retro-computers sharing the
AY-3-8912/YM2149 soundchip: Amstrad CPC and PCW, ZX Spectrum, Pentagon,
SpecNext, MSX, SVI, Atari ST/XE/XL, Oric, Apple II, Vectrex and Sharp
MZ-700. It supports several PSGs, hardware envelopes, digidrums, samples,
arpeggio and pitch tables, and sound effects.

Arkos Tracker 3 songs (*.aks*) are loaded and saved, and songs from Arkos
Tracker 1 and 2, STarKos, SoundTrakker 128, Chip'n'Sfx, Vortex Tracker II,
WYZ Tracker, Furnace, MOD and MIDI files can be imported.

Songs can be exported for the original hardware (AKG, AKM, AKY, FAP, RAW,
events, sound effects) with the players found in
*/usr/share/arkostracker/hardware/*, or to WAV, YM and VGM files. The same
exports are available from the command line, see **arkostracker-tools**(1).

# OPTIONS

*song*
:   Path to a song to load at startup. Any format that can be imported
    can be given.

**-h**, **\-\-help**
:   Display the usage and exit.

# FILES

*/usr/share/arkostracker/songs/*
:   Example songs.

*/usr/share/arkostracker/instruments/*
:   Example instruments.

*/usr/share/arkostracker/hardware/*
:   Sources of the players (Z80, 6502 and 68000) and their testers.

*/usr/share/arkostracker/tips/*
:   Tips shown on the splash screen.

*$XDG_CONFIG_HOME/arkostracker/ArkosTracker3.properties*
:   Preferences (*~/.config/arkostracker/* by default). On the first launch,
    an existing *~/.ArkosTracker3/ArkosTracker3.properties* from the
    upstream version is copied there.

*~/.config/ArkosTracker3/crashlog.txt*
:   Report written if the program crashes.

# BUGS

Report the bugs of the program to the author, see
<https://www.julien-nevo.com/arkostracker/>. Report the problems of the
Debian package to its maintainer.

# SEE ALSO

**arkostracker-tools**(1)

The online manual: <https://www.julien-nevo.com/arkostracker/>

# AUTHORS

Arkos Tracker is written by Julien Névo (Targhan/Arkos). The FAP player is
by Hicks/Vanity and Gozeur/Contrast, the 68000 AKY player by ggn, the
Apple II/Oric player by Arnaud Cocquière and the Atari XE/XL player by
Krzysztof Dudek.

This manual page was written for the Debian package.

# COPYRIGHT

Arkos Tracker is released under the MIT license. It uses the JUCE library
under the terms of the GNU General Public License version 3.
