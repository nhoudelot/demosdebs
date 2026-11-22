% flif(1) Version 0.4 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Jon Sneyers
% 2026-11-22

## NOM

**flif**, **gif2flif**, **apng2flif** - convertir des images depuis ou vers le format FLIF

## SYNOPSIS

**flif** [*OPTION*]... [**-d**] *entrée.flif* *fichier_sortie*

**flif** [*OPTION*]... [**-e**] *fichier_entrée*... *sortie.flif*

**flif** [*OPTION*]... [**-t**] *entrée.flif* *sortie.flif*

**flif** **-i** *entrée.flif*...

**gif2flif** *entrée.gif* [*sortie.flif* [*options-flif*]]

**apng2flif** *entrée.png* [*sortie.flif* [*options-flif*]]

## DESCRIPTION

**flif** encode et décode des images au format **Free Lossless Image
Format** (FLIF). Les formats d'entrée et de sortie peuvent être PNG, PAM,
PNM (PPM, PGM, PBM) ou FLIF. Les métadonnées peuvent être extraites ou
insérées au moyen de fichiers d'entrée ou de sortie portant une extension
particulière : profils de couleur ICC (extension *.icc*), métadonnées Exif
(extension *.exif*) ou XMP (extension *.xmp*).

**flif** déduit automatiquement l'action (encodage, décodage ou
transcodage) d'après le nom et le contenu des fichiers. Les indicateurs
**-e** (encodage), **-d** (décodage) et **-t** (transcodage) sont
facultatifs et peuvent être omis sans risque. L'extension du fichier de
sortie (le dernier argument) détermine le format d'image utilisé.

Le nom spécial **-** désigne l'entrée ou la sortie standard, selon sa
position. Dans ce cas, l'action doit être indiquée explicitement, et seuls
les formats FLIF et PAM/PNM sont pris en charge. Par exemple,
**flif -e - -** encode un fichier PPM lu sur l'entrée standard en un
fichier FLIF écrit sur la sortie standard ;
**flif -e entrée.ppm - | flif -d - sortie.png** est une manière très lente
de convertir un fichier PPM en PNG.

**gif2flif** convertit un GIF animé en fichier FLIF animé. C'est un script
qui appelle **flif** et la commande **convert**(1) d'ImageMagick, laquelle
extrait les images et leurs délais. **apng2flif** fait de même pour un PNG
animé (APNG), au moyen d'**apngdis**(1). Si *sortie.flif* est omis, le
fichier de sortie prend le nom du fichier d'entrée. Les *options-flif*
supplémentaires sont transmises à **flif**. Les deux scripts écrivent leurs
images temporaires dans le dossier courant.

Le format FLIF n'est plus développé : l'amont le considère comme remplacé
par JPEG XL (voir **cjxl**(1) et **djxl**(1) dans le paquet
*libjxl-tools*), et **flif** affiche un avertissement à ce sujet.

## OPTIONS

### Options générales

**-h**, **\--help**
:   Afficher l'aide et quitter. Combinée avec **-v**, elle décrit aussi les
    fonctions avancées (**-hvv** affiche toutes les options).

**-v**, **\--verbose**
:   Augmenter la verbosité. Par défaut, **flif** n'affiche rien (sauf en cas
    de problème). Chaque **-v** supplémentaire produit davantage de
    messages. Les messages normaux vont sur la sortie standard, les erreurs
    sur la sortie d'erreur. Si le fichier de sortie est **-** (sortie
    standard), tous les messages vont sur la sortie d'erreur.

**-V**, **\--version**
:   Augmenter la verbosité de trois niveaux d'un coup, ce qui affiche aussi
    la bannière de version et la mention de copyright.

**-o**, **\--overwrite**
:   Par défaut, **flif** n'écrase pas les fichiers existants. Cette option
    l'oblige à écraser le fichier de sortie.

**-c**, **\--no-crc**
:   Un fichier FLIF peut contenir un CRC qui permet de vérifier
    l'intégrité des données. Par défaut, le CRC est vérifié au décodage et
    ajouté à l'encodage (sauf pour les images minuscules). Avec cette
    option, le CRC n'est ni vérifié au décodage, ni ajouté à l'encodage.

**-p**, **\--no-color-profile**
:   Un fichier FLIF peut contenir un profil de couleur ICC. Lors d'une
    conversion depuis ou vers PNG, le profil est copié s'il existe. Cette
    option oblige l'encodeur ou le décodeur à le supprimer.

