% arkostracker-tools(1) Version 3.7 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Julien Névo
% 2026-11-21

# NOM

arkostracker-tools, SongToAkg, SongToAkm, SongToAky, SongToEvents, SongToFap,
SongToRaw, SongToRawLinear, SongToSamples, SongToSoundEffects, SongToVgm,
SongToWav, SongToYm, Z80Profiler - outils en ligne de commande d'Arkos Tracker

# SYNOPSIS

**SongToAkg** [*options*] *morceau* *fichier-de-sortie*

**SongToAkm** [*options*] *morceau* *fichier-de-sortie*

**SongToAky** [*options*] *morceau* *fichier-de-sortie*

**SongToEvents** [*options*] *morceau* *fichier-de-sortie*

**SongToFap** [*options*] *morceau* *fichier-de-sortie*

**SongToRaw** [*options*] *morceau* *fichier-de-sortie*

**SongToRawLinear** [*options*] *morceau* *fichier-de-sortie*

**SongToSamples** [*options*] *morceau* *fichier-de-sortie*

**SongToSoundEffects** [*options*] *morceau* *fichier-de-sortie*

**SongToVgm** [*options*] *morceau* *fichier-de-sortie*

**SongToWav** [*options*] *morceau* *fichier-de-sortie*

**SongToYm** [*options*] *morceau* *fichier-de-sortie*

**Z80Profiler** [*options*] *binaire* [*rapport*]

# DESCRIPTION

Ces outils exportent, sans l'interface graphique, les morceaux
d'**ArkosTracker3**(1). Le morceau peut être dans n'importe quel format que
le tracker sait charger ou importer (*.aks*, Arkos Tracker 1 et 2,
STarKos, SoundTrakker 128, Chip'n'Sfx, Vortex Tracker II, WYZ Tracker,
Furnace, MOD, MIDI...).

**SongToAkg**
:   Exporte en AKG (player « générique » : toutes les fonctions, plusieurs
    sous-morceaux).

**SongToAkm**
:   Exporte en AKM (player « minimaliste » : petite taille, moins de
    fonctions).

**SongToAky**
:   Exporte en AKY (player rapide fait de flux de registres).

