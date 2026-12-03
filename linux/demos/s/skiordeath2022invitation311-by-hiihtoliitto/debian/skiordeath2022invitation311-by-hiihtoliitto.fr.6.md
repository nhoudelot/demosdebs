% skiordeath2022invitation311-by-hiihtoliitto(6) Version 1.0 | Manuel utilisateur de Ski or Death 2022 Invitation 3.11
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hiihtoliitto
% 2026-12-02

# NOM
**skiordeath2022invitation311-by-hiihtoliitto** - Ski or Death 2022 Invitation 3.11, démo de Hiihtoliitto

# SYNOPSIS
**skiordeath2022invitation311-by-hiihtoliitto** [*options*]

# DESCRIPTION
**Ski or Death 2022 Invitation 3.11** est la démo d'invitation de
Hiihtoliitto à la party Ski or Death 2022, sortie en 2021 et classée 6e
du concours de démos PC à la Deadline 2021. Elle tourne sur le moteur de
démos GrinderKit/Verso de Dahlia.

Sans option, une boîte de dialogue permet de choisir l'écran, la
résolution et la sortie audio.

# OPTIONS
**-w**, **\--window**
:   Mode fenêtré.

**-f**, **\--fullscreen-desktop**
:   Plein écran à la résolution du bureau (par défaut).

**-k**, **\--skipdialog**
:   Pas de boîte de dialogue : utilise les valeurs par défaut et les
    options données.

**-d**, **\--display** *ÉCRAN*
:   Numéro ou nom de l'écran, par exemple 0 ou « LG » (par défaut : 0).

**-D**, **\--displays**
:   Liste les écrans et quitte.

**-m**, **\--displaymode** *MODE*
:   Mode d'affichage, par exemple 0 ou « 1920x1080 @ 60hz » (sans effet
    avec **\--fullscreen-desktop**).

**-M**, **\--displaymodes**
:   Liste les modes d'affichage de l'écran choisi et quitte.

**-s**, **\--downscale** *RAPPORT*
:   Rapport de réduction de la résolution : 1:1, 1:2, 1:4 ou 1:8 (par
    défaut : 1:1).

**-a**, **\--audio** *PÉRIPHÉRIQUE*
:   Sortie audio, par exemple 0 ou « Built-in output » (par défaut :
    celle du système).

**-A**, **\--listaudio**
:   Liste les sorties audio et quitte.

**-U**, **\--muteaudio**
:   Coupe le son.

**-V**, **\--novsync**
:   Désactive la synchronisation verticale.

**-R**, **\--unrestrictedfps**
:   Ne limite pas le nombre d'images par seconde.

**-h**, **\--help**
:   Affiche l'aide et quitte.

# FICHIERS
*/usr/share/skiordeath2022invitation311-by-hiihtoliitto/*
:   Données de la démo : shaders, modèles, textures, polices, musique et
    chronologie en JavaScript.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=90093>

Code source : <https://gitlab.com/dahliazone/pc/hiihtoliitto/ski-or-death-2022-invitation-3.11-sp1>

# AUTEURS
Code de savupiippu ; musique et JavaScript de jorma ollila feat. Rob
Hubbard ; shaders de Hiihtopiällikkö, ruoetsalainen luukku,
murtomaalurkki et Michelangelo of Turtles.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
