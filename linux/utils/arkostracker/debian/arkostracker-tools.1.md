% arkostracker-tools(1) Version 3.7 | User Commands
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Julien Névo
% 2026-11-21

# NAME

arkostracker-tools, SongToAkg, SongToAkm, SongToAky, SongToEvents, SongToFap,
SongToRaw, SongToRawLinear, SongToSamples, SongToSoundEffects, SongToVgm,
SongToWav, SongToYm, Z80Profiler - command-line tools of Arkos Tracker

# SYNOPSIS

**SongToAkg** [*options*] *input-song* *output-file*

**SongToAkm** [*options*] *input-song* *output-file*

**SongToAky** [*options*] *input-song* *output-file*

**SongToEvents** [*options*] *input-song* *output-file*

**SongToFap** [*options*] *input-song* *output-file*

**SongToRaw** [*options*] *input-song* *output-file*

**SongToRawLinear** [*options*] *input-song* *output-file*

**SongToSamples** [*options*] *input-song* *output-file*

**SongToSoundEffects** [*options*] *input-song* *output-file*

**SongToVgm** [*options*] *input-song* *output-file*

**SongToWav** [*options*] *input-song* *output-file*

**SongToYm** [*options*] *input-song* *output-file*

**Z80Profiler** [*options*] *input-binary* [*output-report*]

# DESCRIPTION

These tools export, without the graphical interface, the songs of
**ArkosTracker3**(1). The input song can be in any format the tracker can
load or import (*.aks*, Arkos Tracker 1 and 2, STarKos, SoundTrakker 128,
Chip'n'Sfx, Vortex Tracker II, WYZ Tracker, Furnace, MOD, MIDI...).

**SongToAkg**
:   Exports to AKG ("generic" player: all the features, several subsongs).

**SongToAkm**
:   Exports to AKM ("minimalist" player: small size, fewer features).

**SongToAky**
:   Exports to AKY (fast player made of register streams).

**SongToEvents**
:   Exports the events (event tracks and/or digidrums) of a subsong.

**SongToFap**
:   Exports to FAP (Fast AY Player, by Hicks and Gozeur).

**SongToRaw**
:   Exports the song to a raw format, documented in
    */usr/share/doc/arkostracker-tools/export/RAW.md*.

**SongToRawLinear**
:   Exports the PSG registers and/or the samples, frame by frame.

**SongToSamples**
:   Exports the samples used by the song.

**SongToSoundEffects**
:   Exports the instruments of the song as sound effects (AKX).

**SongToVgm**
:   Exports to VGM.

**SongToWav**
:   Renders the song to a WAV file.

**SongToYm**
:   Exports to YM (YM6 by default, or YM3).

**Z80Profiler**
:   Runs a Z80 binary (typically a player) and tells how many cycles
    (NOPs) its init and exec code take.

Each tool displays its usage when it is run without arguments, or with
**-h** or **\-\-help** as only argument. Short options start with one dash
and may have several letters (**-esf**), long options start with two dashes.
Numbers can be given in hexadecimal (**0xa000**).

# COMMON OPTIONS

**-s**, **\-\-subsong** *number*
:   The subsong to export, from 1 (default). For SongToAky, SongToEvents,
    SongToFap, SongToRaw, SongToVgm, SongToWav and SongToYm.

**-s**, **\-\-subsongs** *list*
:   The subsongs to export, comma separated (for example **1,3,5**). All the
    subsongs are exported by default. For SongToAkg and SongToAkm.

**-esf**, **\-\-exportSeveralFiles**
:   Encodes each subsong in its own file. For SongToAkg and SongToAkm.

**\-\-forcedPsgFrequency** *frequency*
:   Forces the output PSG frequency, in Hz (1000000 for the CPC for
    example), or the machine among **cpc**, **pcw**, **spectrum**,
    **specNext**, **pentagon**, **msx**, **svi**, **st**, **xe**, **xl**,
    **apple2**, **oric** and **vectrex**. For SongToFap and SongToYm.

## Source and binary export

For SongToAkg, SongToAkm, SongToAky, SongToEvents, SongToFap, SongToRaw,
SongToRawLinear, SongToSamples and SongToSoundEffects.

**-bin**, **\-\-exportAsBinary**
:   Exports as a binary file instead of a source file (default). Not
    available in SongToFap.

**-adr**, **\-\-encodingAddress** *address*
:   Encodes the file to this address. Mandatory when exporting as binary.
    Not available in SongToFap.

**\-\-labelPrefix** *prefix*
:   Prefix added to all the labels of the generated source.

**\-\-exportPlayerConfig**
:   Also exports a player configuration source file. For SongToAkg,
    SongToAkm, SongToAky and SongToRaw.

**\-\-sourceProfile** *profile*
:   Source profile used to generate the sources: **z80** (default),
    **68000**, **6502acme** or **6502mads**. **z80** must be used for a
    binary export.

**\-\-customSourceProfileFile** *file*
:   Source profile file to use, exported from the tracker
    (File > Setup > Source Profile > Export).

## Sample export

For SongToAkg, SongToRaw and SongToSamples.

**-smd**, **\-\-sampleExportDisabled**
:   Does not export the samples. SongToAkg only.

**-seu**, **\-\-sampleExportUnused**
:   Also exports the unused samples. SongToSamples only.

