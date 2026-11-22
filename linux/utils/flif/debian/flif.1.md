% flif(1) Version 0.4 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jon Sneyers
% 2026-11-22

## NAME

**flif**, **gif2flif**, **apng2flif** - convert image files from or to FLIF

## SYNOPSIS

**flif** [*OPTION*]... [**-d**] *input.flif* *output_file*

**flif** [*OPTION*]... [**-e**] *input_file*... *output.flif*

**flif** [*OPTION*]... [**-t**] *input.flif* *output.flif*

**flif** **-i** *input.flif*...

**gif2flif** *input.gif* [*output.flif* [*flif-options*]]

**apng2flif** *input.png* [*output.flif* [*flif-options*]]

## DESCRIPTION

**flif** encodes and decodes images in the **Free Lossless Image Format**
(FLIF). Input and output formats can be PNG, PAM, PNM (PPM, PGM, PBM) or
FLIF. Metadata can be extracted or inserted using input or output files
with specific extensions: ICC color profiles (extension *.icc*), Exif
metadata (extension *.exif*) or XMP metadata (extension *.xmp*).

**flif** automatically deduces the action (encode, decode or transcode)
from the names and contents of the files. The specifiers **-e** (encode),
**-d** (decode) and **-t** (transcode) are optional and can be safely
omitted. The extension of the output file (the last argument) determines
the image format that is used.

The special name **-** means standard input or output, depending on the
position. In this case, the action has to be specified explicitly, and the
only supported image formats are FLIF and PAM/PNM. For example,
**flif -e - -** encodes a PPM file from standard input to a FLIF file
written to standard output; **flif -e input.ppm - | flif -d - output.png**
is a very slow way to convert a PPM file to a PNG file.

**gif2flif** converts an animated GIF to an animated FLIF file. It is a
wrapper around **flif** and ImageMagick's **convert**(1), which extracts
the frames and their delays. **apng2flif** does the same for an animated
PNG (APNG) file, using **apngdis**(1). If *output.flif* is omitted, the
output file is named after the input file. Extra *flif-options* are passed
to **flif**. Both scripts write their temporary frames in the current
directory.

The FLIF format is no longer developed: upstream considers it obsoleted by
JPEG XL (see **cjxl**(1) and **djxl**(1) in the *libjxl-tools* package),
and **flif** prints a notice saying so.

## OPTIONS

### General options

**-h**, **\--help**
:   Display help and quit. Use in combination with **-v** for help on
    advanced features (**-hvv** shows all the options).

**-v**, **\--verbose**
:   Increase verbosity. By default, **flif** is silent (unless there is a
    problem). Adding one or more **-v** produces more output. Verbose
    output normally goes to standard output; error messages go to standard
    error. If the output file is **-** (standard output), then all messages
    go to standard error.

**-V**, **\--version**
:   Increase verbosity by three levels at once, which also displays the
    version banner and copyright notice.

**-o**, **\--overwrite**
:   By default, **flif** does not overwrite existing files. Use this option
    to force it to overwrite the output file.

**-c**, **\--no-crc**
:   FLIF files can optionally contain a CRC to verify the integrity of the
    image data. The default is to check the CRC when decoding, and to
    include a CRC when encoding (unless the image is tiny). With this
    option, the CRC is not checked when decoding, and not included when
    encoding.

**-p**, **\--no-color-profile**
:   FLIF files can optionally include an ICC color profile. When converting
    to or from PNG, the color profile is copied (if there is any). This
    option forces the encoder or decoder to strip the color profile.

**-m**, **\--no-metadata**
:   FLIF files can optionally include metadata (Exif and/or XMP). This
    option forces the encoder or decoder to strip metadata.

**-k**, **\--keep-palette**
:   By default, FLIF reads and writes PNG files as RGB(A) images,
    converting internal palette representations if needed.

    When encoding, this option preserves the palette of a PNG8 image. This
    can be useful if the existing palette order happens to be particularly
    good. Without this option, the encoder would probably still use a
    palette transformation, but probably with a different order.

    When decoding to PNG, this option produces a palette PNG8 image if the
    input FLIF file uses a palette internally (and if that palette is
    compatible with the PNG format: at most 256 colors, and either RGB or
    RGBA but not an RGB palette plus an independent alpha channel).

    In both cases, this option avoids the conversion to or from RGBA, so it
    can be somewhat faster and uses significantly less memory.