**-m**, **\--no-metadata**
:   Un fichier FLIF peut contenir des métadonnées (Exif et/ou XMP). Cette
    option oblige l'encodeur ou le décodeur à les supprimer.

**-k**, **\--keep-palette**
:   Par défaut, FLIF lit et écrit les fichiers PNG comme des images RGB(A),
    en convertissant les palettes internes si nécessaire.

    À l'encodage, cette option conserve la palette d'une image PNG8. C'est
    utile si l'ordre de la palette existante est particulièrement bon. Sans
    cette option, l'encodeur utiliserait probablement quand même une
    palette, mais sans doute dans un autre ordre.

    Au décodage vers PNG, cette option produit une image PNG8 à palette si
    le fichier FLIF utilise une palette en interne (et si cette palette est
    compatible avec le format PNG : 256 couleurs au plus, RGB ou RGBA, mais
    pas une palette RGB avec un canal alpha indépendant).

    Dans les deux cas, cette option évite la conversion depuis ou vers
    RGBA : elle peut être un peu plus rapide et consomme nettement moins de
    mémoire.

### Actions

**-d**, **\--decode**
:   Décoder un fichier FLIF.

**-e**, **\--encode**
:   Encoder une ou plusieurs images en un fichier FLIF.

**-t**, **\--transcode**
:   Transcoder un fichier FLIF en un autre fichier FLIF, par exemple avec
    d'autres réglages d'encodage. Les options de décodage et d'encodage
    peuvent être combinées.

**-i**, **\--identify**
:   Ne pas décoder entièrement le fichier FLIF : décoder seulement son
    en-tête et afficher quelques informations comme les dimensions et la
    profondeur de couleur. Plusieurs fichiers d'entrée peuvent être donnés
    avec cette option.

### Options de décodage

Pour décoder une image FLIF, le nom du fichier de sortie doit avoir l'une
des extensions suivantes :

*.png*
:   Portable Network Graphics (PNG).

*.pnm*
:   Portable anymap (PNM). Si l'image FLIF a de la transparence (canal
    alpha), celle-ci est perdue. Une image en niveaux de gris produit un PGM
    (P5), sinon un PPM (P6) est produit.

*.pam*
:   Portable arbitrary map (PAM). Si l'image FLIF a un canal alpha, un PAM
    (P7) est produit ; sinon un PPM (P6) ou un PGM (P5).

*.rggb*
:   Format non standard qui représente une image brute d'appareil photo
    avec des données RGGB (données brutes du capteur Bayer). C'est en fait
    une image PGM telle que la produit **dcraw -E -4**.

*.icc*, *.exif*, *.xmp*
:   Enregistrer seulement le profil de couleur ICC, les métadonnées Exif ou
    les métadonnées XMP, s'il y en a.

Le nom de sortie spécial **null:** peut aussi être utilisé quand l'image
décodée n'a pas besoin d'être enregistrée, par exemple pour vérifier
l'intégrité d'une image FLIF ou mesurer le temps de décodage.

**-q**, **\--quality**=*POURCENTAGE*
:   FLIF est un format sans perte, mais il permet un « décodage avec
    perte » (chargement progressif), où seul le début du fichier est lu,
    comme pour une image FLIF partiellement téléchargée. La valeur par
    défaut est **-q100** (décodage sans perte). Le pourcentage correspond à
    la proportion minimale de sous-pixels à décoder.

    Cette option est surtout efficace sur les fichiers FLIF entrelacés. Sur
    un fichier non entrelacé, le pourcentage correspond à la proportion de
    canaux de couleur à décoder : sur une image RGB (avec la transformation
    YCoCg par défaut), **-q33** ou moins donne une image à peu près en
    niveaux de gris (Y seul), les valeurs de 34 à 66 une image en couleur
    avec seulement le canal de chrominance orange-bleu (Y et Co), et les
    valeurs au-delà de 67 un décodage sans perte (Y, Co et Cg).

