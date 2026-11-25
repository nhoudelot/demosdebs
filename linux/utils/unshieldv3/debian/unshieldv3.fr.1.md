% unshieldv3(1) Version 0.2.2 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Wolfgang Frisch
% 2026-11-25

# NOM
**unshieldv3** - extrait les archives InstallShield V3 (Z)

# SYNOPSIS
**unshieldv3** **info** *ARCHIVE.Z*\
**unshieldv3** **list** [**-v**] *ARCHIVE.Z*\
**unshieldv3** **extract** *ARCHIVE.Z* *DOSSIER*\
**unshieldv3** **help** | **-h** | **\-\-help**\
**unshieldv3** **version** | **\-\-version**

# DESCRIPTION
**unshieldv3** affiche les métadonnées des archives InstallShield V3
(format Z), liste leur contenu et les extrait.

Le format InstallShield Z est un format d'archive compressée utilisé par la
version 3 du logiciel d'installation InstallShield, présent sur de nombreuses
disquettes d'installation de l'époque de Windows 3.x et Windows 95. Les
fichiers Z se reconnaissent à leur signature `13 5D 65 8C 3A 01 02 00`. Les
fichiers contenus sont compressés avec l'algorithme « implode » de la PKWare
Data Compression Library, ou stockés sans compression.

Le premier argument est une commande. Seule la commande **list** accepte une
option.

# COMMANDES

**info** *ARCHIVE.Z*
:   Affiche les métadonnées d'*ARCHIVE.Z* : nombre de fichiers, taille
    compressée, taille décompressée, et informations sur les volumes pour une
    archive multivolume.

**list** [**-v**] *ARCHIVE.Z*
:   Liste les fichiers d'*ARCHIVE.Z*, avec leur chemin dans l'archive (les
    dossiers sont séparés par une barre oblique inversée).

**extract** *ARCHIVE.Z* *DOSSIER*
:   Extrait tous les fichiers d'*ARCHIVE.Z* dans *DOSSIER*, qui doit déjà
    exister, en recréant l'arborescence de l'archive. Les fichiers existants
    sont écrasés. Pour chaque fichier, le chemin et les tailles compressée et
    décompressée sont affichés. Les entrées dont le chemin est absolu ou
    contient un élément **..** sont refusées : rien ne peut être écrit hors
    de *DOSSIER*.

**help**, **-h**, **\-\-help**
:   Affiche un résumé de l'utilisation sur la sortie standard et quitte.

**version**, **\-\-version**
:   Affiche la version et quitte.

# OPTIONS

**-v**
:   Avec **list** : affiche aussi la taille décompressée ainsi que la date et
    l'heure de chaque fichier. Elle doit suivre immédiatement **list**.

# EXEMPLES

Afficher les métadonnées d'une archive :

    unshieldv3 info DATA.Z

Lister les fichiers d'une archive avec leur taille et leur date :

    unshieldv3 list -v DATA.Z

Extraire une archive dans un nouveau dossier :

    mkdir out && unshieldv3 extract DATA.Z out

# CODE DE RETOUR

**0**
:   Succès.

**1**
:   Utilisation incorrecte (le résumé de l'utilisation est alors affiché sur
    la sortie d'erreur), archive introuvable, fichier qui n'est pas une
    archive InstallShield V3, archive corrompue, nom de fichier dangereux,
    dossier de destination absent, ou échec d'écriture.

# BOGUES
Les archives multivolumes sont reconnues par **info**, mais chaque volume est
lu séparément : un fichier réparti sur plusieurs volumes n'est pas
reconstitué.

Seuls les systèmes petit-boutistes (little-endian) sont pris en charge.

Signalez les problèmes sur <https://github.com/wfr/unshieldv3/issues>.

# VOIR AUSSI
**unshield**(1), qui extrait les fichiers cabinet des versions plus récentes
d'InstallShield.

# AUTEURS
**unshieldv3** a été écrit par Wolfgang Frisch <wfrisch@riseup.net>.
Le décompresseur « implode » (blast) est de Mark Adler.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT
Copyright © 2019-2025 Wolfgang Frisch. Licensed under the Apache License,
Version 2.0.
