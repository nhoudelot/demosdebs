% mp3gain(1) Version 1.6.2 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Stefan Fritsch
% 2026-11-22

## NOM

**mp3gain** - normalise le volume de fichiers mp3 sans perte, par analyse statistique

## SYNOPSIS

**mp3gain** [*options*] *fichier* [*fichier2* ...]

**mp3gain** **-h**|**-?** [**wrap**]

**mp3gain** **-v**

## DESCRIPTION

**mp3gain** analyse et ajuste des fichiers mp3 pour qu'ils aient tous le même
volume.

**mp3gain** ne se contente pas de normaliser le niveau de crête, comme
beaucoup de normaliseurs. Il fait une analyse statistique (algorithme
ReplayGain) pour déterminer le volume réellement perçu par l'oreille humaine.
Les modifications de **mp3gain** sont entièrement sans perte : le programme
ajuste directement le fichier mp3, sans le décoder ni le réencoder.

**mp3gain** peut écrire le changement de gain directement dans les données
encodées. L'ajustement fonctionne alors avec tous les lecteurs mp3, sans
qu'ils aient à gérer une étiquette particulière. Ce mode est activé par l'une
des options **-r**, **-a**, **-g** ou **-l**. Les informations d'annulation
sont enregistrées dans une étiquette : la modification peut être annulée avec
**-u**.

Sans ces options, **mp3gain** analyse seulement les fichiers, affiche les
changements de gain recommandés et les enregistre dans une étiquette.
L'étiquette est écrite au format APEv2 (par défaut) ou au format ID3v2 (avec
**-s i**). Les lecteurs qui gèrent ReplayGain peuvent l'utiliser. Pour
afficher seulement le changement recommandé, sans modifier les fichiers,
utilisez **-s s**.

Quand plusieurs fichiers sont donnés, ils sont aussi analysés comme un album
(sauf avec **-e**).

Le gain change par pas de 1,5 dB (une unité de « gain mp3 »).

## OPTIONS

Chaque option doit être un argument séparé : écrivez **-d 2.5** et non
**-d2.5**, et **-r -k** plutôt que **-rk**. Les options ne tiennent pas
compte de la casse, sauf **-t** et **-T**.

**-a**
:   Applique automatiquement le gain d'album. Les fichiers viennent tous du
    même album : un seul changement de gain est appliqué à tous les fichiers.
    Leur volume relatif ne change pas, mais le volume moyen de l'album est
    normalisé.

**-c**
:   Ignore l'avertissement d'écrêtage lors de l'application du gain. Sans
    cette option, **mp3gain** s'arrête et demande confirmation avant
    d'appliquer à un fichier un changement de gain qui pourrait l'écrêter.

**-d** *n*
:   Modifie le gain suggéré en dB du nombre décimal *n*.

**-e**
:   Saute l'analyse d'album, même si plusieurs fichiers sont donnés.

**-f**
:   Considère que le fichier est un fichier MPEG 2 Layer III (ne cherche pas
    les fichiers Layer I ou Layer II mal nommés).

**-g** *i*
:   Applique le gain *i* (par pas de 1,5 dB) sans faire d'analyse.

**-h**, **-?** [**wrap**]
:   Affiche le résumé des options et quitte. Avec **wrap**, explique d'abord
    ce que fait l'option **-w**.

**-k**
:   Diminue automatiquement le gain de piste ou d'album pour que le son ne
    soit pas écrêté.

**-l** *canal* *i*
:   Applique le gain *i* au seul canal *canal* (**0** pour le canal gauche,
    **1** pour le canal droit) sans faire d'analyse. Ne fonctionne qu'avec
    des fichiers stéréo, pas avec des fichiers en joint stereo.

**-m** *i*
:   Modifie le gain mp3 suggéré de l'entier *i*.

**-o**
:   Affiche le résultat sous forme de liste délimitée par des tabulations,
    facile à importer dans une base de données.

**-p**
:   Conserve la date de modification d'origine du fichier.

**-q**
:   Mode silencieux : aucun message d'état.

**-r**
:   Applique automatiquement le gain de piste (tous les fichiers ont le même
    volume).