**-s**, **\--scale**=*FACTEUR*
:   Décoder seulement une version réduite de l'image. Pour une image de
    *largeur* x *hauteur* pixels, l'image de sortie fait *largeur*/*FACTEUR*
    x *hauteur*/*FACTEUR* pixels. Seules les puissances de deux (1, 2, 4, 8,
    16, 32...) sont acceptées ; la valeur par défaut est **-s1**. L'image
    réduite perd de la qualité de deux façons : les sous-pixels sont
    sous-échantillonnés et non moyennés (ce qui peut créer du crénelage), et
    seuls les canaux alpha et de luminance sont décodés à la pleine
    résolution réduite, les canaux de chrominance étant encore plus
    sous-échantillonnés. Cette option n'agit que sur les fichiers FLIF
    entrelacés.

**-r**, **\--resize**=*LARGEUR*[**x***HAUTEUR*]
:   Choisir automatiquement un facteur de réduction pour que l'image décodée
    tienne dans un rectangle de *LARGEUR* sur *HAUTEUR* pixels. L'image
    obtenue peut être nettement plus petite : les proportions sont
    respectées, et seuls des facteurs puissances de deux sont utilisés. Si
    *HAUTEUR* est omise, elle est égale à *LARGEUR*. Pour obtenir une image
    de bonne qualité aux dimensions exactes, choisissez avec **\--resize**
    une taille au moins deux fois plus grande que la cible, puis réduisez
    l'image avec un autre outil. Cette option n'agit que sur les fichiers
    FLIF entrelacés.

**-f**, **\--fit**=*LARGEUR***x***HAUTEUR*
:   Décoder avec le facteur de réduction choisi pour un rectangle environ
    deux fois plus grand que *LARGEUR* sur *HAUTEUR* (comme le ferait
    **-r**), puis réduire le résultat à exactement *LARGEUR* sur *HAUTEUR*
    pixels.

**-b**, **\--breakpoints**
:   Afficher les points de coupure (positions de troncature) d'un fichier
    FLIF entrelacé pour des troncatures aux échelles 1:8, 1:4 et 1:2. Cette
    option implique **-d**. Si seul le fichier d'entrée est donné, rien
    n'est écrit.

### Options d'encodage

Pour encoder une image en FLIF, les fichiers d'entrée peuvent être dans
l'un des formats pris en charge par le décodeur : PNG, PAM ou PNM. Le
transcodage de FLIF vers FLIF est aussi possible, ce qui peut servir avec
des réglages d'encodage différents de ceux par défaut.

Si le fichier d'entrée contient des métadonnées Exif/XMP ou un profil de
couleur ICC, ils sont repris dans le fichier FLIF, sauf si **-m**
(métadonnées) et/ou **-p** (profil de couleur) sont indiqués. Des
métadonnées peuvent aussi être ajoutées explicitement en donnant des
fichiers d'entrée d'extension *.exif*, *.xmp* et/ou *.icc*.

Toutes les options d'encodage sont facultatives : les valeurs par défaut
sont censées convenir. Si le décodage progressif ne vous sert pas, **-N**
peut être une bonne idée ; pour le reste, il est conseillé de garder les
réglages par défaut, car toutes ces options peuvent facilement dégrader la
compression.

**-E**, **\--effort**=*EFFORT*
:   Effort consacré à la compression, sur une échelle de 0 (presque aucun
    effort) à 100 (beaucoup d'effort). La valeur par défaut est **-E60**.
    Les valeurs intéressantes à essayer sont 0, 5, 10, 20, 30, 60, 80 et
    100. Une valeur plus haute prend toujours plus de temps, mais ne donne
    pas toujours un fichier plus petit ; l'écart de taille entre **-E10** et
    **-E100** est en général faible. Cette option ne remplace pas une
    optimisation par force brute : même avec **-E100**, un seul encodage est
    effectué.

**-I**, **\--interlace**
:   Produire une image entrelacée (progressive). C'est le réglage par
    défaut, sauf pour les très petites images (moins de 10 000 pixels).

**-N**, **\--no-interlace**
:   Produire une image non entrelacée (par lignes). Les fichiers non
    entrelacés sont souvent un peu plus petits, mais ils ne peuvent pas être
    décodés progressivement.

**-Q**, **\--lossy**=*QUALITÉ*
:   Modifier l'image avant de l'encoder pour qu'elle se compresse mieux.
    *QUALITÉ* est la qualité voulue : 100 signifie sans perte (valeur par
    défaut) et 0 avec beaucoup de pertes. Les valeurs négatives sont
    acceptées pour des pertes encore plus fortes.

**-U**, **\--adaptive**
:   Encodage avec pertes adaptatif, à utiliser avec **-Q**. La deuxième
    image d'entrée est une carte de saillance : une image en niveaux de gris
    de mêmes dimensions que l'image d'entrée, où le noir signifie avec
    pertes (la perte maximale dépend de **-Q**), le blanc sans perte, et les
    valeurs intermédiaires des niveaux de perte intermédiaires. Par
    exemple : **flif -Q50 -U entrée.png carte-saillance.png sortie.flif**.

**-K**, **\--keep-invisible-rgb**
:   Par défaut, les pixels entièrement transparents ont des valeurs RGB
    indéfinies dans une image FLIF. Avec cette option, les valeurs RGB
    cachées derrière A=0 sont conservées. Dans de rares cas, la compression
    s'en trouve améliorée.

### Options d'encodage avancées

Ces options règlent à la main des paramètres de l'encodeur, pour tenter
d'obtenir une compression un peu meilleure.

**-P**, **\--max-palette-size**=*NB_COULEURS*
:   Par défaut, **flif** utilise une palette si l'image a moins de 512
    couleurs distinctes ; cette option change ce seuil. **-P0** désactive la
    palette. Si *NB_COULEURS* est négatif, la palette n'est pas triée et les
    couleurs sont ajoutées dans leur ordre d'apparition ; la taille maximale
    est alors la valeur absolue de *NB_COULEURS*. Une palette de plus de 512
    couleurs empêche les décodeurs FLIF simples (8 bits seulement) de lire
    le fichier.

**-A**, **\--force-color-buckets**
:   Forcer la transformation Color_Buckets, sauf si l'image est en niveaux
    de gris ou utilise une palette (pour utiliser Color_Buckets au lieu
    d'une palette, utilisez **-AP0**).

**-B**, **\--no-color-buckets**
:   Désactiver la transformation Color_Buckets.

**-C**, **\--no-channel-compact**
:   Désactiver la transformation Channel_Compact, qui réduit le domaine de
    chaque canal pour éliminer les valeurs inutilisées.

**-Y**, **\--no-ycocg**
:   Désactiver la transformation de couleur YCoCg ; G(R-G)(B-G) est alors
    utilisé.

**-W**, **\--no-subtract-green**
:   Désactiver à la fois YCoCg et la soustraction du vert (GRB).

**-G**, **\--guess**=*MÉTHODE*[*MÉTHODE*]...
:   Prédicteur de pixels du FLIF entrelacé, pour chaque plan (Y, Co, Cg,
    alpha, lookback). **0** utilise la moyenne du haut et du bas (ou de la
    gauche et de la droite), **1** la médiane des gradients et de la
    prédiction **0**, **2** la médiane des voisins, **?** choisit l'un de
    ceux-ci par heuristique (valeur par défaut), et **X** utilise des
    prédicteurs différents pour chaque plan et niveau de zoom (en général
    une mauvaise idée). Les plans non précisés utilisent le prédicteur de Y.
    Par exemple, **-G0?2** utilise le prédicteur 0 pour Y, un choix
    automatique pour Co, le prédicteur 2 pour Cg et 0 pour l'alpha. Pour les
    photographies, **-G0** donne souvent de meilleurs résultats ; pour les
    dessins au trait, **-G1** ou **-G2**.

**-H**, **\--invisible-guess**=*MÉTHODE*
:   Prédicteur (0, 1 ou 2, comme pour **-G**) qui définit les valeurs RGB
    des pixels invisibles (A=0) dans un FLIF entrelacé avec canal alpha,
    quand **-K** n'est pas utilisé. La valeur par défaut est **-H2**.

**-J**, **\--chroma-subsample**
:   Tronquer les canaux de chrominance pour obtenir un sous-échantillonnage
    semblable au 4:2:0 du JPEG. Cette option entraîne des pertes.

**-R**, **\--maniac-repeats**=*NB_ITÉRATIONS*
:   Nombre d'itérations d'apprentissage des arbres MANIAC (0 à 20 ; par
    défaut **-R2**). **-R3** à **-R5** donnent souvent des fichiers un peu
    plus petits, au prix d'un encodage plus long ; **-R0** encode vite sans
    arbre MANIAC.

**-T**, **\--maniac-threshold**=*BITS*
:   Seuil de division lors de la croissance des arbres MANIAC, en bits
    économisés (par défaut **-T40**). Une valeur plus basse donne des arbres
    plus grands, une valeur plus haute des arbres plus petits.

**-D**, **\--maniac-divisor**=*DIV*
:   Diviseur appliqué aux compteurs des nœuds internes après
    l'apprentissage (par défaut **-D30**).

**-M**, **\--maniac-min-size**=*TAILLE*
:   Seuil d'élagage des arbres MANIAC après l'apprentissage (par défaut
    **-M50**).

**-X**, **\--chance-cutoff**=*SEUIL*
:   Probabilité minimale du codeur entropique, en *SEUIL*/4096 (1 à 128 ;
    par défaut **-X2**). Essayez **-X1** pour une image très prévisible, ou
    une valeur plus haute comme **-X20** pour une image bruitée.

