% propulse(1) Version 0.9.6.1 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,hukka
% 2026-11-23

# NAME

**propulse** - crossplatform tracker compatible with Amiga ProTracker modules

# SYNOPSIS

**propulse**

# DESCRIPTION

**Propulse** is a tracker for creating and playing Amiga ProTracker compatible
modules (.MOD), using an interface inspired by Impulse Tracker and Schism
Tracker.

It features a highly accurate playback engine based on 8bitbubsy's work,
itself derived from a disassembly of the original Amiga ProTracker. Test cases
such as *black_queen.mod* and the MPT test modules play correctly.

Modules and samples are opened with the built-in file requesters (**F9** and
the sample screen), or by dropping a file onto the window.

Features:

- Familiar keyboard commands from Impulse Tracker and Schism Tracker
- Fully configurable keybindings, colour palettes, bitmap fonts, and screen
  layouts
- WAV export with optional loop and fade out
- Integrated mouse-driven sample editor

# OPTIONS

**propulse** does not take any command-line option or argument.

# SUPPORTED FORMATS

**MOD**
:   Loads and saves Amiga ProTracker modules, and loads 15-sample Ultimate
    SoundTracker modules, NoiseTracker modules and PowerPacked files.

**P61A**
:   Imports The Player 6.1a crunched modules.

**IT**, **S3M**
:   Imports Impulse Tracker and Scream Tracker 3 modules.

**Samples**
:   Raw, IFF 8SVX and WAV, plus MP3 and Ogg Vorbis through the BASS library.

# KEYS

The default global shortcuts are listed below. Press **F1** on any screen
for the shortcuts of that screen. All of them can be changed in
*keyboard.ini*.

**Escape**
:   Main menu.

**F1**, **Ctrl+F1**
:   Help for the current screen, about screen.

**F2**, **F3**, **F11**, **F12**
:   Pattern editor, sample list, order list, configuration.

**F4**
:   Message log.

**F5**, **F6**, **F7**, **F8**
:   Play song, play pattern, play from cursor, stop.

**F9**, **Ctrl+O**
:   Load a module.

**F10**, **Ctrl+S**
:   Save as, save the current module.

**Shift+F10**
:   Render the selected pattern data to a sample.

**Ctrl+1** to **Ctrl+4**
:   Mute or unmute a channel.

**Alt+Return**
:   Toggle fullscreen mode.

**Ctrl+Q**
:   Quit.

# FILES

*\$XDG_CONFIG_HOME/propulse/propulse.ini*
:   Program settings. *\$XDG_CONFIG_HOME* defaults to *~/.config*.

*\$XDG_CONFIG_HOME/propulse/keyboard.ini*
:   Keybindings.

*\$XDG_CONFIG_HOME/propulse/palette.ini*
:   Current colour palette.

*\$XDG_CONFIG_HOME/propulse/bookmarks-modules.ini*, *\$XDG_CONFIG_HOME/propulse/bookmarks-samples.ini*
:   Bookmarked directories of the module and sample file requesters.

*/usr/share/propulse/data/*
:   Shared data: bitmap fonts, colour palettes, screen layouts, MIDI
    controller definitions and help text.

# BUGS

Please report bugs at <https://github.com/hukkax/Propulse/issues>.

# SEE ALSO

**schismtracker**(1)

# AUTHORS

Propulse was written by hukka (Joel Toivonen) <https://github.com/hukkax>.
Its replayer is adapted from pt2play by Olav Sørensen (8bitbubsy).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Copyright 2016-2022 Joel Toivonen (hukka). Propulse is distributed under the
GNU Lesser General Public License version 3.
