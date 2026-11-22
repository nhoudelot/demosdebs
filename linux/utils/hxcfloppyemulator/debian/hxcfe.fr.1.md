% hxcfe(1) Version 2.17.1.1 | Commandes utilisateur
% Jean-François DEL NERO; Nicolas HOUDELOT <nicolas@demosdebs.org>; Claude Opus 5.5
% 2026-11-22

# NOM

hxcfe - convertisseur d'images de disquettes en ligne de commande et serveur USB HxC Floppy Emulator

# SYNOPSIS

**hxcfe** [**-verbose**] **-finput:**[*fichier*]{} [**-ifmode:**[*INTERFACE_MODE*]{}] [**-uselayout:**[*DISKLAYOUT*]{}] **-conv:**[*FORMAT*]{} **-foutput:**[*fichier*]{} [**-reffile:**[*fichier*]{}] [**-conv:**[*FORMAT*]{} **-foutput:**[*fichier*]{} ...]

**hxcfe** **-finput:**[*fichier*]{} {**-infos** | **-list** | **-getfile:**[*chemin*]{} | **-putfile:**[*fichier*]{}}

**hxcfe** **-finput:**[*fichier*]{} [**-uselayout:**[*DISKLAYOUT*]{}] [**-ifmode:**[*INTERFACE_MODE*]{}] [**-singlestep** | **-doublestep**] **-usb:**[*LECTEUR*]{}

**hxcfe** {**-modulelist** | **-rawlist** | **-interfacelist** | **-script:**[*fichier*]{} | **-help** | **-license**}

# DESCRIPTION