**-Z**, **\--chance-alpha**=*ALPHA*
:   Facteur d'atténuation qui règle la vitesse d'adaptation des
    probabilités (2 à 128 ; par défaut **-Z19**).

### Options d'animation

Si plusieurs fichiers d'entrée sont donnés, un fichier FLIF animé est
produit, chaque image d'entrée formant une image de l'animation. Toutes les
images d'entrée doivent avoir exactement les mêmes dimensions, le même
nombre de canaux et la même profondeur de couleur. Les fichiers d'entrée
peuvent être listés, donnés sous forme de motif du shell (*image\*.png*)
ou de motif à la **printf**(3).

Au décodage d'une animation, les fichiers de sortie sont nommés
*nom***-000***.ext*, *nom***-001***.ext*, etc. Un nom de sortie à la
**printf**(3) peut être donné à la place, par exemple
*image***%02X***.png*.

**-F**, **\--frame-delay**=*DÉLAI*[,*DÉLAI*]...
:   Temps entre deux images, en millisecondes (par défaut **-F100**, soit
    10 images par seconde). Si plusieurs délais sont donnés, chacun est la
    durée d'une image ; le dernier est répété pour les images restantes.

**-L**, **\--max-frame-lookback**=*NB_IMAGES*
:   Nombre maximal d'images précédentes dont la transformation
    Frame_Lookback peut réutiliser des pixels (par défaut **-L1**). **-L0**
    la désactive.

