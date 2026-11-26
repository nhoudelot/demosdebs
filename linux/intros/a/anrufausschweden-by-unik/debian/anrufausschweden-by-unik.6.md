% anrufausschweden-by-unik(6) anruf aus schweden User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,unik
% 2026-11-26

# NAME
anrufausschweden-by-unik - run anruf aus schweden, a 64k intro by unik

# SYNOPSIS
**anrufausschweden-by-unik** [*OPTION*]

# DESCRIPTION
anruf aus schweden is a 64k intro released by unik in September 2004. It
ended 1st in the pc 64k competition at Evoke 2004.

Credits: warp (code), tomic (3D graphics), dhg (music).

This version is built from the original Windows sources, ported to SDL2,
with libxmp for the music. The intro lasts about two and a half minutes
and quits at the end.

The 16:9 picture of the intro is kept in fullscreen mode and when the
window is resized, with black borders around it.

The intro needs an OpenGL driver supporting the ARB vertex and fragment
programs (GL_ARB_vertex_program, GL_ARB_fragment_program).

# KEYS
**Escape**, **q**
:   Quit. Closing the window also quits.

**f**
:   Switch between fullscreen mode and window.

# OPTIONS
**-f**, **\-\-fullscreen**
:   Run in fullscreen mode, at the desktop resolution. This is the default.

**-w**, **\-\-window**
:   Run in a 1024x576 window, which can be resized.

**-h**, **\-\-help**
:   Display a short help and exit.

# BUGS
No known bugs.

# SEE ALSO
https://www.pouet.net/prod.php?which=13621

# AUTHORS
anruf aus schweden was made by unik: warp (Markus Gnauck, code), tomic
(3D graphics) and dhg (music).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
