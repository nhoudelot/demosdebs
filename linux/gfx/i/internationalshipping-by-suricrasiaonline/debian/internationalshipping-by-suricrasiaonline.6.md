% internationalshipping-by-suricrasiaonline(6) Version 1.0 | International Shipping User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Suricrasia Online
% 2026-11-25

# NAME

internationalshipping-by-suricrasiaonline - 4k procedural graphics by Suricrasia Online

# SYNOPSIS

[**SAMPLES**=*number*] **internationalshipping-by-suricrasiaonline**

# DESCRIPTION

**International Shipping** is a 4k procedural graphics prod by Suricrasia
Online, released at Revision 2019 in April 2019, where it won the 4k
procedural gfx competition.

A GLSL path tracer renders, line after line, a paper boat floating on an
ocean generated with FFTW. The image is shown in a full screen GTK
window, and the render time is printed on the standard output at the
end.

Press **Escape** to quit.

This package builds a normal executable from the sources instead of the
packed 4k party version.

# OPTIONS

The program has no options; see **ENVIRONMENT**.

# ENVIRONMENT

**SAMPLES**
:   Number of samples per pixel (1000 by default). More samples give a
    less noisy image, but take longer to render. Upstream timings with a
    Quadro K1000M: 1 sample 0.9 s, 10 samples 2.9 s, 100 samples 17.2 s,
    1000 samples 165.6 s; with a GTX 980 Ti: 1.2 s, 1.3 s, 2.3 s, 12.2 s.

    Example: **SAMPLES=10 internationalshipping-by-suricrasiaonline**

# BUGS

The demo needs an OpenGL 4.3 driver. The canvas is always 1920x1080:
nothing is rendered when the window is less than 1920 pixels wide.

# SEE ALSO

https://www.pouet.net/prod.php?which=81049

https://suricrasia.online/demoscene/shipping.html

# AUTHORS

blackle mori (Suricrasia Online): graphics, code.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
