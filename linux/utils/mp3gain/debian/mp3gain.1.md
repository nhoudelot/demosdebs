% mp3gain(1) Version 1.6.2 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Stefan Fritsch
% 2026-11-22

## NAME

**mp3gain** - lossless mp3 normalizer with statistical analysis

## SYNOPSIS

**mp3gain** [*options*] *infile* [*infile2* ...]

**mp3gain** **-h**|**-?** [**wrap**]

**mp3gain** **-v**

## DESCRIPTION

**mp3gain** analyzes and adjusts mp3 files so that they have the same volume.

**mp3gain** does not just do peak normalization, as many normalizers do.
Instead, it does some statistical analysis (the ReplayGain algorithm) to
determine how loud the file actually sounds to the human ear. The changes
**mp3gain** makes are completely lossless: the program adjusts the mp3 file
directly, without decoding and re-encoding.

**mp3gain** can write the gain change directly into the encoded data. The
adjustment then works with all mp3 players, without support for a special
tag. This mode is activated by any of the options **-r**, **-a**, **-g** or
**-l**. Undo information is stored in a tag, so the change can be reverted
with **-u**.

Without these options, **mp3gain** only analyzes the files, prints the
recommended gain changes and stores them in a tag. The tag is written in
APEv2 format (default) or in ID3v2 format (with **-s i**). Players that
support ReplayGain can use it. To only print the recommended gain change,
without modifying the files at all, use **-s s**.

When several files are given, they are also analyzed as an album (unless
**-e** is used).

The gain is changed in steps of 1.5 dB (one "mp3 gain" unit).

## OPTIONS

Each option must be a separate argument: write **-d 2.5**, not **-d2.5**,
and **-r -k** rather than **-rk**. Options are case-insensitive, except
**-t** and **-T**.

**-a**
:   Apply Album gain automatically. The files are all from the same album:
    a single gain change is applied to all files, so their loudness relative
    to each other remains unchanged, but the average album loudness is
    normalized.

**-c**
:   Ignore the clipping warning when applying gain. Without this option,
    **mp3gain** stops and asks before applying a gain change to a file that
    might clip.

**-d** *n*
:   Modify the suggested dB gain by the floating-point number *n*.

**-e**
:   Skip Album analysis, even if multiple files are listed.

**-f**
:   Assume the input file is an MPEG 2 Layer III file (do not check for
    mis-named Layer I or Layer II files).

**-g** *i*
:   Apply gain *i* (in 1.5 dB steps) without doing any analysis.

**-h**, **-?** [**wrap**]
:   Show a summary of options and exit. With **wrap**, explain first what the
    **-w** option does.

**-k**
:   Automatically lower the Track or Album gain so that the audio does not
    clip.

**-l** *channel* *i*
:   Apply gain *i* to channel *channel* only (**0** for the left channel,
    **1** for the right channel) without doing any analysis. This only works
    for stereo files, not for joint stereo files.

**-m** *i*
:   Modify the suggested mp3 gain by the integer *i*.

**-o**
:   Output a database-friendly, tab-delimited list.

**-p**
:   Preserve the original file timestamp.

**-q**
:   Quiet mode: no status messages.

**-r**
:   Apply Track gain automatically (all files set to equal loudness).

**-s c**
:   Only check stored tag info (no other processing).

**-s d**
:   Delete stored tag info (no other processing).

**-s s**
:   Skip (ignore) stored tag info: do not read or write tags.

**-s r**
:   Force re-calculation: do not read tag info.

**-s u**
:   Force the update of the stored tag info, even when it seems up to date.

**-s i**
:   Use an ID3v2 tag for mp3 gain info. If the file contains gain data in
    APEv2 format, it is converted to ID3v2.

**-s a**
:   Use an APEv2 tag for mp3 gain info (default).

**-t**
:   Write the modified mp3 to a temporary file, then replace the original
    file with it (default).

**-T**
:   Directly modify the bytes of the original file (opposite of **-t**).

**-u**
:   Undo the changes made by **mp3gain** (based on the stored tag info).

**-v**
:   Show the version number and exit.

**-w**
:   "Wrap" the gain change if gain+change > 255 or gain+change < 0 (see
    **THE WRAP OPTION** below).

**-x**
:   Only find the maximum amplitude of the file.

If you specify both **-r** and **-a**, only the last one is used.

## THE WRAP OPTION

The "global gain" field that **mp3gain** adjusts is an 8-bit unsigned
integer, so the possible values are 0 to 255. Most mp3 files do not go over
230, so the gain can be raised by 37 dB without a problem.

The problem is at the bottom of the range. Some encoders create frames with
0 as the global gain for silent frames. In the past, **mp3gain** simply
wrapped the result up to 255 when the gain went below 0. A few encoders,
however, create 0-gain frames that still contain audio data: if the gain of
such a file is lowered, the global gain suddenly becomes huge, and the file
may play a brief, very loud blip.

So the default behavior of **mp3gain** is to not wrap gain changes:

1. If the gain change would make a frame's global gain drop below 0, the
   global gain is set to 0.
2. If the gain change would make a frame's global gain grow above 255, the
   global gain is set to 255.
3. If a frame's global gain is already 0, it is not changed, even if the
   gain change is positive.

To use the original "wrapping" behavior, use the **-w** option.

## EXAMPLES

Analyze an album and store the results in APEv2 tags:

    mp3gain *.mp3

Normalize each file to the same loudness, lowering the gain if needed to
avoid clipping:

    mp3gain -r -k *.mp3

Normalize a whole album, keeping the relative loudness of the tracks:

    mp3gain -a -k *.mp3

Undo the changes:

    mp3gain -u *.mp3

## EXIT STATUS

**0** if all files were processed, **1** if an error occurred.

## BUGS

Only MPEG Layer III files are supported. Free format bitrates are not
supported.

## SEE ALSO

**aacgain**(1), **mpg123**(1)

The ReplayGain specification: <https://wiki.hydrogenaud.io/index.php?title=ReplayGain_specification>

Homepage: <https://mp3gain.sourceforge.net/>

## AUTHORS

**mp3gain** was written by Glen Sawyer, with the ReplayGain analysis code of
David Robinson.

The first manual page was written by Stefan Fritsch for Debian.
This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2001-2009 Glen Sawyer.

This library is free software; you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published by the
Free Software Foundation; either version 2.1 of the License, or (at your
option) any later version.
