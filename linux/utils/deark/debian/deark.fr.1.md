% deark(1) Version 1.7.3 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jason Summers
% 2026-11-22

## NOM

**deark** - extrait données et images de formats de fichiers anciens ou méconnus

## SYNOPSIS

**deark** [*options*] [**-file**] *fichier-entrée* [*options*]

**deark** [*options*] **-mp** *fichier-entrée1* *fichier-entrée2* ...

**deark** **-h**|**-version**|**-modules**

## DESCRIPTION

**deark** est un utilitaire portable en ligne de commande qui sait décoder
certains types de fichiers, puis soit les convertir dans un format plus
moderne ou plus lisible, soit en extraire les fichiers qu'ils contiennent.

Le format d'entrée est normalement détecté automatiquement. Chaque format est
pris en charge par un *module* ; la liste des modules et de leurs options
propres se trouve dans */usr/share/doc/deark/formats.txt.gz*.

Par défaut, les fichiers de sortie sont écrits dans le dossier courant et
leur nom commence par **output.**, suivi d'un numéro et d'une extension
(par exemple *output.000.png*). Les images sont écrites au format PNG.

## OPTIONS

Les options commencent par un seul tiret. Les arguments numériques (*n*)
sont, selon l'option, des nombres d'octets, de fichiers ou de pixels.

### Choix du format

**-m** *module*
:   Le module à utiliser pour traiter le fichier d'entrée. Par défaut, il est
    détecté automatiquement. Un module peut correspondre à un format, à un
    groupe de formats proches, ou avoir un rôle particulier (par exemple
    **copy**). Voir aussi **-onlydetect**.

**-id**
:   S'arrêter après la phase d'identification du format, et afficher le
    module que **deark** utiliserait.

**-nodetect** *module1,module2,...*
:   Désactiver la détection automatique des formats de la liste.

**-onlydetect** *module1,module2,...*
:   Désactiver la détection automatique des formats *absents* de la liste.

**-disablemods** *module1,module2,...*
:   Désactiver complètement les modules de la liste, fonction principale et
    détection. Les modules s'utilisent souvent entre eux : les effets de bord
    peuvent être inattendus. Sert surtout à répondre à des questions de
    sécurité dans certains usages.

**-onlymods** *module1,module2,...*
:   Comme **-disablemods**, pour les modules *absents* de la liste.

**-modcodes** *codes*
:   Lancer le module dans un « mode » non standard. Surtout destiné aux
    développeurs.

### Ce qui est extrait

**-l**
:   Ne rien extraire, mais lister les fichiers qui seraient extraits.

**-main**
:   N'extraire que les fichiers « principaux » (pas les vignettes, par
    exemple).

**-aux**
:   N'extraire que les fichiers « auxiliaires », comme les vignettes.

**-a**, **-extractall**
:   Extraire plus de données que d'habitude, y compris ce qui est rarement
    utile, comme les commentaires.

**-firstfile** *n*
:   Ne pas extraire les *n* premiers fichiers trouvés.

**-maxfiles** *n*
:   Extraire au plus *n* fichiers. Par défaut 1000, ou en pratique sans
    limite avec **-zip**.

**-get** *n*
:   N'extraire que le fichier d'identifiant *n* (le premier est 0).
    Équivaut à **-firstfile** *n* **-maxfiles 1**. Pour afficher les
    identifiants, utilisez **-l -opt list:fileid**.

**-padpix**
:   Inclure dans l'image les pixels ou bits de « remplissage ». Pas
    disponible pour tous les formats.

**-maxdim** *n*
:   Autoriser des images jusqu'à *n* pixels de côté (10000 par défaut).

### Entrée

**-file** *fichier-entrée*
:   Autre façon d'indiquer le fichier d'entrée principal. Fonctionne même si
    son nom commence par « - ».

**-file2** *fichier*
:   Fichier d'entrée secondaire, pour les formats qui utilisent deux fichiers.

**-mp**
:   Accepter plusieurs fichiers d'entrée. Seuls certains modules le gèrent.
    Doit précéder le deuxième nom de fichier.

**-fromstdin**
:   Lire le fichier d'entrée sur l'entrée standard. Le nom de fichier devient
    facultatif ; s'il est donné, il ne sert qu'à deviner le format.