### Actions

**-d**, **\--decode**
:   Decode a FLIF file.

**-e**, **\--encode**
:   Encode one or more images to a FLIF file.

**-t**, **\--transcode**
:   Transcode a FLIF file to another FLIF file, for example with different
    encoder settings. Decode and encode options can be combined.

**-i**, **\--identify**
:   Do not fully decode the input FLIF file, just decode its header and
    output some metadata like dimensions and color depth. Several input
    files can be given when this option is used.

### Decode options

To decode a FLIF image, the output file name must have one of the
following extensions:

*.png*
:   Portable Network Graphics (PNG).

*.pnm*
:   Portable anymap (PNM). If the FLIF image has transparency (alpha
    channel), it is discarded. A grayscale image produces a PGM (P5);
    otherwise a PPM (P6) is produced.

*.pam*
:   Portable arbitrary map (PAM). If the FLIF image has an alpha channel, a
    PAM (P7) is produced; otherwise a PPM (P6) or PGM (P5) is produced.

*.rggb*
:   A non-standard format used to represent raw camera images with RGGB
    data (raw Bayer CFA sensor data). It is actually a PGM image as
    produced by **dcraw -E -4**.

*.icc*, *.exif*, *.xmp*
:   Save just the ICC color profile, the Exif metadata or the XMP
    metadata, if there is any.

Alternatively, the special output file name **null:** can be used if the
decoded output does not need to be saved. This can be useful to verify the
integrity of a FLIF image, or to benchmark the decoding time.

**-q**, **\--quality**=*PERCENT*
:   FLIF is a lossless format, but it allows a "lossy decoding" (progressive
    loading), where only the beginning of the file is read, as with a
    partially downloaded FLIF image. The default is **-q100** (lossless
    decoding). The percentage corresponds to the minimal proportion of
    subpixels that has to be decoded.

    This option is most effective for interlaced FLIF files. On
    non-interlaced files, the percentage corresponds to the proportion of
    color channels to decode: on RGB images (with the default YCoCg color
    transform), **-q33** or lower produces a more or less grayscale image
    (only Y), values between 34 and 66 produce a color image with only the
    orange-blue chroma channel (Y and Co), and values above 67 correspond
    to a lossless decoding (Y, Co and Cg).

**-s**, **\--scale**=*FACTOR*
:   Decode only a scaled-down version of the image. For an input image of
    *width* x *height* pixels, the output image is *width*/*FACTOR* x
    *height*/*FACTOR* pixels. Only powers of two (1, 2, 4, 8, 16, 32...) are
    allowed; the default is **-s1**. The scaled-down image is lossy in two
    ways: all subpixels are subsampled, not averaged (which may result in
    aliasing artifacts), and only the alpha and luma channels are decoded
    at the full scaled-down resolution, the chroma channels being
    subsampled further. This option is only effective for interlaced FLIF
    files.

**-r**, **\--resize**=*WIDTH*[**x***HEIGHT*]
:   Automatically pick a scale-down factor such that the decoded image fits
    in a rectangle of *WIDTH* by *HEIGHT* pixels. The actual output can be
    significantly smaller: the aspect ratio is respected, and only
    power-of-two factors are used. If *HEIGHT* is omitted, it is assumed to
    be equal to *WIDTH*. To obtain a high-quality image that fits a given
    rectangle exactly, pick a **\--resize** dimension at least twice as large
    as the target, and scale it down with another tool. This option is only
    effective for interlaced FLIF files.

**-f**, **\--fit**=*WIDTH***x***HEIGHT*
:   Decode at a scale-down factor chosen for a rectangle about twice as
    large as *WIDTH* by *HEIGHT* (as **-r** would), then downsample the
    result to exactly *WIDTH* by *HEIGHT* pixels.

**-b**, **\--breakpoints**
:   Report the breakpoints (truncation offsets) of an interlaced FLIF file
    for truncations at scales 1:8, 1:4 and 1:2. This option implies
    **-d**. If only the input file is given, nothing is written.

### Encode options

To encode an image to FLIF, the input file(s) can be in any of the formats
supported by the decoder: PNG, PAM or PNM. Transcoding from FLIF to FLIF is
also possible, which can be useful with non-default encoder settings.

