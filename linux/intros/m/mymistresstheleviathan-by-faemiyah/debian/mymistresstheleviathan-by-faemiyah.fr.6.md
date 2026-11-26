% mymistresstheleviathan-by-faemiyah(6) My Mistress the Leviathan | Jeux et démos
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,Faemiyah
% 2026-11-26

# NOM
mymistresstheleviathan-by-faemiyah - lance My Mistress the Leviathan, une intro 80k de Faemiyah

# SYNOPSIS
**mymistresstheleviathan-by-faemiyah** [*options*]

# DESCRIPTION
My Mistress the Leviathan est une intro 80k sortie par Faemiyah en août
2016. Elle a fini 2e de la compétition « real wild » à l'Assembly 2016.
Elle a été faite pour l'Odroid C1+ (Linux).

Warma : animation, code additionnel, réalisation, graphismes, modèles.
Trilkk : code. Juippi : musique, synthétiseur.

L'intro démarre en plein écran à la résolution du bureau, sans changer de
mode vidéo. Elle est calculée à sa propre résolution (1280x720 par défaut)
puis agrandie à la taille de l'écran ou de la fenêtre, qui peut être
redimensionnée, avec des bandes noires qui conservent ses proportions.

# OPTIONS
**-w**, **\-\-window**
:   Démarre dans une fenêtre au lieu du plein écran.

**-r**, **\-\-resolution** *LARGEURxHAUTEUR* | *HAUTEURp*
:   Résolution de calcul, par exemple **1920x1080** ou **1080p**
    (largeur en 16:9).

**-d**, **\-\-developer**
:   Mode développeur : pas de musique, caméra libre, choix de la scène.

**-R**, **\-\-record**
:   Ne joue pas l'intro normalement : enregistre le son dans un fichier .wav
    et les images dans des fichiers .png, dans le dossier courant.

**-v**, **\-\-verbose**
:   Affiche des informations de débogage supplémentaires.

**-h**, **\-\-help**
:   Affiche l'aide et quitte.

# TOUCHES
**f**
:   Bascule entre plein écran et fenêtre.

**Échap**, **q**
:   Quitte. Fermer la fenêtre quitte aussi. En mode développeur, **q**
    descend la caméra à la place.

En mode développeur, **1** à **8** choisissent une scène et **0** revient à
la séquence normale, **w**, **a**, **s**, **d**, **e**, **q** déplacent la
caméra, le bouton gauche de la souris la fait tourner, **F1** et **F2**
changent le rendu des ombres.

# INFOS
https://www.pouet.net/prod.php?which=67930

https://github.com/faemiyah/faemiyah-demoscene_2016-08_80k-intro_my_mistress_the_leviathan

# BOGUES
Aucun bogue connu.

# AUTEURS
Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
