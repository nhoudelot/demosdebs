% elftoc(1) Version 3.1+git20241107 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Brian Raiter
% 2026-11-22

## NOM

**elftoc** - traduit un fichier ELF en structure C

## SYNOPSIS

**elftoc** [*options*] *fichier*

## DESCRIPTION

**elftoc** lit un fichier ELF et traduit son contenu en un fichier source C
qui décrit une structure, avec une valeur initiale identique à l'image
mémoire du fichier ELF. Quand c'est possible, les valeurs littérales sont
remplacées par des symboles du préprocesseur et des calculs à base de
**sizeof**.

## OPTIONS

**-e**, **\-\-force-end**
:   Toujours inclure un champ final **_end** dans la structure C. Par
    défaut, ce champ n'est présent que si le remplissage rend la structure
    plus grande que le fichier ELF d'origine. Avec cette option, une
    structure sans remplissage final contient un champ **_end** défini comme
    un tableau de taille nulle.

**-E**, **\-\-exclude-end**
:   Ne jamais inclure de champ final **_end**, même s'il y a du remplissage
    à la fin de la structure C.

**-X**, **\-\-force-hex**
:   Toujours écrire le contenu des sections de données sous forme de
    tableaux d'octets en hexadécimal. Par défaut, un contenu composé
    surtout de caractères imprimables est écrit sous forme de chaîne
    littérale ou de tableau de caractères.

**-w**, **\-\-width**=*N*
:   Limiter la largeur des lignes produites à *N* caractères (80 par
    défaut).

**-i**, **\-\-indent**=*N*
:   Indenter de *N* espaces (2 par défaut).

**-s**, **\-\-structname**=*nom*
:   Nom de la structure C dans le code produit (**elf** par défaut).

**-v**, **\-\-varname**=*nom*
:   Nom de la variable dans le code produit (**foo** par défaut).

**-m**, **\-\-allow-misaligned**
:   Une section mal alignée dans le fichier ELF provoquerait l'ajout
    d'octets de remplissage dans la structure C. Pour l'éviter, **elftoc**
    représente les sections mal alignées par des tableaux d'octets bruts,
    quel que soit leur type. Cette option désactive ce comportement : les
    sections mal alignées gardent leur type, même si l'image de la structure
    C devient alors incorrecte.

**-q**, **\-\-quiet**
:   Ne pas afficher d'avertissements sur les valeurs invalides ou
    contradictoires du fichier ELF.

**-o**, **\-\-output**=*fichier*
:   Écrire le code C dans *fichier* au lieu de la sortie standard.

**\-\-help**
:   Afficher l'aide et quitter.

**\-\-version**
:   Afficher la version et quitter.

## BOGUES

Le développement amont est arrêté depuis 2022. Les dépôts sont
<https://git.sr.ht/~breadbox/ELFkickers> et
<https://www.muppetlabs.com/~breadbox/software/elfkickers.html>.

## VOIR AUSSI

**elfls**(1), **readelf**(1)

## AUTEURS

**elftoc** a été écrit par Brian Raiter <breadbox@muppetlabs.com>.

Cette page de manuel a été traduite et complétée pour le paquet Debian par
Nicolas HOUDELOT et Claude Opus 5.5, à partir de la page amont en anglais.

## COPYRIGHT

Copyright (C) 1999, 2001, 2011 Brian Raiter <breadbox@muppetlabs.com>.

Licence GPLv2+ : GNU GPL version 2 ou ultérieure. Ceci est un logiciel
libre : vous pouvez le modifier et le redistribuer. Il n'y a AUCUNE
GARANTIE, dans les limites permises par la loi.
