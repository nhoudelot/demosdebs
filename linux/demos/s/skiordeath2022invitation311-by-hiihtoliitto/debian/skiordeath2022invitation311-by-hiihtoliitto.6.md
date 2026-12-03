% skiordeath2022invitation311-by-hiihtoliitto(6) Version 1.0 | Ski or Death 2022 Invitation 3.11 User Manuals
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hiihtoliitto
% 2026-12-02

# NAME
**skiordeath2022invitation311-by-hiihtoliitto** - Ski or Death 2022 Invitation 3.11, demo by Hiihtoliitto

# SYNOPSIS
**skiordeath2022invitation311-by-hiihtoliitto** [*options*]

# DESCRIPTION
**Ski or Death 2022 Invitation 3.11** is the invitation demo by
Hiihtoliitto to the Ski or Death 2022 party, released in 2021 and
ranked 6th in the pc demo competition at Deadline 2021. It runs on the
GrinderKit/Verso demo engine by Dahlia.

Without option, a setup dialog lets you choose the display, resolution
and audio device.

# OPTIONS
**-w**, **\--window**
:   Windowed mode.

**-f**, **\--fullscreen-desktop**
:   Fullscreen with the desktop resolution (default).

**-k**, **\--skipdialog**
:   No setup dialog: use the defaults and the given options.

**-d**, **\--display** *DISPLAY*
:   Display index or name, e.g. 0 or "LG" (default: 0).

**-D**, **\--displays**
:   List the displays and exit.

**-m**, **\--displaymode** *MODE*
:   Display mode, e.g. 0 or "1920x1080 @ 60hz" (not applied with
    **\--fullscreen-desktop**).

**-M**, **\--displaymodes**
:   List the display modes of the selected display and exit.

**-s**, **\--downscale** *RATIO*
:   Resolution downscale ratio: 1:1, 1:2, 1:4 or 1:8 (default: 1:1).

**-a**, **\--audio** *DEVICE*
:   Audio device, e.g. 0 or "Built-in output" (default: system default).

**-A**, **\--listaudio**
:   List the audio devices and exit.

**-U**, **\--muteaudio**
:   Mute the audio.

**-V**, **\--novsync**
:   Disable vsync.

**-R**, **\--unrestrictedfps**
:   Do not limit the frame rate.

**-h**, **\--help**
:   Display help and exit.

# FILES
*/usr/share/skiordeath2022invitation311-by-hiihtoliitto/*
:   Data of the demo: shaders, models, textures, fonts, music and
    JavaScript timeline.

# BUGS
No known bugs.

# SEE ALSO
Pouët page: <https://www.pouet.net/prod.php?which=90093>

Source code: <https://gitlab.com/dahliazone/pc/hiihtoliitto/ski-or-death-2022-invitation-3.11-sp1>

# AUTHORS
Code by savupiippu; music and JavaScript by jorma ollila feat. Rob
Hubbard; shaders by Hiihtopiällikkö, ruoetsalainen luukku,
murtomaalurkki and Michelangelo of Turtles.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.