**-start** *n*
:   Faire comme si le fichier d'entrée commençait à l'octet *n*. Pour un
    fichier EXE, **-start overlay** ne traite que le segment « overlay », ce
    qui permet de lire plusieurs formats DOS auto-extractibles.

**-size** *n*
:   Faire comme si le fichier d'entrée ne contenait que *n* octets (au plus).

**-inenc** *encodage*
:   Indication sur l'encodage du texte du fichier d'entrée : **ascii**,
    **utf8**, **latin1**, **latin2**, **cp437**, **cp850**, **cp862**,
    **cp866**, **cp932**, **windows874**, **windows1250**, **windows1251**,
    **windows1252**, **windows1253**, **windows1254**, **macroman**,
    **palm**, **riscos**, **atarist**.

**-intz** *décalage*
:   Fuseau horaire des dates contenues dans le fichier d'entrée, en heures à
    l'est d'UTC (par exemple **1.0** pour Paris en hiver). L'heure d'été
    n'est pas gérée.

### Fichiers de sortie

**-o** *nom*
:   Faire commencer les noms des fichiers de sortie par *nom*, qui peut
    contenir un dossier. Par défaut **output**.

**-od** *dossier*
:   Écrire les fichiers de sortie dans *dossier*, qui doit exister.

**-t** *nom*
:   Utiliser exactement ce nom pour le premier (et a priori seul) fichier de
    sortie. Active **-maxfiles 1**.

**-k**, **-k2**, **-k3**
:   Commencer les noms des fichiers de sortie par le nom du fichier
    d'entrée : nom de base seulement (**-k**), chemin complet mais pas comme
    un vrai chemin (**-k2**), ou chemin complet tel quel (**-k3**).
    Incompatible avec **-o**.

**-n**
:   Ne pas écraser les fichiers de sortie existants.

**-zip**
:   Écrire les fichiers de sortie dans un fichier ZIP plutôt que séparément.

**-tar**
:   Écrire les fichiers de sortie dans un fichier tar. Comme **-zip**, mais
    plus adapté aux gros fichiers. Incompatible avec **-tostdout**.

**-ta** *fichier*, **-arcfn** *fichier*
:   Nom de l'archive créée par **-zip** ou **-tar**. Par défaut
    *output.zip* ou *output.tar*.

**-ka**, **-ka2**, **-ka3**
:   Avec **-zip** ou **-tar**, commencer le nom de l'archive par le nom du
    fichier d'entrée (mêmes variantes que **-k**). Incompatible avec
    **-arcfn**.

**-extrlist** *fichier*
:   Créer aussi un fichier texte UTF-8 listant les noms des fichiers
    extraits. Utilisez **-opt extrlist:append** pour le compléter.

**-tostdout**
:   Écrire le fichier de sortie (ou le fichier ZIP) sur la sortie standard.
    Active **-msgstostderr**, et **-maxfiles 1** sans **-zip**.

**-maxfilesize** *n*
:   Ne pas écrire de fichier de plus de *n* octets (10 Gio par défaut). Si la
    limite est dépassée, tout le traitement s'arrête.

**-maxtotalsize** *n*
:   Ne pas écrire plus d'environ *n* octets au total (15 Gio par défaut).

**-nobom**
:   Ne pas ajouter de BOM aux fichiers UTF-8 produits par **deark**.

**-nodens**
:   Ne pas enregistrer le rapport d'aspect et la densité d'origine dans les
    images produites.

**-asciihtml**
:   Utiliser l'ASCII au lieu de l'UTF-8 dans les documents HTML produits.

**-nonames**
:   Rendre les noms des fichiers de sortie plus prévisibles, en n'utilisant
    pas les noms trouvés dans le fichier d'entrée.

**-modtime**
:   Utiliser les dates contenues dans le fichier d'entrée comme date de
    modification des fichiers de sortie (par défaut).

**-nomodtime**
:   Ne pas utiliser les dates contenues dans le fichier d'entrée comme date
    de modification des fichiers de sortie.

