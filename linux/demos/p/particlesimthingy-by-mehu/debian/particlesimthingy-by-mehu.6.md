% particlesimthingy-by-mehu(6) Version 1.0+git20200222 | Particle sim thingy User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mehu
% 2026-12-02

# NAME
**particlesimthingy-by-mehu** - Particle sim thingy, demo by Mehu

# SYNOPSIS
**particlesimthingy-by-mehu** [**-f**] [**-w** *width*] [**-h** *height*] [**-b** *bpm*] [**-r** *rows*] [**-a** *major*] [**-i** *minor*] [**-e** | **-c** | **-m**] [*title*]

# DESCRIPTION
**Particle sim thingy** is a demo by Mehu, released in February 2020. It
ranked 6th in the One Scene competition of Assembly Winter 2020. Thousands
of particles carried by a wind field are simulated, then rendered with
OpenGL ES 2.0 and post-processing (bloom, blur, noise, CRT distortion).
The scene is written in Rust, and run by the mehustin loader (SDL2,
stb_vorbis and GNU Rocket).

Without any option, the demo runs in fullscreen at the resolution of the
desktop. The particle simulation is computed before the demo starts, which
takes a few seconds. The demo stops at the end of the music.

# OPTIONS
**-f**
:   Run in a window instead of fullscreen (1280x720 by default).

**-w** *width*, **-h** *height*
:   Size of the window, used with **-f**.

**-b** *bpm*, **-r** *rows*
:   Tempo of the music (default: 70 beats per minute) and number of rows
    per beat of the sync tracks (default: 16). Other values break the
    synchronization of the demo.

**-a** *major*, **-i** *minor*
:   Version of the OpenGL context (default: 2.0).

**-e**, **-c**, **-m**
:   Profile of the OpenGL context: OpenGL ES (default), core, or
    compatibility.

*title*
:   Title of the window.

# CONTROLS
**Esc**, **q**, or closing the window
:   quit.

# FILES
*/usr/share/particlesimthingy-by-mehu/*
:   Music, shaders and GNU Rocket sync tracks of the demo.

# BUGS
No known bugs.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=90148>

Source code: <https://github.com/gustafla/particle-sim-thingy> and
<https://github.com/gustafla/mehustin>

# AUTHORS
Code by Mehu (Lauri Gustafsson).

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