**SongToEvents**
:   Exporte les événements (pistes d'événements et/ou digidrums) d'un
    sous-morceau.

**SongToFap**
:   Exporte en FAP (Fast AY Player, de Hicks et Gozeur).

**SongToRaw**
:   Exporte le morceau dans un format brut, documenté dans
    */usr/share/doc/arkostracker-tools/export/RAW.md*.

**SongToRawLinear**
:   Exporte les registres du PSG et/ou les samples, trame par trame.

**SongToSamples**
:   Exporte les samples utilisés par le morceau.

**SongToSoundEffects**
:   Exporte les instruments du morceau comme effets sonores (AKX).

**SongToVgm**
:   Exporte en VGM.

**SongToWav**
:   Produit un fichier WAV à partir du morceau.

**SongToYm**
:   Exporte en YM (YM6 par défaut, ou YM3).

**Z80Profiler**
:   Exécute un binaire Z80 (en général un player) et indique combien de
    cycles (NOP) prennent son code d'initialisation et son code d'exécution.

Chaque outil affiche son utilisation quand il est lancé sans argument, ou
avec **-h** ou **\-\-help** comme seul argument. Les options courtes
commencent par un tiret et peuvent avoir plusieurs lettres (**-esf**), les
options longues commencent par deux tirets. Les nombres peuvent être donnés
en hexadécimal (**0xa000**).

# OPTIONS COMMUNES

**-s**, **\-\-subsong** *numéro*
:   Le sous-morceau à exporter, à partir de 1 (par défaut). Pour SongToAky,
    SongToEvents, SongToFap, SongToRaw, SongToVgm, SongToWav et SongToYm.

**-s**, **\-\-subsongs** *liste*
:   Les sous-morceaux à exporter, séparés par des virgules (par exemple
    **1,3,5**). Tous les sous-morceaux sont exportés par défaut. Pour
    SongToAkg et SongToAkm.

**-esf**, **\-\-exportSeveralFiles**
:   Encode chaque sous-morceau dans son propre fichier. Pour SongToAkg et
    SongToAkm.

**\-\-forcedPsgFrequency** *fréquence*
:   Force la fréquence du PSG en sortie, en Hz (1000000 pour le CPC par
    exemple), ou la machine parmi **cpc**, **pcw**, **spectrum**,
    **specNext**, **pentagon**, **msx**, **svi**, **st**, **xe**, **xl**,
    **apple2**, **oric** et **vectrex**. Pour SongToFap et SongToYm.

## Export en source ou en binaire

Pour SongToAkg, SongToAkm, SongToAky, SongToEvents, SongToFap, SongToRaw,
SongToRawLinear, SongToSamples et SongToSoundEffects.

**-bin**, **\-\-exportAsBinary**
:   Exporte en fichier binaire au lieu d'un fichier source (par défaut).
    Absent de SongToFap.

**-adr**, **\-\-encodingAddress** *adresse*
:   Encode le fichier pour cette adresse. Obligatoire pour un export
    binaire. Absent de SongToFap.

**\-\-labelPrefix** *préfixe*
:   Préfixe ajouté à tous les labels de la source générée.

**\-\-exportPlayerConfig**
:   Exporte aussi un fichier source de configuration du player. Pour
    SongToAkg, SongToAkm, SongToAky et SongToRaw.

**\-\-sourceProfile** *profil*
:   Profil utilisé pour générer les sources : **z80** (par défaut),
    **68000**, **6502acme** ou **6502mads**. **z80** est obligatoire pour un
    export binaire.

**\-\-customSourceProfileFile** *fichier*
:   Fichier de profil de source à utiliser, exporté depuis le tracker
    (File > Setup > Source Profile > Export).

## Export des samples

Pour SongToAkg, SongToRaw et SongToSamples.

**-smd**, **\-\-sampleExportDisabled**
:   N'exporte pas les samples. SongToAkg seulement.

**-seu**, **\-\-sampleExportUnused**
:   Exporte aussi les samples inutilisés. SongToSamples seulement.

**-sdg**, **\-\-sampleDontGenerateIndexTable**
:   Ne génère pas la table d'index. SongToSamples seulement.

**-sma**, **\-\-sampleExportAmplitude** *amplitude*
:   Amplitude de chaque valeur des samples, de 2 à 256 (par défaut).

**-smo**, **\-\-sampleExportOffset** *décalage*
:   Décalage ajouté aux samples, de 0 à 255.

**-smpl**, **\-\-sampleExportPaddingLength** *longueur*
:   Remplissage ajouté à la fin de chaque sample, de 0 à 32768.

**-smfo**, **\-\-sampleExportFadeOutLength** *longueur*
:   Atténue progressivement les derniers octets des samples qui ne bouclent
    pas.

**-smmin**, **\-\-sampleExportPaddingAndFadeToMinValue**
:   Le remplissage et l'atténuation visent 0 au lieu de la valeur médiane.

**-smonly**, **\-\-sampleExportOnlyUsedLength**
:   N'exporte que la longueur utilisée des samples.

# AUTRES OPTIONS

## SongToAkm

**-twe**, **\-\-treatWarningAsError**
:   Considère tous les avertissements comme des erreurs.

## SongToEvents

**-et**, **\-\-eventType** *type*
:   Type d'événements à exporter : **all** (par défaut), **sample** ou
    **event**.

## SongToRaw

**\-\-dontEncodeSongSubsongMetadata**, **\-\-dontEncodeReferenceTables**,
**\-\-dontEncodeSpeedTracks**, **\-\-dontEncodeEventTracks**,
**\-\-dontEncodeInstruments**, **\-\-dontEncodeArpeggios**,
**\-\-dontEncodePitches**, **\-\-dontEncodeEffects**
:   N'encode pas les métadonnées du morceau et des sous-morceaux, les tables
    de référence, les pistes de vitesse, les pistes d'événements, les
    instruments, les arpèges, les pitchs ou les effets.

**\-\-dontEncodeEmptyLinesAsRLE**
:   N'encode pas les lignes vides au format RLE.

**\-\-dontEncodetranspositionsInLinker**, **\-\-dontEncodeHeightsInLinker**
:   N'encode pas les transpositions ou les hauteurs dans le linker.

## SongToRawLinear

**-et**, **\-\-exportType** *type*
:   Ce qu'il faut exporter : **all** (par défaut), **psgOnly** ou
    **samplesOnly**.

## SongToVgm

**-n**, **\-\-noCompression**
:   Ne compresse pas le fichier VGM. À éviter en temps normal.

## SongToWav

**-f**, **\-\-frequency** *fréquence*
:   Fréquence de sortie, en Hz. 44100 par défaut.

**-l**, **\-\-loopcount** *nombre*
:   Nombre de boucles supplémentaires. 0 par défaut.

**-i**
:   Exporte chaque voie dans son propre fichier.

**-m**, **\-\-mix** *mixage*
:   Mixage des voies : **flat** (par défaut), **cpc** (100, 91, 100) ou
    **custom:**_gauche_**,**_centre_**,**_droite_ (volumes en pourcentage,
    de 0 à 100).

**-x**, **\-\-stereoseparation** *séparation*
:   Séparation stéréo, de 0 (mono) à 100 (stéréo complète, par défaut).

## SongToYm

**-p**, **\-\-psg** *numéro*
:   Le PSG à exporter, à partir de 1 (par défaut).

**-n**, **\-\-non-interleaved**
:   Export non entrelacé, seulement pour des besoins particuliers.
    L'export entrelacé est le défaut (meilleur pour YM6, obligatoire pour
    YM3).

