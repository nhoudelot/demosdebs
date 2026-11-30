% shipwright(6) Version 9.3.1 | Games Manual
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,HarbourMasters
% 2026-11-29

# NAME

shipwright - Ship of Harkinian, a PC port of The Legend of Zelda: Ocarina of Time

# SYNOPSIS

**shipwright**

# DESCRIPTION

Ship of Harkinian (SoH) is a native PC port of *The Legend of Zelda:
Ocarina of Time*, built by HarbourMasters from the decompilation of the
game. It adds high resolutions and widescreen, modern controller support,
texture packs and mods, many enhancements and a randomizer.

The package does not contain any game data. On the first launch, when no
**oot.o2r** or **oot-mq.o2r** file is found, the game offers to generate
one: choose a ROM of Ocarina of Time (or of Master Quest) in the file
dialog, and its assets are extracted into the data directory. Archives
made by an older version of the game are removed and extracted again. The
supported ROMs are listed in
*/usr/share/doc/shipwright/supportedHashes.json*. The file dialog needs
**zenity**(1) or **kdialog**(1).

# OPTIONS

**shipwright** has no command line options. All settings are changed in
the game menu.

# KEYS

**F1**
:   Show or hide the menu bar.

**F11**
:   Toggle between fullscreen and window.

# ENVIRONMENT

**SHIP_HOME**
:   Directory used instead of *$XDG_DATA_HOME/shipwright* for the user
    data (see FILES).

**XDG_DATA_HOME**
:   Base directory of the user data, *~/.local/share* if unset.

# FILES

*$XDG_DATA_HOME/shipwright/oot.o2r*, *$XDG_DATA_HOME/shipwright/oot-mq.o2r*
:   Game assets extracted from the ROM.

*$XDG_DATA_HOME/shipwright/shipofharkinian.json*, *$XDG_DATA_HOME/shipwright/imgui.ini*
:   Settings.

*$XDG_DATA_HOME/shipwright/Save/*
:   Saved games.

*$XDG_DATA_HOME/shipwright/mods/*
:   Mods and texture packs (*.o2r*, *.zip* or *.otr* files), loaded at
    start-up.

*$XDG_DATA_HOME/shipwright/logs/*
:   Log files.

*/usr/share/games/shipwright/*
:   **soh.o2r** (custom assets of the port) and, in *assets/*, the
    descriptions of the assets to extract from each supported ROM.

# BUGS

Report bugs to <https://github.com/HarbourMasters/Shipwright/issues>.

# SEE ALSO

*/usr/share/doc/shipwright/README.Debian*

# AUTHORS

Ship of Harkinian is developed by HarbourMasters.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
