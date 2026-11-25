% sugarconvdsk(1) SugarConvDsk 1.0.216 | Commandes utilisateur
% Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% 2026-11-24

# NOM

sugarconvdsk - convertisseur de formats d'images disque Amstrad CPC

# SYNOPSIS

**sugarconvdsk** *source* [*destination*] [**-s=**_face_] [**-second=**_chemin_] [**-o=**_format_] [**-r**] [**-f=**_filtre_]

**sugarconvdsk** **-cat=**_utilisateur_ [**-sort**] [**-l** | **-c** | **-col=**_x_**,**_y_] *source*

**sugarconvdsk** **-h** | **--help**

# DESCRIPTION

**sugarconvdsk** convertit des images de disquettes Amstrad CPC entre
différents formats. Il lit les fichiers DSK, EDSK, HFE, IPF, SCP, CT-RAW et
les flux Kryoflux, et écrit des fichiers EDSK, HFE, IPF et SCP.

En interne, chaque format pris en charge est converti en une représentation
MFM qui gère les bits faibles, les bits optionnels et les pistes à plusieurs
révolutions, puis réécrit dans le format de sortie choisi.

Sans **-cat**, **sugarconvdsk** convertit *source*. Avec **-cat**, il affiche
seulement le répertoire CP/M de l'image disque : *destination* et toutes les
options de conversion sont ignorées.

Les options commencent par un seul tiret, et leur valeur suit un signe égal,
sans espace. Les noms d'options ne tiennent pas compte de la casse, mais les
noms de formats donnés à **-o** doivent être écrits en majuscules.

# OPTIONS

## Mode conversion

**-s=**_face_
:   Ne garde qu'une face de la disquette. *face* vaut **1** ou **2**. Par
    défaut, les deux faces sont écrites si le format de sortie le permet.

**-second=**_chemin_
:   Utilise la première face de l'image disque *chemin* comme seconde face de
    la sortie. Seulement quand *source* est un fichier.

**-o=**_format_
:   Format de sortie, en majuscules :

    **EDSK**
    :   Extended DSK (par défaut ; le fichier reçoit l'extension **.DSK**).

    **HFE**
    :   HxC Floppy Emulator.

    **IPF**
    :   Interchangeable Preservation Format (CAPS/SPS).

    **SCP**
    :   image de flux SuperCard Pro.

    Un format inconnu affiche l'aide et termine avec une erreur.

**-r**
:   Si *source* est un répertoire, convertit aussi ses sous-répertoires.

**-f=**_filtre_
:   Si *source* est un répertoire, ne convertit que les fichiers dont le nom
    correspond à *filtre*. Les jokers **\*** et **?** sont pris en charge et
    la comparaison tient compte de la casse ; mettez le filtre entre
    apostrophes pour que le shell ne l'interprète pas.

## Mode catalogue

**-cat=**_utilisateur_
:   Affiche le répertoire de l'image disque pour le numéro d'*utilisateur*
    CP/M, donné en hexadécimal (**0** à **F**). **ALLUSERS** liste les
    fichiers de tous les utilisateurs. Aucune conversion n'est faite.

**-sort**
:   Trie les fichiers par ordre alphabétique.

**-l**
:   Affiche un fichier par ligne, suivi de l'indicateur **H** pour un fichier
    caché et **R** pour un fichier en lecture seule (**-** sinon).

**-c**
:   Affiche tous les fichiers sur une ligne, chacun suivi d'un point-virgule.
    Ignoré avec **-l**.

**-col=**_x_**,**_y_
:   Affiche les fichiers sur *x* colonnes séparées par *y* espaces (par
    défaut : une colonne, 4 espaces). Ignoré avec **-l** ou **-c**.

## Général

**-h**, **--help**
:   Affiche un résumé d'utilisation, avec les formats pris en charge par
    cette version, et quitte.

# OPÉRANDES

*source*
:   Image disque à lire, ou répertoire contenant des images disque. Formats
    d'entrée pris en charge :

    **CTRAW** (CT-RAW), **DSK**, **EDSK** (Extended DSK), **HFE**, **IPF**,
    **SCP** (SuperCard Pro) et **KRYOFLUX** (fichiers de flux Kryoflux,
    *track00.0.raw*, *track00.1.raw*...).

    Le format est reconnu d'après le contenu du fichier, pas d'après son
    extension.

*destination*
:   Nom du fichier de sortie, **sans extension** : l'extension du format de
    sortie (**.DSK**, **.HFE**, **.IPF** ou **.SCP**) est toujours ajoutée.
    Sans *destination*, la sortie est écrite à côté de *source*, sous le même
    nom avec la nouvelle extension.

    Si *source* est un répertoire, *destination* est le répertoire de sortie
    et doit se terminer par une barre oblique (**/**) ; chaque fichier de
    sortie garde le nom de son fichier source.

# CODE DE RETOUR

**0**
:   Succès, ou aide affichée.

**1**
:   *source* était un fichier de flux Kryoflux, converti avec les autres
    fichiers de pistes du même dump.

**255**
:   Arguments invalides, *source* absente, ou image disque illisible.

# EXEMPLES

Convertir un fichier DSK en IPF, ce qui crée *sortie.IPF* :

    sugarconvdsk disque.dsk sortie -o=IPF

Convertir la première face d'un dump en HFE, à côté du fichier source :

    sugarconvdsk jeu.scp -s=1 -o=HFE

Convertir récursivement en IPF tous les fichiers **[CPC]\*.dsk** de */dump*,
dans */resultat* :

    sugarconvdsk /dump /resultat/ -o=IPF -r '-f=[CPC]*.dsk'

Afficher le répertoire d'une image disque pour l'utilisateur CP/M 0 :

    sugarconvdsk -cat=0 disque.dsk

Afficher les fichiers de tous les utilisateurs, triés, un par ligne :

    sugarconvdsk -cat=ALLUSERS -sort -l disque.dsk

# BOGUES

Quand *source* est un répertoire et que *destination* ne se termine pas par
une barre oblique, le dernier élément de *destination* est remplacé par le
nom de chaque fichier source : les fichiers sont alors écrits dans le
répertoire parent.

Signalez les bogues sur <https://github.com/Tom1975/SugarConvDsk/issues>.

# VOIR AUSSI

La documentation amont dans */usr/share/doc/sugarconvdsk/README.md*.

# AUTEURS

SugarConvDsk a été écrit par Thomas Guillemin (Tom1975).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

SugarConvDsk est distribué sous licence MIT.
