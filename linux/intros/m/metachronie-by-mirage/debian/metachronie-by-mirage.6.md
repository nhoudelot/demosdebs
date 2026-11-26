% metachronie-by-mirage(6) Metachronie User Manuals
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,Mirage
% 2026-11-26

# NAME
metachronie-by-mirage - run Metachronie, a 8k intro by Mirage

# SYNOPSIS
**metachronie-by-mirage** [**\-\-help**]

# DESCRIPTION
Metachronie is a 8k intro released by Mirage in February 2013.
It ended 1st in the PC intro compo at Payback 2013.

urs [Code]
Topy44 [Music, Graphics]

The intro was written for OpenDingux on the Dingoo A320 handheld console
(320x240 screen). This package runs the x86-64 Linux build released with it.

# OPTIONS
**\-\-help**
:   Display a short help text and exit.

# KEYS
**Escape**
:   Quit.

**Space**
:   Jump to the next pattern of the music, and to the matching scene.

**Backspace**
:   Jump to the previous pattern of the music.

# ENVIRONMENT
**SDL12COMPAT_WINDOW_SCALING**
:   Window scaling factor used by sdl12-compat. The launcher sets it to 3
    (960x720 window) when it is not already defined.

# INFOS
https://www.pouet.net/prod.php?which=60971

Topy44 added:

* Platform is OpenDingux (Linux-based) running on a Dingoo A320 (Chinese
  handheld console)
* 336Mhz MIPS, no GPU or other fancy stuff though
* Was supposed to be 4k, but couldn't quite make it fit, so it became 7.5k-ish
* Depends on libmodplug
* 100% Partyprod, code and music entirely made during Payback
* Was released as Wild, but was merged into the PC Introcompo as it was the
  only Wild entry

# BUGS
Closing the window does not quit the intro: press Escape.

The executable is patched at build time to fix its audio callback, which
read an uninitialised register and stayed silent with sdl12-compat
(see /usr/share/doc/metachronie-by-mirage/README.Debian).

# AUTHORS
This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
