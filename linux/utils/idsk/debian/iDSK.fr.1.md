% IDSK(1) Manuel utilisateur iDSK | iDSK 0.20
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-22

# NOM

iDSK - éditeur en ligne de commande d'images disque DSK pour Amstrad CPC

# SYNOPSIS

**iDSK** *fichierDSK* [*OPTION*]... [*fichier*]...

# DESCRIPTION

**iDSK** édite les fichiers d'images disque DSK, les disquettes virtuelles
utilisées par les émulateurs d'Amstrad CPC. Les fichiers stockés sur
l'image sont au format AMSDOS (noms 8+3, numéros d'utilisateur, en-tête
AMSDOS facultatif de 128 octets).

Il affiche le catalogue du disque, importe, exporte et supprime des
fichiers, et crée de nouvelles images vierges. Il affiche aussi les
programmes BASIC (stockés sous forme tokenisée, et non en ASCII), les
fichiers texte et les fichiers binaires en hexadécimal, et désassemble les
fichiers binaires Z80. Les en-têtes AMSDOS sont ajoutés ou retirés selon
les besoins.

Le premier argument qui n'est pas une option est l'image DSK. Les autres
arguments sont les fichiers à traiter par l'opération choisie. Sans
opération, **iDSK** affiche le catalogue, comme avec **-l**. Si l'image
manque, **iDSK** affiche une aide courte et s'arrête.

Les messages de progression sont écrits sur la sortie d'erreur ; les
catalogues et les listings sur la sortie standard.

# OPTIONS

## Opérations sur le disque

**-l**, **\--list**
:   Afficher le catalogue du disque : nom, extension et numéro
    d'utilisateur de chaque fichier. C'est l'opération par défaut.

**-n**, **\--new**
:   Créer une nouvelle image DSK vierge (format data : 42 pistes de
    9 secteurs, premier secteur &C1). Un fichier existant est écrasé.

**-i**, **\--import** *fichier*
:   Importer *fichier* dans l'image. Le nom AMSDOS est tiré du dernier
    élément du chemin (8+3 caractères). Le catalogue est affiché après
    l'import.

**-g**, **\--get** *fichier*
:   Exporter *fichier* de l'image. Il est écrit sous le même nom dans le
    dossier courant, ou au chemin indiqué si *fichier* en contient un.

**-r**, **\--remove** *fichier*
:   Supprimer *fichier* de l'image.

## Paramètres d'import (avec **-i**)

**-t**, **\--type** *type*
:   Type de fichier. **0** (ASCII) : l'en-tête AMSDOS présent dans le
    fichier est retiré. **1** (binaire, par défaut) : un en-tête AMSDOS est
    créé si le fichier n'en a pas ; un fichier qui en a déjà un le garde.

**-c**, **\--load** *adresse*
:   Adresse de chargement d'un fichier binaire, en hexadécimal (par
    exemple **4000**). Implique **-t 1**.

**-e**, **\--exec** *adresse*
:   Adresse d'exécution d'un fichier binaire, en hexadécimal (par exemple
    **C000**). Implique **-t 1**.

**-u**, **\--user** *numéro*
:   Numéro d'utilisateur du fichier importé (**0** par défaut).

**-o**, **\--write-protect**
:   Marquer le fichier importé en lecture seule.

**-s**, **\--system**
:   Marquer le fichier importé comme fichier système (caché).

**-f**, **\--force**
:   Remplacer sans confirmation un fichier déjà présent dans l'image. Sans
    cette option, **iDSK** demande une confirmation (Y/N) sur l'entrée
    standard.

## Affichage et analyse

**-b**, **\--basic** *fichier*
:   Afficher un programme Locomotive BASIC tokenisé.

**-p**, **\--split-lines**
:   Avec **-b**, couper les lignes de plus de 80 caractères.

**-a**, **\--ascii** *fichier*
:   Afficher un fichier texte.

**-h**, **\--hex** *fichier*
:   Afficher un fichier en hexadécimal, avec ses caractères ASCII.

**-z**, **\--disassemble** *fichier*
:   Désassembler un fichier binaire Z80.

**-d**, **\--dams** *fichier*
:   Afficher un fichier source de l'assembleur DAMS. Pas encore
    implémenté : **iDSK** affiche seulement un message.

# CODE DE RETOUR

**0**
:   Succès, ou aide affichée parce qu'aucune image DSK n'a été donnée.

**1**
:   Option inconnue, image illisible ou non prise en charge, fichier absent
    de l'image, ou fichier impossible à écrire.

# EXEMPLES

Créer une nouvelle image disque vierge :

    iDSK floppy.dsk -n

Afficher le contenu d'une image disque :

    iDSK floppy.dsk -l

Importer un fichier binaire chargé en &4000 et lancé en &4000, en
remplaçant la copie existante :

    iDSK floppy.dsk -i myprog.bin -t 1 -c 4000 -e 4000 -f

Importer un fichier texte :

    iDSK floppy.dsk -i readme.txt -t 0

Exporter un fichier d'une image disque :

    iDSK floppy.dsk -g myprog.bas

Afficher un programme BASIC en coupant les lignes longues :

    iDSK floppy.dsk -b myprog.bas -p

# BOGUES

L'affichage DAMS (**-d**) n'est pas implémenté.

**-n** ne crée que le format data. Seules les images simple face, de
9 secteurs par piste (formats data, système ou IBM) et 64 entrées de
catalogue sont prises en charge. Les en-têtes AMSDOS ne peuvent pas être
créés pour les fichiers binaires de 64 Kio ou plus.

Signalez les bogues sur <https://github.com/cpcsdk/idsk/issues>.

# VOIR AUSSI

**cap32**(6)

# AUTEURS

**iDSK** a été écrit par Jérôme Le Saux (Sid, du groupe IMPACT) et est
maintenu par Adrien Destugues (PulkoMandy, du Shinra Team), avec des
contributions de Colin Pitrat, Thomas Bernard et Romain Giot. Il reprend du
code de CPCemu, de Marco Vieth et Rainer Loritz, et de ManageDSK, de
Ludovic Deplanque (Demoniak).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

**iDSK** is distributed under the terms of the MIT (Expat) license.
