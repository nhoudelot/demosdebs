% objres(1) Version 3.1+git20241107 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Brian Raiter
% 2026-11-22

## NOM

**objres** - compile des données binaires dans un fichier objet

## SYNOPSIS

**objres** [*options*] [*symbole*=]*fichier* ...

## DESCRIPTION

**objres** prend en entrée un ou plusieurs fichiers de données binaires, et
crée un fichier objet ELF qui exporte le contenu de chacun d'eux comme un
objet défini à la compilation. **objres** produit aussi un en-tête C qui
déclare chaque objet exporté comme un tableau d'**unsigned char**.

Chaque fichier d'entrée peut être précédé du nom de symbole à donner à
l'objet. Sans nom, **objres** le déduit du nom du fichier.

## OPTIONS

**-o**, **\-\-output**=*fichier*
:   Nom du fichier objet à créer. Par défaut, il est déduit du nom du
    symbole exporté (ou du premier symbole s'il y en a plusieurs).

**-h**, **\-\-header**=*fichier*
:   Nom de l'en-tête C à créer. Par défaut, il correspond au nom du fichier
    objet.

**-m**, **\-\-machine**=**32**|**64**
:   Créer un objet ELF 32 bits ou 64 bits pour la plate-forme x86. Par
    défaut, le type est celui du binaire **objres** lui-même.

**-R**, **\-\-reference**=*fichier-objet*
:   Lire le fichier objet *fichier-objet* et recopier les champs de son
    en-tête ELF dans le fichier créé. Par défaut, sur une plate-forme x86,
    **objres** crée des objets x86 ; cette option permet d'en créer pour
    d'autres plates-formes. Sur les autres plates-formes, sans
    **\-\-machine** ni **\-\-reference**, **objres** recopie l'en-tête ELF
    de son propre exécutable, et crée donc des objets pour la plate-forme
    où il tourne.

**-r**, **\-\-read-only**
:   Placer les objets en mémoire en lecture seule. Ils sont alors déclarés
    comme des tableaux de **const unsigned char**.

**\-\-help**
:   Afficher l'aide et quitter.

**\-\-version**
:   Afficher la version et quitter.

## EXEMPLES

Créer **logo.o** et **logo.h**, qui exportent le contenu de **logo.png** sous
le nom **logo_png** :

    objres -r logo.png -o logo.o

Choisir le nom du symbole :

    objres -r image=logo.png

## BOGUES

Le développement amont est arrêté depuis 2022. Les dépôts sont
<https://git.sr.ht/~breadbox/ELFkickers> et
<https://www.muppetlabs.com/~breadbox/software/elfkickers.html>.

## VOIR AUSSI

**ld**(1), **objcopy**(1)

## AUTEURS

**objres** a été écrit par Brian Raiter <breadbox@muppetlabs.com>.

Cette page de manuel a été traduite et complétée pour le paquet Debian par
Nicolas HOUDELOT et Claude Opus 5.5, à partir de la page amont en anglais.

## COPYRIGHT

Copyright (C) 2011 Brian Raiter <breadbox@muppetlabs.com>.

Licence GPLv2+ : GNU GPL version 2 ou ultérieure. Ceci est un logiciel
libre : vous pouvez le modifier et le redistribuer. Il n'y a AUCUNE
GARANTIE, dans les limites permises par la loi.