If the input file contains Exif/XMP metadata or an ICC color profile, it is
also included in the output FLIF file, unless **-m** (metadata) and/or
**-p** (color profile) is specified. Metadata can also be added explicitly
by giving input files with the extension *.exif*, *.xmp* and/or *.icc*.

All the encode options are optional; the defaults are supposed to be fine.
If progressive decoding is not useful in your case, **-N** might be a good
idea, but other than that, the default settings are recommended, since all
these options can easily lead to worse compression.

**-E**, **\--effort**=*EFFORT*
:   How much effort to spend on compression, on a scale from 0 (nearly no
    effort) to 100 (a lot of effort). The default is **-E60**. Interesting
    values to try are 0, 5, 10, 20, 30, 60, 80 and 100. Higher values always
    take more time, but do not always produce smaller files; the size
    difference between **-E10** and **-E100** is typically small. This
    option is no substitute for brute-force optimization: even at
    **-E100**, only one encoding is performed.

**-I**, **\--interlace**
:   Force the resulting image to be interlaced (progressive). This is the
    default, except for very small images (less than 10,000 pixels).

**-N**, **\--no-interlace**
:   Force the resulting image to be non-interlaced (scanlines).
    Non-interlaced files tend to be slightly smaller for most image types,
    but they cannot be decoded progressively.

**-Q**, **\--lossy**=*QUALITY*
:   Modify the image before encoding it, so that it compresses better.
    *QUALITY* is the desired quality: 100 is lossless (the default) and 0 is
    very lossy. Negative values are allowed for even more loss.

**-U**, **\--adaptive**
:   Adaptive lossy encoding, used with **-Q**. The second input image is a
    saliency map: a grayscale image of the same dimensions as the input
    image, where black means lossy (maximum loss depends on **-Q**), white
    means lossless, and intermediate values are intermediate levels of
    loss. For example: **flif -Q50 -U input.png saliency-map.png
    output.flif**.

**-K**, **\--keep-invisible-rgb**
:   By default, fully transparent pixels have undefined RGB values in a FLIF
    image. With this option, the RGB values hidden behind A=0 are stored.
    In rare cases this leads to better compression.

### Advanced encode options

These options tune encoder parameters manually, to try to get slightly
better compression.

**-P**, **\--max-palette-size**=*NB_COLORS*
:   By default, **flif** uses a color palette if the image has less than 512
    distinct colors; this option changes the threshold. **-P0** disables the
    palette. If *NB_COLORS* is negative, the palette is not sorted and the
    colors are added in the order in which they appear; the maximum size is
    then the absolute value of *NB_COLORS*. A palette larger than 512 means
    that simple (8-bit only) FLIF decoders cannot decode the file.

**-A**, **\--force-color-buckets**
:   Force the Color_Buckets transform, unless the image is grayscale or uses
    a palette (to use color buckets instead of a palette, use **-AP0**).

**-B**, **\--no-color-buckets**
:   Disable the Color_Buckets transform.

**-C**, **\--no-channel-compact**
:   Disable the Channel_Compact transform, which reduces the domain of each
    channel to eliminate unused values.

**-Y**, **\--no-ycocg**
:   Disable the YCoCg color transform; the fallback is G(R-G)(B-G).

**-W**, **\--no-subtract-green**
:   Disable both the YCoCg and the green subtraction transforms (GRB).

**-G**, **\--guess**=*METHOD*[*METHOD*]...
:   Pixel predictor used by interlaced FLIF, for each plane (Y, Co, Cg,
    Alpha, Lookback). **0** uses the average of top and bottom (or left and
    right), **1** the median of the gradients and the **0** guess, **2** the
    median of the neighbors, **?** picks one of these with a heuristic (the
    default), and **X** uses different predictors for each plane and zoom
    level (usually a bad idea). Unspecified planes use the Y predictor. For
    example, **-G0?2** uses predictor 0 for Y, an automatic choice for Co,
    predictor 2 for Cg and predictor 0 for alpha. For photographs, **-G0**
    tends to be better; for line art, **-G1** or **-G2**.

**-H**, **\--invisible-guess**=*METHOD*
:   Predictor (0, 1 or 2, as for **-G**) used to define the RGB values of
    invisible (A=0) pixels in interlaced FLIF files with an alpha channel,
    when **-K** is not used. The default is **-H2**.