**-S**, **\--no-frame-shape**
:   Désactiver la transformation Frame_Shape.

## CODE DE RETOUR

**0**
:   Succès, ou aide affichée.

**1**
:   Valeur d'option invalide, fichier de sortie manquant ou nom de fichier
    non pris en charge.

**2**
:   L'image n'a pas pu être lue, encodée ou écrite.

**3**
:   Le fichier FLIF n'a pas pu être décodé.

**4**
:   Une image de sortie existe déjà et **-o** n'a pas été indiqué.

## EXEMPLES

**flif image.png image.flif**
:   Encoder le fichier PNG *image.png* en *image.flif*.

**flif image.ppm profil.icc image.flif**
:   Encoder *image.ppm* avec le profil de couleur ICC *profil.icc*.

**flif image-\*.png -F40 -L10 animation.flif**
:   Encoder une suite de fichiers PNG en une animation à 25 images par
    seconde, avec un lookback de 10 images.

**flif -q50 animation.flif image_décodée.pam**
:   Décoder une animation à la qualité 50 % vers *image_décodée-000.pam*,
    *image_décodée-001.pam*, etc.

**flif -i image.flif**
:   Afficher les dimensions et la profondeur de couleur d'*image.flif*.

**gif2flif animation.gif**
:   Convertir *animation.gif* en *animation.flif*.

## BOGUES

FLIF n'est plus développé par l'amont. Les bogues peuvent encore être
signalés sur <https://github.com/FLIF-hub/FLIF/issues>.

## VOIR AUSSI

**viewflif**(1), **convert**(1), **apngdis**(1), **cjxl**(1), **djxl**(1),
**png**(5), **pnm**(5), **pam**(5), **dcraw**(1)

<https://flif.info/>

## AUTEURS

**flif** a été écrit par Jon Sneyers et Pieter Wuille, avec les
contributions de nombreuses autres personnes.

La page de manuel d'origine a été écrite par Jon Sneyers. Cette page de
manuel a été écrite par Claude Opus 5.5 <noreply@anthropic.com> pour le
paquet Debian, d'après la page d'origine et le code du programme, et relue
par Nicolas HOUDELOT <nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2010-2021 Jon Sneyers et Pieter Wuille.

The **flif** tool is free software: you can redistribute it and/or modify
it under the terms of the GNU Lesser General Public License as published
by the Free Software Foundation, either version 3 of the License, or (at
your option) any later version.
