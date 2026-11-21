% analyze-x86(1) Version 1.0+git20181231 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alexey Shvetsov,Ivan Shapovalov
% 2026-11-21

# NOM

analyze-x86 - deviner le jeu d'instructions x86 minimal utilisé par un binaire

# SYNOPSIS

**analyze-x86** *binaire*

# DESCRIPTION

**analyze-x86** désassemble un exécutable ou une bibliothèque ELF x86 ou x86-64
avec **objdump**(1), et compte combien de ses instructions appartiennent à
chaque extension du jeu d'instructions x86. Le résultat montre les
fonctionnalités du processeur que le binaire utilise réellement, et donc le
processeur le plus ancien capable de l'exécuter.

Chaque instruction est comptée dans la première classe qui la contient, dans
l'ordre indiqué ci-dessous. Seules les instructions présentes dans le code sont
vues : un programme qui choisit son code à l'exécution (avec **cpuid**) peut
contenir des instructions qui ne sont jamais exécutées sur un processeur plus
ancien.

# OPTIONS

**analyze-x86** n'a aucune option. Il attend exactement un argument :

*binaire*
:   Chemin du fichier x86 ou x86-64 à analyser. Tout nom de fichier est
    accepté, y compris un nom avec des espaces, des apostrophes ou un tiret
    initial.

# SORTIE

Chaque ligne de la sortie standard comporte trois champs séparés par des
tabulations :

    binaire<TAB>classe<TAB>nombre

*binaire* est le chemin donné sur la ligne de commande, *classe* est l'une des
classes d'instructions ci-dessous, et *nombre* est le nombre d'instructions de
cette classe. Seules les classes dont le nombre n'est pas nul sont affichées.
Une dernière ligne, avec la classe **total**, donne le nombre d'instructions
désassemblées.

Les classes reconnues, dans l'ordre de détection, sont :
**cpuid**, **nop**, **call**, **i486**, **i586**, **i686**, **3dnow!**,
**3dnowext**, **mmx**, **sse**, **sse2**, **sse3**, **ssse3**, **sse4.1**,
**sse4.2**, **sse4a**, **aes**, **pclmul**, **avx** et **avx2**.

Les messages d'erreur, y compris ceux d'**objdump**(1), vont sur la sortie
d'erreur.

# ENVIRONNEMENT

**OBJDUMP**
:   Programme utilisé pour désassembler le binaire. S'il n'est pas défini,
    **x86_64-linux-gnu-objdump** est essayé d'abord, puis **objdump**. Sur une
    machine non x86 (arm64, armhf, riscv64…), l'**objdump** natif ne sait pas
    désassembler le code x86 : le paquet dépend donc de
    **binutils-x86-64-linux-gnu** ou de **binutils-multiarch**.

**PATH**
:   Utilisé pour trouver le programme **objdump**.

# CODE DE RETOUR

**0**
:   Succès. Rien n'est affiché si le fichier ne contient aucune instruction.

**1**
:   Nombre d'arguments incorrect, **objdump**(1) ne peut pas être lancé, ou il
    a échoué (fichier absent ou illisible, format inconnu, architecture autre
    que x86).

# EXEMPLES

Analyser un programme du système :

    analyze-x86 /usr/bin/ls

Lister les programmes d'un dossier qui utilisent AVX2, les plus exigeants
d'abord :

    for f in /usr/bin/*; do analyze-x86 "$f" 2>/dev/null; done \
        | awk -F'\t' '$2=="avx2" {print $3, $1}' | sort -rn | head

Analyser un binaire x86 depuis une machine arm64 avec l'objdump multiarch :

    OBJDUMP=objdump analyze-x86 jeu.x86_64

# BOGUES

Les instructions plus récentes qu'AVX2 (FMA, AVX-512, AMX…) ne sont pas
reconnues et ne sont comptées que dans le total.

Signalez les bogues amont sur <https://github.com/alexxy/analyze-x86/issues>.

# VOIR AUSSI

**objdump**(1), **readelf**(1), **file**(1)

# AUTEURS

Meya Argenta <fierevere@ya.ru> a écrit le programme d'origine en 2010. Il a
ensuite été maintenu par Alexey Shvetsov <alexxy@gentoo.org> et réécrit par
Ivan Shapovalov <intelfx@intelfx.name>.

Cette page de manuel a été écrite par Nicolas HOUDELOT
<nicolas@demosdebs.org> avec Claude Opus 5.5, pour le paquet Debian.

# COPYRIGHT

Copyright 2010 Meya Argenta, 2012 Alexey Shvetsov, 2016 Ivan Shapovalov.

This program is free software; you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation; either version 2 of the License, or (at your option) any later
version.