**-J**, **\--chroma-subsample**
:   Truncate the chroma channels to obtain a chroma subsampling similar to
    JPEG 4:2:0. This is lossy.

**-R**, **\--maniac-repeats**=*NB_ITERATIONS*
:   Number of MANIAC tree learning iterations (0 to 20; default **-R2**).
    **-R3** to **-R5** usually produce slightly smaller files at the cost
    of a longer encoding time; **-R0** encodes fast without MANIAC trees.

**-T**, **\--maniac-threshold**=*BITS*
:   MANIAC tree growth split threshold, in bits saved (default **-T40**).
    Lower values grow larger trees, higher values smaller ones.

**-D**, **\--maniac-divisor**=*DIV*
:   Divisor applied to the inner node counters after learning (default
    **-D30**).

**-M**, **\--maniac-min-size**=*SIZE*
:   Post-pruning threshold of the MANIAC trees (default **-M50**).

**-X**, **\--chance-cutoff**=*CUTOFF*
:   Minimum chance of the entropy coder, as *CUTOFF*/4096 (1 to 128;
    default **-X2**). Try **-X1** for very predictable images, or a higher
    value like **-X20** for noisy images.

**-Z**, **\--chance-alpha**=*ALPHA*
:   Chance decay factor, which controls how fast chances adapt (2 to 128;
    default **-Z19**).

### Animation options

If several input files are given, an animated FLIF file is produced, where
each input image is one frame. All input images must have exactly the same
dimensions, number of channels and color depth. Input files can be listed,
given as shell patterns (*frame\*.png*) or with a **printf**(3)-style
pattern.

When decoding an animation, the output files are named *name***-000***.ext*,
*name***-001***.ext*, and so on. A **printf**(3)-style output name can be
given instead, for example *frame***%02X***.png*.

**-F**, **\--frame-delay**=*DELAY*[,*DELAY*]...
:   Time between two frames, in milliseconds (default **-F100**, 10 frames
    per second). If several delays are given, each one is the duration of
    one frame; the last one is repeated for the remaining frames.

**-L**, **\--max-frame-lookback**=*NB_FRAMES*
:   Maximum number of previous frames that the Frame_Lookback transform can
    reuse pixels from (default **-L1**). **-L0** disables it.

**-S**, **\--no-frame-shape**
:   Disable the Frame_Shape transform.

## EXIT STATUS

**0**
:   Success, or help displayed.

**1**
:   Invalid option value, missing output file or unsupported file name.

**2**
:   The image could not be read, encoded or written.

**3**
:   The FLIF file could not be decoded.

**4**
:   An output frame already exists and **-o** was not given.

## EXAMPLES

**flif picture.png picture.flif**
:   Encode the PNG file *picture.png* to *picture.flif*.

**flif picture.ppm profile.icc picture.flif**
:   Encode *picture.ppm* with the ICC color profile *profile.icc*.

**flif frame-\*.png -F40 -L10 animation.flif**
:   Encode a sequence of PNG files to an animation at 25 frames per second,
    with a frame lookback of 10 frames.

**flif -q50 animation.flif decoded_frame.pam**
:   Decode an animation at quality 50% to *decoded_frame-000.pam*,
    *decoded_frame-001.pam*, and so on.

**flif -i picture.flif**
:   Show the dimensions and color depth of *picture.flif*.

**gif2flif animation.gif**
:   Convert *animation.gif* to *animation.flif*.

## BUGS

FLIF is no longer developed upstream. Bugs can still be reported at
<https://github.com/FLIF-hub/FLIF/issues>.

## SEE ALSO

**viewflif**(1), **convert**(1), **apngdis**(1), **cjxl**(1), **djxl**(1),
**png**(5), **pnm**(5), **pam**(5), **dcraw**(1)

<https://flif.info/>

## AUTHORS

**flif** was written by Jon Sneyers and Pieter Wuille, with contributions
from many others.

The original manual page was written by Jon Sneyers. This version was
written by Claude Opus 5.5 <noreply@anthropic.com> for the Debian package,
from the original page and the program source, and reviewed by Nicolas
HOUDELOT <nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2010-2021 Jon Sneyers and Pieter Wuille.

The **flif** tool is free software: you can redistribute it and/or modify
it under the terms of the GNU Lesser General Public License as published
by the Free Software Foundation, either version 3 of the License, or (at
your option) any later version.