**-y**, **\-\-ym3**
:   Exporte en YM3 au lieu de YM6. Incompatible avec **-n**.

## Z80Profiler

*binaire*
:   Fichier binaire Z80 à charger. Un en-tête AMSDOS est ignoré.

*rapport*
:   S'il est présent, rapport CSV à générer.

**-l**, **\-\-loadAddress** *adresse*
:   Adresse de chargement du binaire en mémoire. 0x4000 par défaut.

**-i**, **\-\-initOffsetAddress** *décalage*
:   Décalage du code d'initialisation depuis l'adresse de chargement. 0 par
    défaut.

**-x**, **\-\-execOffsetAddress** *décalage*
:   Décalage du code d'exécution depuis l'adresse de chargement. 3 par
    défaut si le code d'initialisation est utilisé, 0 sinon.

**-s**, **\-\-stopAddress** *adresse*
:   Adresse où sauter quand le code d'initialisation ou d'exécution a
    terminé. 0xffff par défaut.

**\-\-spAddress** *adresse*
:   Valeur du pointeur de pile (SP) avant l'initialisation et chaque
    exécution. 0xffff par défaut.

**-n**, **\-\-maximumNops** *nombre*
:   Durée maximale du code d'initialisation ou d'exécution, par sécurité.
    9999999 par défaut.

**-c**, **\-\-execCalls** *nombre*
:   Nombre d'appels du code d'exécution. 10000 par défaut.

**-a**, **\-\-initValueInA** *valeur*
:   Valeur passée au code d'initialisation dans le registre A (un
    sous-morceau par exemple). 0 par défaut.

**-o**, **\-\-execOverheadNops** *nombre*
:   Retire ce nombre de NOP du décompte de chaque trame d'exécution. 0 par
    défaut.

**-r**, **\-\-removeC9FB**
:   N'écrit pas 0xC9FB (di : ret) en 0x38.

# CODE DE RETOUR

0 si l'export réussit, une autre valeur sinon.

# FICHIERS

*/usr/share/arkostracker/hardware/*
:   Sources des players des formats exportés (paquet
    arkostracker-data).

*/usr/share/doc/arkostracker-tools/export/*
:   Documentation des formats d'export.

# BOGUES

L'utilisation affichée par SongToWav mentionne aussi **-b** et **-c**, et
celle de SongToVgm **-p**, mais ces options ne sont pas implémentées.

# VOIR AUSSI

**ArkosTracker3**(1)

# AUTEURS

Arkos Tracker et ses outils sont écrits par Julien Névo (Targhan/Arkos).
Cette page de manuel a été écrite pour le paquet Debian.

# COPYRIGHT

Arkos Tracker is released under the MIT license.
