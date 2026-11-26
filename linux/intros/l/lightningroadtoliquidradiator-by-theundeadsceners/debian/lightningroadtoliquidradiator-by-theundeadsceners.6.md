% lightningroadtoliquidradiator-by-theundeadsceners(6) Lightning Road To Liquid Radiator User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Undead Sceners
% 2026-11-26

# NAME
**lightningroadtoliquidradiator-by-theundeadsceners** - the command to run
Lightning Road To Liquid Radiator, a 64k intro by The Undead Sceners

# SYNOPSIS
**lightningroadtoliquidradiator-by-theundeadsceners** [*WIDTH* *HEIGHT* [**f**]]

**lightningroadtoliquidradiator-by-theundeadsceners** **\-\-help**

# DESCRIPTION
Lightning Road To Liquid Radiator (lr2lr) is a Linux 64k intro by skypers
of The Undead Sceners, released in May 2013 at Outline, where it ranked
4th in the combined demo/intro competition.

The intro needs OpenGL 3.3 with the GL_ARB_tessellation_shader extension.
Its music is played through ALSA at 44100 Hz.

# OPTIONS
*WIDTH* *HEIGHT*
:   Run in a window of this size, for example **1920 1080**. Without any
    argument, the intro runs in a 1280x720 window.

*WIDTH* *HEIGHT* **f**
:   Run in fullscreen mode at this resolution.

**-h**, **\-\-help**
:   Display a short help and exit.

# FILES
*/usr/lib/x86_64-linux-gnu/lightningroadtoliquidradiator-by-theundeadsceners/lr2lr*
:   Executable of the intro.

# BUGS
If there is no sound, the default ALSA device probably does not accept
44100 Hz: install **pipewire-alsa**, which converts the sample rate.

# SEE ALSO
https://www.pouet.net/prod.php?which=61355

# AUTHORS
Lightning Road To Liquid Radiator was written by skypers of The Undead
Sceners.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
