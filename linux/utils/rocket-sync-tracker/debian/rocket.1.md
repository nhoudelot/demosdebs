% rocket(1) Version 0.11.0 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rocket contributors
% November 2026

# NAME

rocket - sync-tracker editor for demoscene productions

# SYNOPSIS

**rocket** [*FILE*.rocket]

# DESCRIPTION

**rocket** is the graphical editor of Rocket, a sync-tracker: a tool for
synchronizing music and visuals in demoscene productions. It is shipped in
the **rocket-sync-tracker** package.

The editor is laid out like a music tracker: tracks (columns) hold named
variables, and rows represent discrete points in time. Key-frames can be set
at any row, and Rocket interpolates between adjacent key-frames according to
a per-key-frame interpolation mode.

During development, the demo is linked against **librocket** (C, package
**librocket-dev**) or uses **jsRocket** (JavaScript, package
**node-jsrocket**). It connects to the editor, which drives the playback
position and mirrors every edit in real time. For the final release, the
demo is built in player mode and reads back the data-set exported from the
editor, without any network connection.

# OPTIONS

*FILE*.rocket
:   Open this project file on startup. At most one file can be given:
    with more arguments, the editor shows a usage error.

The program takes no other option, apart from the standard Qt options
(for example **-platform**, **-style** or **-geometry**), described in the
Qt documentation.

# INTERPOLATION MODES

**Step**
:   Always returns the exact value of the key-frame (no interpolation).

**Linear**
:   Linearly interpolates between the current and the next key-frame value.

**Smooth**
:   Applies a smooth-step (S-curve) interpolation between two values.

**Ramp**
:   Like Linear, with an additional exponentiation applied to the
    interpolation factor.

# KEYBOARD SHORTCUTS

## Navigation

**Up**/**Down**/**Left**/**Right**
:   Move the cursor.

**Tab**/**Shift+Tab**
:   Move to the next or previous track.

**PgUp**/**PgDn**
:   Move the cursor 16 rows up or down.

**Home**/**End**
:   Move the cursor to the first or last row.

**Ctrl+Home**/**Ctrl+End**
:   Move the cursor to the first or last track.

**Ctrl+Left**/**Ctrl+Right**
:   Move the current track left or right.

**k**
:   Toggle a bookmark on the current row.

**Alt+PgUp**/**Alt+PgDn**
:   Go to the previous or next bookmark.

**Ctrl+1** ... **Ctrl+8**, **Ctrl+9**
:   Switch to the given page tab, or to the last one.

## Editing

*value*, then **Enter**
:   Typing a number starts editing the key-frame at the cursor;
    **Enter** validates it and **Esc** cancels.

**Del**
:   Delete the key-frames in the selection.

**i**
:   Cycle through the interpolation modes.

**Shift+Up**/**Down**/**Left**/**Right**
:   Extend the selection.

**Ctrl+A**, **Ctrl+T**
:   Select everything, or the current track.

**Ctrl+C**, **Ctrl+X**, **Ctrl+V**
:   Copy, cut and paste.

**Ctrl+Z**, **Shift+Ctrl+Z**
:   Undo and redo.

**Ctrl+B**
:   Bias the selected key-frames by a given amount.

**Shift+Ctrl+Up**/**Shift+Ctrl+Down**
:   Quick-bias the selection by +0.1/-0.1.

**Ctrl+Up**/**Ctrl+Down**
:   Quick-bias the selection by +1/-1.

**Ctrl+PgUp**/**Ctrl+PgDn**
:   Quick-bias the selection by +10/-10.

**Shift+Ctrl+PgUp**/**Shift+Ctrl+PgDn**
:   Quick-bias the selection by +100/-100.

**Ctrl+R**
:   Set the number of rows of the document.

## Files and playback

**Ctrl+N**, **Ctrl+O**, **Ctrl+S**, **Shift+Ctrl+S**
:   New, open, save and save as.

**Ctrl+E**
:   Remote export: ask the connected demo to write its track files.

**Space**
:   Pause or resume the connected demo.

**Ctrl+Q**
:   Quit.

# FILES

*\*.rocket*
:   XML project file holding all the tracks and key-frames of a production.

*$XDG_CONFIG_HOME/GNU Rocket Foundation/GNU Rocket Editor.conf*
:   User settings: recent files and track font. **$XDG_CONFIG_HOME**
    defaults to *~/.config*.

*/usr/share/rocket-sync-tracker/examples/*
:   C++ example (package **librocket-dev**).

*/usr/share/javascript/jsrocket/*
:   Browser builds of jsRocket (package **node-jsrocket**).

# NOTES

The editor listens on TCP port **1338** for demos linked against
**librocket**, and on WebSocket port **1339** for browser demos using
**jsRocket**. Both servers listen on all network interfaces.

A demo is compiled in player mode by defining the **SYNC_PLAYER**
preprocessor symbol, and linked against *librocket-player.a* instead of
*librocket.a*.

# BUGS

Report bugs at <https://github.com/rocket/rocket/issues>.

# SEE ALSO

*/usr/share/doc/rocket-sync-tracker/README.md*,
<https://github.com/rocket/rocket>

# AUTHORS

Rocket was written by Erik Faye-Lund and the Rocket contributors.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Rocket is distributed under the zlib license.
