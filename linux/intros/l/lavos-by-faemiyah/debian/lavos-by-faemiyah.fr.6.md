% lavos-by-faemiyah(6) Manuel utilisateur de Lavos
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-26

# NOM
**lavos-by-faemiyah** - la commande qui lance Lavos, une intro 16k de Faemiyah

# SYNOPSIS
**lavos-by-faemiyah** [*OPTION*]...

# DESCRIPTION
Lavos est une intro 16k de Faemiyah, sortie en mars 2014 à la Tokyo Demo
Fest, où elle a fini 1re de la compétition wild. Elle a été écrite pour
FreeBSD-ia32 ; les portages Linux et Windows ne tiennent pas dans 16 Ko.

Matti Henttonen (collateralburger) : synthétiseur et musique.\
Vantte Kilappa (Warma) : code de la forme « Lavos ».\
Tatu Kilappa (Trilkk) : tout le reste du code.

Cette version est compilée depuis les sources, avec SDL2. L'image est
calculée à la résolution choisie (1280x720 par défaut), puis affichée en
gardant son ratio, en plein écran et quand la fenêtre est redimensionnée,
avec des bandes noires autour.

# TOUCHES
**Échap**, **q**
:   Quitter. Fermer la fenêtre quitte aussi. En mode développeur, **q**
    fait descendre la caméra.

**f**
:   Basculer entre le plein écran et la fenêtre.

# OPTIONS
**-d**, **\-\-developer**
:   Mode développeur : pas de musique, caméra libre. **w**, **a**, **s**,
    **d**, **e** et **q** déplacent la caméra, la souris avec le bouton
    gauche enfoncé la fait tourner, **Maj** accélère, **1** à **5**
    choisissent l'effet et **Alt** avance ou recule dans le temps.

**-R**, **\-\-record**
:   Ne pas jouer l'intro normalement : enregistrer le son en données
    brutes et chaque image dans un fichier PNG, dans le dossier courant.

**-r**, **\-\-resolution** *LARGEUR*x*HAUTEUR*
:   Calculer l'intro à cette résolution, par exemple **1920x1080**.
    Par défaut : **1280x720**.

**-w**, **\-\-window**
:   Démarrer dans une fenêtre au lieu du plein écran. La fenêtre peut
    être redimensionnée.

**-h**, **\-\-help**
:   Afficher une courte aide et quitter.

# FICHIERS
*lavos.raw*, *lavos_NNNN.png*
:   Son et images écrits dans le dossier courant avec **\-\-record**.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=62833

https://github.com/faemiyah/faemiyah-demoscene_2014-03_16k-intro_lavos

# AUTEURS
Lavos a été écrite par collateralburger, Warma et Trilkk, de Faemiyah.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT
Copyright (c) 2014, Faemiyah. Distributed under the BSD-3-Clause license.