**-s c**
:   Vérifie seulement les informations enregistrées dans l'étiquette (aucun
    autre traitement).

**-s d**
:   Supprime les informations enregistrées dans l'étiquette (aucun autre
    traitement).

**-s s**
:   Ignore les informations de l'étiquette : ne lit ni n'écrit d'étiquette.

**-s r**
:   Force un nouveau calcul : ne lit pas les informations de l'étiquette.

**-s u**
:   Force la mise à jour des informations de l'étiquette, même si elles
    semblent à jour.

**-s i**
:   Utilise une étiquette ID3v2 pour les informations de gain. Si le fichier
    contient des données de gain au format APEv2, elles sont converties en
    ID3v2.

**-s a**
:   Utilise une étiquette APEv2 pour les informations de gain (par défaut).

**-t**
:   Écrit le mp3 modifié dans un fichier temporaire, puis remplace le
    fichier d'origine par celui-ci (par défaut).

**-T**
:   Modifie directement les octets du fichier d'origine (contraire de
    **-t**).

**-u**
:   Annule les modifications faites par **mp3gain** (d'après les
    informations de l'étiquette).

**-v**
:   Affiche le numéro de version et quitte.

**-w**
:   « Enroule » le changement de gain si gain+changement > 255 ou
    gain+changement < 0 (voir **L'OPTION WRAP** plus bas).

**-x**
:   Cherche seulement l'amplitude maximale du fichier.

Si vous indiquez à la fois **-r** et **-a**, seule la dernière option est
prise en compte.

## L'OPTION WRAP

Le champ « global gain » que modifie **mp3gain** est un entier non signé sur
8 bits : ses valeurs possibles vont de 0 à 255. La plupart des fichiers mp3
ne dépassent pas 230 : le gain peut donc être augmenté de 37 dB sans
problème.

Le problème se situe en bas de l'échelle. Certains encodeurs créent des
trames silencieuses dont le gain global vaut 0. Autrefois, quand le gain
passait sous 0, **mp3gain** l'enroulait simplement jusqu'à 255. Mais quelques
encodeurs créent des trames de gain 0 qui contiennent quand même du son : si
l'on baisse le gain d'un tel fichier, le gain global devient soudain énorme,
et le fichier peut produire un bref claquement très fort.

Par défaut, **mp3gain** n'enroule donc pas les changements de gain :

1. Si le changement de gain fait passer le gain global d'une trame sous 0,
   le gain global est mis à 0.
2. Si le changement de gain fait passer le gain global d'une trame au-dessus
   de 255, le gain global est mis à 255.
3. Si le gain global d'une trame vaut déjà 0, il n'est pas modifié, même si
   le changement de gain est positif.

Pour retrouver l'ancien comportement, utilisez l'option **-w**.

## EXEMPLES

Analyser un album et enregistrer le résultat dans des étiquettes APEv2 :

    mp3gain *.mp3

Donner le même volume à chaque fichier, en baissant le gain si nécessaire
pour éviter l'écrêtage :

    mp3gain -r -k *.mp3

Normaliser un album entier en gardant le volume relatif des pistes :

    mp3gain -a -k *.mp3

Annuler les modifications :

    mp3gain -u *.mp3

## CODE DE RETOUR

**0** si tous les fichiers ont été traités, **1** en cas d'erreur.

## BOGUES

Seuls les fichiers MPEG Layer III sont gérés. Les débits « free format » ne
sont pas gérés.

## VOIR AUSSI

**aacgain**(1), **mpg123**(1)

La spécification ReplayGain : <https://wiki.hydrogenaud.io/index.php?title=ReplayGain_specification>

Site web : <https://mp3gain.sourceforge.net/>

## AUTEURS

**mp3gain** a été écrit par Glen Sawyer, avec le code d'analyse ReplayGain
de David Robinson.

La première page de manuel a été écrite par Stefan Fritsch pour Debian.
Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

## COPYRIGHT

Copyright (C) 2001-2009 Glen Sawyer.

This library is free software; you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published by the
Free Software Foundation; either version 2.1 of the License, or (at your
option) any later version.
