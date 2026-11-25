% dassanseffortseur-by-enib(6) Version 1.0 | Das Sanseffortseur User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,lamogui
% 2026-11-25

# NAME

dassanseffortseur-by-enib - 64k intro by lamogui (ENIB)

# SYNOPSIS

**dassanseffortseur-by-enib**

# DESCRIPTION

**Das Sanseffortseur** is a 64k intro by Julien De Loor (lamogui), a
student of the ENIB engineering school, released at API8 in June 2016,
where it ranked 2nd in the PC 64k competition. It was his first demo.

The scenes are raymarched in GLSL shaders. The music, composed by Pierre
De Loor, is played in real time by the Tunefish 4 synthesizer of Brain
Control. The title refers to the elevator called "sanseffortseur" in the
French movie *Astérix & Obélix : Mission Cléopâtre*.

A GTK launcher opens first. It lets you choose the resolution (from
426x240 to 1920x1200, 426x240 by default), the full screen mode and the
FXAA anti-aliasing. Click **Demo !** to start the demo, or **Die !** to
quit. In full screen mode, the demo uses the size of the screen.

Press **Escape** to quit the demo.

This package builds the demo from the sources, with V-Sync enabled.

# OPTIONS

The program has no options of its own. The standard GTK options, such
as **\-\-display**, are accepted.

# ENVIRONMENT

**DISPLAY**
:   The X display to use.

# BUGS

The demo needs an OpenGL 2.1 driver (GLSL 1.20) and an audio output
supported by RtAudio (ALSA, PulseAudio or JACK). Without an audio device
the demo stops at once, since the animation follows the music.

# SEE ALSO

https://www.pouet.net/prod.php?which=67607

/usr/share/doc/dassanseffortseur-by-enib/readme.nfo

# AUTHORS

Julien De Loor (lamogui): code and tool.

Pierre De Loor: music.

Brain Control: Tunefish 4 synthesizer.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