**-sdg**, **\-\-sampleDontGenerateIndexTable**
:   Does not generate the index table. SongToSamples only.

**-sma**, **\-\-sampleExportAmplitude** *amplitude*
:   Amplitude of each value of the samples, from 2 to 256 (default).

**-smo**, **\-\-sampleExportOffset** *offset*
:   Offset added to the samples, from 0 to 255.

**-smpl**, **\-\-sampleExportPaddingLength** *length*
:   Padding added at the end of every sample, from 0 to 32768.

**-smfo**, **\-\-sampleExportFadeOutLength** *length*
:   Fades out the last bytes of the non-looping samples.

**-smmin**, **\-\-sampleExportPaddingAndFadeToMinValue**
:   The padding and the fade-out target 0 instead of the middle value.

**-smonly**, **\-\-sampleExportOnlyUsedLength**
:   Exports only the used length of the samples.

# OTHER OPTIONS

## SongToAkm

**-twe**, **\-\-treatWarningAsError**
:   Considers all the warnings as errors.

## SongToEvents

**-et**, **\-\-eventType** *type*
:   Type of events to export: **all** (default), **sample** or **event**.

## SongToRaw

**\-\-dontEncodeSongSubsongMetadata**, **\-\-dontEncodeReferenceTables**,
**\-\-dontEncodeSpeedTracks**, **\-\-dontEncodeEventTracks**,
**\-\-dontEncodeInstruments**, **\-\-dontEncodeArpeggios**,
**\-\-dontEncodePitches**, **\-\-dontEncodeEffects**
:   Does not encode the song and subsong metadata, the reference tables,
    the speed tracks, the event tracks, the instruments, the arpeggios,
    the pitches or the effects.

**\-\-dontEncodeEmptyLinesAsRLE**
:   Does not encode the empty lines in RLE format.

**\-\-dontEncodetranspositionsInLinker**, **\-\-dontEncodeHeightsInLinker**
:   Does not encode the transpositions or the heights in the linker.

## SongToRawLinear

**-et**, **\-\-exportType** *type*
:   What to export: **all** (default), **psgOnly** or **samplesOnly**.

## SongToVgm

**-n**, **\-\-noCompression**
:   Does not compress the VGM file. Should not be usually used.

## SongToWav

**-f**, **\-\-frequency** *frequency*
:   Output frequency, in Hz. 44100 by default.

**-l**, **\-\-loopcount** *count*
:   Number of additional loops. 0 by default.

**-i**
:   Exports each channel in its own file.

**-m**, **\-\-mix** *mix*
:   How to mix the channels: **flat** (default), **cpc** (100, 91, 100) or
    **custom:**_left_**,**_center_**,**_right_ (volumes in percent, from 0
    to 100).

**-x**, **\-\-stereoseparation** *separation*
:   Stereo separation, from 0 (mono) to 100 (full stereo, default).

## SongToYm

**-p**, **\-\-psg** *number*
:   The PSG to export, from 1 (default).

**-n**, **\-\-non-interleaved**
:   Non-interleaved export, for specific needs only. Interleaved is the
    default (best for YM6, required by YM3).

**-y**, **\-\-ym3**
:   Exports to YM3 instead of YM6. Does not support **-n**.

## Z80Profiler

*input-binary*
:   Z80 binary file to load. An AMSDOS header is skipped.

*output-report*
:   If present, CSV report to generate.

**-l**, **\-\-loadAddress** *address*
:   Where to load the binary in memory. 0x4000 by default.

**-i**, **\-\-initOffsetAddress** *offset*
:   Offset of the init code from the load address. 0 by default.

**-x**, **\-\-execOffsetAddress** *offset*
:   Offset of the exec code from the load address. 3 by default if the
    init code is used, 0 otherwise.

**-s**, **\-\-stopAddress** *address*
:   Address to jump to when the init or exec code has finished. 0xffff by
    default.

**\-\-spAddress** *address*
:   Value of the stack pointer (SP) before the init and each exec. 0xffff
    by default.

**-n**, **\-\-maximumNops** *count*
:   Maximum duration of the init or exec code, as a security. 9999999 by
    default.

**-c**, **\-\-execCalls** *count*
:   How many times the exec code is called. 10000 by default.

**-a**, **\-\-initValueInA** *value*
:   Value passed to the init code in the A register (a subsong for
    example). 0 by default.

**-o**, **\-\-execOverheadNops** *count*
:   Removes this number of NOPs from the count of each exec frame. 0 by
    default.

**-r**, **\-\-removeC9FB**
:   Does not write 0xC9FB (di : ret) at 0x38.

# EXIT STATUS

0 if the export succeeds, another value otherwise.

# FILES

*/usr/share/arkostracker/hardware/*
:   Sources of the players of the exported formats (arkostracker-data
    package).

*/usr/share/doc/arkostracker-tools/export/*
:   Documentation of the export formats.

# BUGS

The usage of SongToWav also lists **-b** and **-c**, and the usage of
SongToVgm **-p**, but these options are not implemented.

# SEE ALSO

**ArkosTracker3**(1)

# AUTHORS

Arkos Tracker and its tools are written by Julien Névo (Targhan/Arkos).
This manual page was written for the Debian package.

# COPYRIGHT

Arkos Tracker is released under the MIT license.