**-tsopts** *codes*
:   Codes de conservation des dates : **a** règle aussi les dates de création
    et d'accès ; **n** équivaut à **-nomodtime** ; **p** reprend les dates du
    fichier d'entrée pour les fichiers de sortie ; **z** (avec **-zip** ou
    **-tar**) reprend la date du fichier d'entrée pour l'archive.

**-opt** *module:option*=*valeur*
:   Options propres à un module ou à une fonction. Une option inconnue est
    ignorée sans message. Les options générales sont notamment
    **font:output=font|image**, **font:charsperrow=***n*,
    **font:tounicode=0|1**, **char:output=html|image**,
    **char:charwidth=8|9**, **archive:subdirs=0**,
    **archive:zipcmprlevel=***n*, **pngcmprlevel=***n*,
    **archive:timestamp=***n*, **archive:repro**, **keepdirentries=0|1**,
    **list:fileid=0|1**, **extrlist:append**, **extractexif**,
    **extract8bim**, **extractiptc**, **extractplist**, **execomp**,
    **atari:palbits=9|12|15**, **macrsrc=raw|as|ad|mbin**, **macmeta**,
    **riscos:appendtype** et **deflatecodec=native**.
    Les détails sont dans *readme.md* et *formats.txt* (en anglais).

### Messages

**-h**, **-?**, **-help**
:   Afficher l'aide. Avec **-m**, ou avec un nom de fichier, afficher l'aide
    d'un module précis.

**-version**
:   Afficher le numéro de version et d'autres informations de version.

**-license**
:   Afficher les conditions d'utilisation.

**-modules**
:   Afficher le nom des modules disponibles. Avec **-a**, lister tous les
    modules, y compris internes ou incomplets.

**-noinfo**
:   Ne pas afficher les messages d'information.

**-nowarn**
:   Ne pas afficher les avertissements.

**-q**
:   Ne pas afficher les messages d'information ni les avertissements.

**-d**, **-d2**, **-d3**, **-d4**
:   Afficher des informations techniques sur le contenu du fichier, de plus
    en plus détaillées.

**-dprefix** *msg*
:   Préfixe des lignes affichées par **-d**. Par défaut « DEBUG: ».

**-colormode** **none**|**auto**|**ansi**|**ansi24**
:   Utiliser des couleurs dans les informations de débogage (**none** par
    défaut). **ansi24** utilise aussi les couleurs 24 bits. **-color**
    équivaut à **-colormode auto**.

**-enc** **ascii**
:   N'afficher que des caractères ASCII dans la console. Par défaut, UTF-8.

**-msgstostderr**
:   Afficher tous les messages sur la sortie d'erreur au lieu de la sortie
    standard. À placer tôt sur la ligne de commande.

## CODE DE RETOUR

**deark** ne renvoie un code non nul que s'il n'a pas pu faire son travail,
par exemple à cause d'une erreur de lecture ou d'écriture, ou d'une erreur
fatale. Un fichier d'entrée mal formé donne en général un code nul, même si
un message d'erreur a été affiché.

## EXEMPLES

Convertir une image IFF Amiga en PNG :

    deark image.iff

Lister les fichiers d'une ancienne archive, puis les extraire dans un ZIP :

    deark -l archive.zoo
    deark -zip -ka archive.zoo

Extraire les fichiers dans un dossier séparé, en gardant le nom d'entrée :

    deark -od /tmp/sortie -k disque.adf

## FICHIERS

*/usr/share/doc/deark/readme.md.gz*
:   Description complète des options (en anglais).

*/usr/share/doc/deark/formats.txt.gz*
:   Liste des formats, des modules et de leurs options (en anglais).

*/usr/share/doc/deark/technical.md.gz*
:   Notes techniques sur les fichiers produits (en anglais).

## BOGUES

Signalez les bogues sur <https://github.com/jsummers/deark/issues>.

## VOIR AUSSI

<https://entropymine.com/deark/>

## AUTEURS

**deark** a été écrit par Jason Summers.

Cette page de manuel a été écrite pour le paquet Debian par Nicolas HOUDELOT
et Claude Opus 5.5, à partir du *readme.md* amont.

## COPYRIGHT

Copyright (C) 2016-2026 Jason Summers. Distributed under an MIT-style
(Expat) license. Some files in the *foreign* directory of the source code
have their own terms of use; see */usr/share/doc/deark/copyright*.
