% thegnusongkaraoke-by-s3k7lunch(6) The GNU Song Karaoke User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,s3k7lünch
% 2026-12-03

# NAME
thegnusongkaraoke-by-s3k7lunch - run The GNU song (RMS) - karaoke by s3k7lünch

# SYNOPSIS
**thegnusongkaraoke-by-s3k7lunch** [**-f** | **\-\-fullscreen** | **-w** | **\-\-window**] [*script*]

**thegnusongkaraoke-by-s3k7lunch** **-h** | **\-\-help**

# DESCRIPTION
**The GNU song (RMS) - karaoke** is a slideshow released by s3k7lünch in
April 2002. It shows the lyrics of the Free Software Song, sung by
Richard Stallman, over drawings and photos of free software figures. It
ranked 1st in the wild competition at Mainframe 2002.

mrtm [Code]
upiom [Music player code]

The demo starts in a 640x480 window. The window can be resized: the
picture keeps its 4:3 ratio, with black borders. The music is played by
**mplayer**(1).

# OPTIONS
**-f**, **\-\-fullscreen**
:   Start in full screen.

**-w**, **\-\-window**
:   Start in a window (default).

**-h**, **\-\-help**
:   Display help for the command and exit.

*script*
:   Run another script instead of
    */usr/share/thegnusongkaraoke-by-s3k7lunch/script.txt*. A script line
    is a command such as *setimg(file.pcx)*, *text(word %highlighted% word)*,
    *usleep(microseconds)*, *sleep(seconds)* or *clearscreen(r,g,b)*;
    lines starting with *;* are comments.

# KEYS
**f**
:   Switch between full screen and window.

**Escape**, **q**
:   Quit. Closing the window quits too.

# FILES
*/usr/share/thegnusongkaraoke-by-s3k7lunch/*
:   Pictures, font, script and music of the demo.

# INFOS
https://www.pouet.net/prod.php?which=7534

# BUGS
The group notes that the supplied script is out of sync with the music.

# SEE ALSO
**mplayer**(1)

# AUTHORS
The demo was made by s3k7lünch.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