**hxcfe** est l'outil en ligne de commande qui accompagne le matériel HxC
Floppy Emulator. Il donne accès à la bibliothèque **libhxcfe** : il convertit
des images de disquettes entre de nombreux formats (HFE, ADF, IMG, DSK, IPF,
SCP, flux KryoFlux, et plus de 190 modules de lecture et d'écriture), crée des
images à partir de géométries de disque brutes, liste, extrait ou ajoute des
fichiers dans des images DOS/FAT et AmigaDOS, et pilote un USB HxC Floppy
Emulator comme serveur d'images de disquettes.

Les options commencent par un seul tiret. Une option qui prend une valeur
s'écrit **-option:**[*valeur*]{}, sans espace autour des deux-points. Mettez la
valeur entre guillemets si elle contient des espaces.

Plusieurs paires **-conv**/**-foutput** peuvent être données dans une même
commande pour écrire plusieurs formats de sortie à la fois. Chaque
**-foutput** (et **-reffile**) s'applique au **-conv** qui le précède.

# OPTIONS

## Informations

**-help**
:   Afficher un résumé des options et des exemples d'utilisation.

**-license**
:   Afficher le texte complet de la licence.

**-verbose**
:   Afficher les messages de la bibliothèque pendant le traitement.

**-modulelist**
:   Lister les formats d'images pris en charge (identifiants _FORMAT_), avec
    leur mode d'accès (R = lecture, W = écriture), leur description et leur
    extension de fichier.

**-rawlist**
:   Lister les géométries de disque brutes (identifiants _DISKLAYOUT_).

**-interfacelist**
:   Lister les modes d'interface de lecteur (identifiants _INTERFACE_MODE_).

**-infos**
:   Afficher des informations sur l'image d'entrée : format détecté, mode
    d'interface, nombre de pistes et de faces.

## Conversion

**-finput:**[*fichier*]{}
:   Image de disquette ou fichier de flux en entrée.

**-conv:**[*FORMAT*]{}
:   Convertir l'image d'entrée au format _FORMAT_. Voir **-modulelist** pour
    les valeurs possibles (par exemple HXC_HFE, AMIGA_ADF, ATARIST_ST,
    RAW_LOADER, BMP_DISK_IMAGE).

**-foutput:**[*fichier*]{}
:   Fichier de sortie du **-conv** qui précède.

**-reffile:**[*fichier*]{}
:   Mode de copie secteur par secteur, avec **-conv** : _fichier_ est une
    image de référence qui donne la structure des pistes, et ses secteurs
    sont remplacés par ceux de l'image d'entrée.

**-uselayout:**[*DISKLAYOUT*]{}
:   Lire le fichier d'entrée comme une copie brute de secteurs avec la
    géométrie _DISKLAYOUT_ (voir **-rawlist**). Sans **-finput**, un disque
    vide formaté est créé avec cette géométrie.

**-ifmode:**[*INTERFACE_MODE*]{}
:   Mode d'interface enregistré dans l'image de sortie ou utilisé par
    l'émulateur USB (voir **-interfacelist**).

**-singlestep**
:   Émulateur USB : forcer le mode pas simple. Flux : charger toutes les
    pistes de la copie.

**-doublestep**
:   Émulateur USB : forcer le mode double pas. Flux : ne charger que les
    pistes paires de la copie (disque 40 pistes lu avec un lecteur 80 pistes).

**-hfedoublestep**
:   Activer l'indicateur de double pas dans les fichiers HFE exportés.

## Fichiers dans une image

**-list**
:   Lister le contenu du système de fichiers (DOS/FAT, AmigaDOS...) de
    l'image d'entrée.

**-getfile:**[*chemin*]{}
:   Extraire le fichier _chemin_ de l'image d'entrée. Le fichier est écrit
    dans le dossier courant, sous son nom de base.

**-putfile:**[*fichier*]{}
:   Copier le fichier local _fichier_ dans l'image d'entrée.

## USB HxC Floppy Emulator

**-usb:**[*LECTEUR*]{}
:   Démarrer l'USB HxC Floppy Emulator avec l'image d'entrée (ou le disque
    **-uselayout**). _LECTEUR_ est la ligne de sélection du lecteur, un seul
    chiffre (0 à 3 pour DS0 à DS3). Le programme sert ensuite l'image
    jusqu'à son interruption.

## Scripts

**-script:**[*fichier*]{}
:   Exécuter le script libhxcfe _fichier_ (une commande par ligne, par
    exemple **set** _VARIABLE_ _valeur_).

# FICHIERS

*config.script*, *laststate.script*
:   Scripts exécutés par libhxcfe au démarrage s'ils sont présents dans le
    dossier courant. Ils peuvent définir les variables de la bibliothèque
    (voir **-script**).

# CODE DE RETOUR

**hxcfe** renvoie 255 quand la valeur de **-ifmode** est inconnue ou quand
l'image source ou la géométrie d'un **-conv** ne peut pas être chargée, et 0
dans les autres cas, y compris la plupart des erreurs : lisez sa sortie.

# EXEMPLES

Convertir une image de disquette en HFE :

    hxcfe -finput:"entree.img" -conv:HXC_HFE -foutput:"sortie.hfe"

Convertir une image en HFE et en image BMP des pistes en une seule passe :

    hxcfe -finput:"entree.img" -conv:HXC_HFE -foutput:"sortie.hfe" \
          -conv:BMP_DISK_IMAGE -foutput:"sortie.bmp"

Convertir une copie brute en HFE avec une géométrie précise :

    hxcfe -finput:"entree.img" -uselayout:PUMA_ROBOT_DD_640KB \
          -conv:HXC_HFE -foutput:"sortie.hfe"

Créer une image HFE vide à partir d'une géométrie :

    hxcfe -uselayout:PUMA_ROBOT_DD_640KB -conv:HXC_HFE -foutput:"sortie.hfe"

Copie secteur par secteur dans une image de référence :

    hxcfe -finput:"entree.hfe" -conv:HXC_HFE -foutput:"sortie.hfe" \
          -reffile:"reference.hfe"

Lister une disquette Amiga et en extraire un fichier :

    hxcfe -finput:"workbench.adf" -list
    hxcfe -finput:"workbench.adf" -getfile:"/s/startup-sequence"

Servir une image à l'USB HxC Floppy Emulator sur le lecteur 0 :

    hxcfe -finput:"jeu.hfe" -usb:0

# BOGUES

Signalez les bogues sur <https://github.com/jfdelnero/HxCFloppyEmulator/issues>.

# VOIR AUSSI

**hxcfloppyemulator**(1)

Site du projet : <https://hxc2001.com>

# AUTEURS

HxCFloppyEmulator est écrit par Jean-François DEL NERO <hxc2001@hxc2001.com>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (C) 2006-2026 Jean-François DEL NERO / HxC2001.
License GPLv2+: GNU GPL version 2 or later <https://www.gnu.org/licenses/gpl-2.0.html>.
