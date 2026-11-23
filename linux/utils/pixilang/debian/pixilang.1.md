% pixilang(1) Version 3.8.6f | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alexander Zolotov (NightRadio),Mik Razuvaev (Goglus)
% 2026-11-23

# NAME

**pixilang** - pixel-oriented programming language interpreter

# SYNOPSIS

**pixilang** [*options*] [*filename* [*arg* ...]]

**pixilang** **clearall**

**pixilang** **-?** | **\-\-help**

# DESCRIPTION

**Pixilang** is a pixel-oriented programming language for small graphics
and sound applications, created by Alexander Zolotov (NightRadio) and Mik
Razuvaev (Goglus) for non-programmers, demo makers and artists.

*filename* is a Pixilang source file (UTF-8 text, usually with the
*.pixi* or *.txt* extension) or a bytecode file (*.pixicode*). The
program is compiled and run in a window. The arguments that follow
*filename* are not read by **pixilang**: they are given to the Pixilang
program.

Without *filename*, **pixilang** opens a file browser to choose the
program to run. The same window gives access to the preferences
(audio driver, screen, scale...) and to the bytecode compiler.

Example programs and the *.pixi* libraries they include are provided by
the **pixilang-examples** package, in */usr/share/pixilang/*.

# OPTIONS

The options must come before *filename*.

**-?**, **\-\-help**
:   Show a short help and exit. This option is only recognised as the
    first argument.

**clearall**
:   Remove all the settings and support files (preferences, list of
    recent files, saved states) of Pixilang, then exit.

**-ncl**
:   Disable logging to the console.

**-nfl**
:   Disable logging to the log file.

**-cfg** *config*
:   Apply additional configuration options, in the format
    *"OPTION1=VALUE|OPTION2=VALUE|..."*. The option names are the ones of
    the configuration file (see **FILES**). Example:
    **pixilang -cfg "width=1280|height=720" demo.pixi**

**-c**
:   Compile *filename* and save the bytecode in *filename*.pixicode
    instead of running it.

**-i** *dir*
:   Add *dir* to the search path for files included with the
    **include** directive. This option can be given several times.

**-id** *number*
:   Set the identifier of this instance of the engine (0 to 255, default
    0). It selects the files used to save the state of the program, so
    that several instances can run at the same time.

# FILES

*$XDG_CONFIG_HOME/Pixilang/pixilang_config.ini*
:   User configuration file (by default *~/.config/Pixilang/*). A file
    named *pixilang_config.ini* in the current directory is read first. A
    commented example, describing all the options (audio driver and
    device, sample rate, buffer size, window size, full screen,
    **pixi_idir** include directories...), is installed as
    */usr/share/doc/pixilang/examples/pixilang_config.ini*.

*$XDG_CONFIG_HOME/Pixilang/*
:   Settings and support files of the interface, removed by
    **pixilang clearall**.

*/tmp/pixilang_log.txt*
:   Log file, disabled by **-nfl**.

*/usr/share/pixilang/examples/*, */usr/share/pixilang/lib/*
:   Example programs and libraries (package **pixilang-examples**). Copy
    them to a writable directory before running the examples that save
    files.

# ENVIRONMENT

**XDG_CONFIG_HOME**
:   Base directory of the configuration folder. *~/.config* is used when
    it is unset or empty.

# BUGS

The examples of the *native_library* folder need a native library: the
prebuilt libraries of the upstream archive are not installed, rebuild
*library.so* with the provided *Makefile*.

Report bugs of the Debian package to the maintainer, and upstream bugs
to <https://warmplace.ru/forum/>.

# SEE ALSO

**ffmpeg**(1)

Online manual: <https://warmplace.ru/soft/pixilang/manual.php>

# AUTHORS

Pixilang was written by Alexander Zolotov (NightRadio) and Mik Razuvaev
(Goglus), <https://warmplace.ru/>.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

# COPYRIGHT

Pixilang is distributed under the MIT license. The example programs and
libraries are in the public domain, unless another license is given
inside the file.
