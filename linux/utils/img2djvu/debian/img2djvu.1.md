% img2djvu(1) Version 20191007 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alexey Shipunov
% 2026-11-22

# NAME

**img2djvu** - single-pass DjVu encoder for a folder of images

# SYNOPSIS

**img2djvu** [*options*] *folder*

**img2djvu** **-h**|**\--help**

**img2djvu** **-V**

# DESCRIPTION

**img2djvu** converts every image of *folder* into a DjVu page and bundles
the pages into one document, *folder*.djvu, written in the current
directory. *folder* must be a relative path; subfolders and files that are
not images are skipped. Pages are sorted by file name.

Each page is first converted to PNM (with **tifftopnm**(1) for TIFF files
when it is installed, otherwise with ImageMagick **convert**(1)), then
encoded according to its content:

- black and white pages with **cjb2**(1), or **minidjvu**(1) with option **-m**;
- pages with fewer colours than the **-t** threshold with **cpaldjvu**(1);
- other colour pages with **c44**(1), or with layer separation and forced
  segmentation with option **-l**.

Progress is shown for every file: a dot (**.**) for a skipped file, and
angle brackets around the page type for an image: **B** (cjb2) or **M**
(minidjvu) for black and white, **C** (c44), **F** (cpaldjvu) or **L**
(layer separation) for colour. The number of brackets shows the
aggressivity.

# OPTIONS

**-a** *0*|*1*|*2*
:   Aggressivity of the encoders: 0 is not aggressive, 1 is aggressive
    (cleaning), 2 is very aggressive (lossy). Check the result carefully
    with 2: artifacts can appear. Default: 0.

**-c** *0*|*1*
:   Directory for the temporary files: 0 for */tmp*, 1 for the current
    directory. Default: 0.

**-d** *dpi*
:   Resolution of the pages, in dots per inch. All images should have the
    same resolution. Default: 300.

**-e** *engine*
:   OCR engine used by **ocrodjvu**(1), for example *cuneiform* or
    *tesseract*. OCR is only done when both **-e** and **-r** are given.
    Default: empty (no OCR).

**-j** *jobs*
:   Number of parallel OCR jobs. Default: 1.

**-l** *factor*
:   If not 0, colour pages go through layer separation and forced
    segmentation: pure black becomes the text layer, the other colours
    become a background downsampled by *factor* (an integer from 1 to 12;
    2, 3 or 4 are the best choices). Meant for Scan Tailor mixed mode
    output. Default: 0.

**-m** *pages*
:   If not 0, encode black and white pages with **minidjvu**(1), with a
    shared dictionary for *pages* pages, instead of **cjb2**(1). File and
    directory names must not contain spaces. Default: 0.

**-p** *"options"*
:   ImageMagick options used to process the colour layer with **-l**.
    An empty string disables the processing. Default: *"-contrast -blur 0x1"*.

**-r** *language*
:   OCR language passed to **ocrodjvu**(1), for example *rus* or *eng*.
    Default: empty (no OCR).

**-t** *colours*
:   If not 0, colour pages with fewer than *colours* colours are encoded
    with **cpaldjvu**(1). 0 skips the colour count (much faster) and sends
    every colour page to **c44**(1). Default: 129.

**-v** *0*|*1*
:   If not 0, **minidjvu**(1) is verbose. Default: 0.

**-h**, **\--help**
:   Print a usage message and exit.

**-V**
:   Print the version and exit.

# EXIT STATUS

**0** on success, **1** for a usage error or a missing program, **2** when
the encoding failed (the temporary directory is then kept and its name is
printed).

# EXAMPLES

**img2djvu -d 600 out**
:   Create *out.djvu* from the images of *out/* at 600 dpi.

**img2djvu -a 2 -m 20 out**
:   Very compact output with minidjvu dictionaries of 20 pages.

**img2djvu -l 1 -r rus -e cuneiform -j 2 -a 1 out**
:   Layer separation, then two OCR jobs with Cuneiform in Russian.

# NOTES

Absolute folder names are not allowed. File names set the page order:
rename the files sequentially and use only *[0-9a-z_-]* in names.
Option **-l** is only recommended for pages produced by Scan Tailor.

# BUGS

OCR needs **ocrodjvu**, which is no longer packaged by Debian or Ubuntu.
Report upstream bugs at <https://github.com/ashipunov/img2djvu/issues>.

# SEE ALSO

**cjb2**(1), **c44**(1), **cpaldjvu**(1), **djvm**(1), **djvumake**(1),
**minidjvu**(1), **tifftopnm**(1), **convert**(1), **ocrodjvu**(1)

/usr/share/doc/img2djvu/README

# AUTHORS

img2djvu was written by Alexey Shipunov, with contributions from members of
forum.ru-board.com.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

img2djvu is in the public domain.
