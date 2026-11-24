% shader_minifier(1) Version 1.6.1 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Laurent Le Brun
% 2026-11-24

## NAME

**shader_minifier** - minify and obfuscate GLSL or HLSL shader code

## SYNOPSIS

**shader_minifier** [*options*] *file*...

**shader_minifier** **--help**|**--version**

**mono /usr/bin/shader_minifier.exe** [*options*] *file*...

## DESCRIPTION

**shader_minifier** reduces the size of GLSL and HLSL shaders without
changing their behaviour. It was written for the demoscene, to fit the
shaders of 4k and 64k intros, but it also suits WebGL, games and other
applications.

It strips spaces, comments and useless parentheses, inlines functions,
variables and constants, simplifies constant expressions, groups
declarations and renames identifiers. When several files are given, they are
minified together and the external names (uniforms, inputs, outputs) are
renamed consistently across all of them.

By default, the result is written to *shader_code.h* as a C header that
defines one variable per shader, and **#define** lines that give the new name
of each external value. A file name of **-** reads a shader from the standard
input.

Parts of a shader can be protected from the minifier with the **//[** and
**//]** comments: the code between them is copied as is, except for the
spaces.

*/usr/bin/shader_minifier.exe* is a link to the .NET assembly itself, kept
under its upstream name for existing build scripts. Run it with **mono**, or
directly when binfmt_misc support for CLI programs is active.

## OPTIONS

**-o**, **--output** *file*
:   Set the output file name (default: *shader_code.h*). Use **-** to write
    to the standard output.

**--format** *format*
:   Choose the output format:
    **text** (only the shader code),
    **indented** (the code, indented to be readable),
    **c-variables** (C header with one variable per shader, the default),
    **c-array** (C header meant to be included inside an array initializer),
    **js** (one JavaScript variable per shader),
    **nasm** (NASM data),
    **rust** (Rust constants) or
    **json**.

**--hlsl**
:   Read HLSL code (default is GLSL).

**--field-names** *set*
:   Choose the names of the vector fields in the output: **rgba**, **xyzw**
    (default) or **stpq**. Another value can give a better compression ratio.

**--preserve-externals**
:   Do not rename external values (for example, uniforms).

**--preserve-all-globals**
:   Do not rename functions and global variables. Implies
    **--preserve-externals**.

**--no-renaming**
:   Do not rename anything.

**--no-renaming-list** *names*
:   Comma-separated list of functions to preserve, in addition to **main**
    and **mainImage**, which are always preserved.

**--no-overloading**
:   When renaming functions, do not introduce new overloads.

**--no-inlining**
:   Do not automatically inline variables and functions.

**--aggressive-inlining**
:   Aggressively inline constants. This can reduce the output size thanks to
    a better constant folding. It can also increase it, because of the
    repeated constants, but this redundancy often makes the compressed output
    smaller. Does nothing with **--no-inlining**.

**--no-sequence**
:   Do not use the comma operator trick.

**--no-remove-unused**
:   Do not remove unused code.

**--move-declarations**
:   Move declarations to group them.

**--preprocess**
:   Evaluate the preprocessor directives and expand the macros: **#define**
    and **#undef**, function-like macros, and the conditions (**#if**,
    **#ifdef**, **#ifndef**, **#elif**, **#else**). Dead code is removed.
    Macros starting with **GL_** or **\_\_** are left to the shader compiler.
    The operators **#** and **##** and variadic macros are not supported.

**-D** *name*[**=***value*]
:   With **--preprocess**, define a macro (for example **-D DEBUG=0** or
    **-D FAST**, which means **FAST=1**). Can be given several times.

**--preprocess-no-expand** *names*
:   With **--preprocess**, comma-separated list of macros to keep in the
    output instead of expanding them. Their value is still used to evaluate
    the conditions.

**--export-kkp-symbol-maps**
:   Write kkpView symbol maps next to each input file, with the *.sym*
    extension.

**--readable-output** *file*
:   Also write the code before renaming, in indented format, to *file* (the
    same output as **--no-renaming --format indented**).

**-v**, **--verbose**
:   Display additional information.

**--debug**
:   Display even more information, such as each transformation applied.

**--version**
:   Display the version and exit.

**--help**
:   Display the list of options and exit.

## ENVIRONMENT

**MINIFIER_DEBUG**
:   When set to **yes**, has the same effect as **--debug**.

## EXIT STATUS

**0** on success, **1** on a parse error, a usage error or an I/O error.

## EXAMPLES

Minify the shader of a 4k intro into a C header:

    shader_minifier -o shader_code.h fragment.glsl

Minify all the shaders of a 64k intro into an array:

    shader_minifier --format c-array -o shaders.h *.frag

Get a drop-in replacement of a shader, keeping the uniform names:

    shader_minifier --format text --preserve-externals -o file_opt.glsl file.glsl

## FILES

*/usr/share/doc/shader-minifier/README.md.gz*
:   Upstream documentation, with tips for 4k and 64k intros.

*/usr/share/doc/shader-minifier/TRANSFORMATIONS.md.gz*
:   List of the transformations applied to the code.

## BUGS

Some transformations are not completely safe and may break a shader in corner
cases. Check the output, and report bugs at
<https://github.com/laurentlb/Shader_Minifier/issues>.

## SEE ALSO

<https://github.com/laurentlb/Shader_Minifier>,
<https://ctrl-alt-test.fr/minifier/> (online version)

## AUTHORS

Shader Minifier was written by Laurent Le Brun.

This manual page was written by Claude Opus 5.5 <noreply@anthropic.com>
for the Debian package, and reviewed by Nicolas HOUDELOT
<nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2013-2026 Laurent Le Brun. Distributed under the Apache
License, version 2.0. The program also contains Argu, FParsec and FSharp.Core;
see */usr/share/doc/shader-minifier/copyright*.
