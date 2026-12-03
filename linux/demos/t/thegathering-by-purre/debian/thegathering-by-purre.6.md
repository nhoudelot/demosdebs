% thegathering-by-purre(6) The Gathering User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Purre
% 2026-12-03

# NAME
thegathering-by-purre - run the demo The Gathering by Purre

# SYNOPSIS
**thegathering-by-purre**

**thegathering-by-purre** **\-\-help**

# DESCRIPTION
**The Gathering** is a Linux demo released by Purre in April 2017: a ray
marched scene, drawn by a fragment shader. It ranked 6th in the demo
competition at The Gathering 2017.

The demo runs in full screen. Press **Escape** to quit.

# OPTIONS
**\-\-help**
:   Display help for the command and exit.

# FILES
*/usr/lib/x86_64-linux-gnu/thegathering-by-purre/ShaderViewer*
:   The executable released by Purre, started by **thegathering-by-purre**.

*/usr/share/thegathering-by-purre/music.bmm*
:   Music of the demo.

# INFOS
https://www.pouet.net/prod.php?which=69753

# BUGS
The executable crashes when it quits (segmentation fault in the audio
thread, which still reads the music once it is closed). The release does
not contain the texture *text.png*, so Qt prints
"QOpenGLTexture::setData() tried to set a null image" at startup.

# AUTHORS
The demo was made by Purre.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
