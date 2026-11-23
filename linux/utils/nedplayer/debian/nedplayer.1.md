% nedplayer(1) Version 3.14.98 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,bartoshe
% 2026-11-23

# NAME

nedplayer - player for productions written in the NED scripting language

# SYNOPSIS

**nedplayer** [*FILE*]

# DESCRIPTION

**nedplayer** is the runtime of the Dead Deer framework by bartoshe. It
runs productions written in the NED scripting language: demoscene
productions, interactive presentations and simple games. It renders with
OpenGL, plays sound with OpenAL and Ogg Vorbis, and reads JPEG 2000
images and TrueType fonts.

With a *FILE* argument, **nedplayer** opens that NED script in a window.
The fonts are then taken from */usr/share/nedplayer/fonts*.

Without argument, **nedplayer** reads *data/player.conf* in the current
directory. This is how packaged productions are started: their launcher
changes to the directory of the production, then runs **nedplayer**.

The window is 85% of the screen height, with a 15:9 aspect ratio.

# OPTIONS

**nedplayer** has no options.

*FILE*
: NED script to run (usually a *.ned* file). A relative name is resolved
  against the current directory. The script runs in a window.

# CONFIGURATION

*data/player.conf* is a text file of three lines:

1. the NED script to run, relative to the base directory of line 2
   (or an absolute path);
2. the base directory, usually **.** (the current directory); the fonts
   are read from its *fonts/* sub-directory;
3. the display mode: **windowed** opens a window, any other value
   (**fullscreen** for example) runs in full screen.

The following lines are ignored. Example:

```
data/script_fire_tutorial.ned
.
fullscreen
```

# FILES

*data/player.conf*
: Configuration read when **nedplayer** runs without argument.

*/usr/share/nedplayer/fonts/*
: TrueType fonts used by the scripts. They are links to the system fonts:
  *tahoma.ttf* (package fonts-wine), *segoe.ttf* (package fonts-segoe) and
  the Microsoft core fonts *arial.ttf*, *cour.ttf*, *impact.ttf*,
  *trebuc.ttf* and *verdana.ttf* (package ttf-mscorefonts-installer).

# EXIT STATUS

**0**
: Normal exit.

**non-zero**
: *FILE* or *data/player.conf* could not be opened, or the player could
  not start.

# BUGS

On amd64, the scripts are compiled to x86-64 machine code at run time.
This compiler does not exist for the other architectures: there, the
Debian package uses the bytecode interpreter of the engine, which is
slower.

A script that uses one of the Microsoft core fonts needs the
ttf-mscorefonts-installer package, which downloads them.

# SEE ALSO

**nedscript-fire-tutorial**, the fire effect tutorial (package
nedscript-fire-tutorial).

Dead Deer project: <https://deaddeer.free.fr/> and
<https://sourceforge.net/projects/deaddeer/>

# AUTHORS

NED Player and the Dead Deer framework are written by Laurent Cancé
Francis (bartoshe).

Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

NED Player is distributed under the GNU General Public License, version 3
or later.
