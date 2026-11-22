% elfling(1) Version 1.0 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Minas ^ Calodox
% 2026-11-22

# NOM

elfling - éditeur de liens compresseur pour les intros 4k et 64k Linux

# SYNOPSIS

**elfling** [**-o***sortie*] [**-c***paramètres*] [**-l***bibliothèque*]... [**-f***option*]... *fichier.o*

# DESCRIPTION

**elfling** est un éditeur de liens compresseur à modélisation de contexte,
dans l'esprit de **Crinkler**, l'éditeur de liens compresseur de la scène
démo Windows. Il transforme un unique fichier objet ELF relocalisable (*.o*)
en un exécutable ELF minimal qui se décompresse lui-même, pour les intros où
chaque octet compte.

**elfling** lit un fichier objet i386 ou x86-64, place ses sections, applique
les relocalisations, construit une table de sauts dont les entrées sont
résolues par hachage à l'exécution, puis compresse le résultat avec un codeur
arithmétique adaptatif. Les modèles de contexte du codeur sont choisis par
une recherche génétique, dont la progression est affichée sur la sortie
standard. Le fichier produit contient un petit chargeur non compressé, suivi
du code et des données compressés.

**elfling** fonctionne sur toutes les architectures, mais produit toujours un
exécutable i386 ou x86-64, selon l'architecture du fichier objet d'entrée.

## Fichier objet d'entrée

- Le point d'entrée est le symbole **\_start**. Il n'y a pas de runtime C :
  **\_start** ne doit jamais rendre la main et doit terminer lui-même le
  programme, par exemple avec l'appel système **exit**.
- Un seul fichier objet est lié. Compilez toute l'intro en une seule unité
  de compilation.
- Le code indépendant de la position n'est pas géré pour les objets i386 :
  compilez-les avec **-fno-pic** (la plupart des distributions activent PIE
  par défaut).
- L'image liée non compressée ne doit pas dépasser 64 Kio.

## Exécutable produit

L'exécutable est chargé à l'adresse 0x08000000 et demande toujours
**libGL.so.1** et **libSDL-1.2.so.0** (qui charge aussi la bibliothèque C) ;
toutes les fonctions importées sont cherchées dans ces bibliothèques et leurs
dépendances. Pour le lancer, ces bibliothèques doivent être installées pour
l'architecture de l'exécutable, par exemple les paquets **:i386** sur un
système amd64. Le fichier produit n'est pas rendu exécutable : utilisez
**chmod**(1).

# OPTIONS

La valeur d'une option est accolée à la lettre de l'option, sans espace :
**-o***sortie*, et non **-o** *sortie*. Si une option est donnée plusieurs
fois, seule la première valeur dans l'ordre alphabétique est prise en compte.
Les options inconnues sont ignorées sans message.

**-o***sortie*
:   Écrit l'exécutable compressé dans *sortie*. Par défaut : **c.out**.

**-c***paramètres*
:   Initialise la recherche génétique avec la configuration de modèles de
    contexte *paramètres*, une chaîne hexadécimale : le nombre de contextes
    sur deux chiffres, puis pour chaque contexte son poids et son masque de
    contexte, sur deux chiffres chacun. Le chargeur utilise 8 contextes :
    *paramètres* doit donc commencer par **08** et compter 34 chiffres. La
    meilleure configuration trouvée est affichée à la fin de chaque exécution
    sur la ligne **Params:**, et peut être redonnée à **-c** pour repartir de
    celle-ci.
    Exemple : **-c0801010205070b0b0734273ac30403158d**

**-l***bibliothèque*
:   Bibliothèque partagée à lier (par exemple **-llibc.so.6**). Cette option
    est acceptée par compatibilité mais actuellement ignorée : l'exécutable
    produit charge toujours **libGL.so.1** et **libSDL-1.2.so.0**.

**-f***option*
:   Active une option. Options reconnues :

    **-fverbose**
    :   Affiche le détail des sections chargées, des importations et des
        relocalisations.

    **-fdump**
    :   Écrit aussi l'image liée non compressée dans *sortie***.raw**
        (ajout Debian : cette image était auparavant toujours écrite dans
        **test/tmp**).

# SORTIE

**elfling** affiche sa progression sur la sortie standard :

**Arch: i386** ou **Arch: x86\_64**
:   Architecture du fichier objet d'entrée.

**Section** *nom* **@** *position*
:   Position de chaque section dans l'image liée.

**I[***itération***,***rang***]:** *taille* *poids***\****masque*...
:   Meilleures tailles compressées trouvées par la recherche génétique.

**Params:** *paramètres*
:   Meilleure configuration de modèles de contexte, à réutiliser avec **-c**.

**Wrote** *N* **bytes**
:   Taille de l'exécutable final.

# CODE DE RETOUR

**0**
:   L'exécutable a été écrit.

**1**
:   Pas de fichier d'entrée, entrée illisible ou non gérée, erreur de
    compression, ou fichier de sortie impossible à écrire.

# EXEMPLES

Compiler et compresser une intro SDL/OpenGL 32 bits :

    gcc -m32 -fno-pic -Os -fomit-frame-pointer -fno-exceptions \
        -ffast-math -fsingle-precision-constant -c intro.c -o intro.o
    elfling intro.o -ointro
    chmod 755 intro

Compiler une intro 64 bits, en partant de paramètres connus, et garder
l'image non compressée dans **intro.raw** :

    gcc -Os -fomit-frame-pointer -fno-exceptions -c intro.c -o intro.o
    elfling intro.o -ointro -c080101020503070bc303c9361704030a2b -fdump
    chmod 755 intro

# FICHIERS

*sortie***.raw**
:   Image liée non compressée, écrite seulement avec **-fdump**.

# BOGUES

- Un seul fichier objet peut être lié.
- Les options **-l** sont ignorées ; SDL 1.2 et OpenGL sont toujours chargées.
- Certains types de relocalisations ou agencements de sections inhabituels ne
  sont pas gérés et sont signalés par **Unknown type** ou **Unknown section**.
- Une importation introuvable dans les bibliothèques chargées fait planter
  l'exécutable produit dès son lancement.

Signalez les bogues amont sur **https://github.com/google/elfling/issues**.

# VOIR AUSSI

**elfling-packer**(1), **gcc**(1), **ld**(1), **nasm**(1), **readelf**(1)

# AUTEURS

elfling a été écrit par Minas ^ Calodox. Cette page de manuel a été écrite
par Nicolas HOUDELOT <nicolas@demosdebs.org> avec Claude Opus 5.5, pour le
paquet Debian.

# COPYRIGHT

Copyright 2014 Google Inc. elfling is distributed under the Apache License,
Version 2.0.
