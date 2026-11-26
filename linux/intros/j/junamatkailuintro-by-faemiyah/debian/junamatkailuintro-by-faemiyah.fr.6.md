% junamatkailuintro-by-faemiyah(6) Version 1.0+git20170414 | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-26

# NOM

junamatkailuintro-by-faemiyah - intro 64k de Faemiyah (Revision 2015)

# SYNOPSIS

**junamatkailuintro-by-faemiyah** [**-w**] [**-r** *LARGEURxHAUTEUR*] [**-d**] [**-R**]

**junamatkailuintro-by-faemiyah** **-h**

# DESCRIPTION

**Junamatkailuintro** est une intro 64k de Faemiyah (code : TheFlash et
Trilkk, musique et synthétiseur : collateralburger), écrite pour le Raspberry
Pi et présentée à la demoparty Revision 2015, où elle a pris la 11ᵉ place de
la compétition wild. Elle montre un voyage en train à travers un paysage de
« ville-jouet Casio » et dure environ deux minutes.

Par défaut, l'intro s'affiche en plein écran à la résolution du bureau.
L'image est calculée en 1280x720 puis mise à l'échelle de la fenêtre avec des
bandes noires : le format 16:9 est toujours respecté. La fenêtre peut être
redimensionnée librement.

# OPTIONS

**-w**, **\-\-window**
:   Démarre dans une fenêtre au lieu du plein écran.

**-r**, **\-\-resolution** *LARGEURxHAUTEUR*
:   Résolution de rendu, par exemple **1920x1080**. La forme *HAUTEURp*
    (par exemple **1080p**) choisit une résolution 16:9 de cette hauteur. En
    mode fenêtré, c'est aussi la taille initiale de la fenêtre. La valeur par
    défaut est **1280x720**.

**-d**, **\-\-developer**
:   Mode développeur : affiche le pointeur de la souris et permet de déplacer
    librement la caméra et de se déplacer dans le temps (voir **TOUCHES**).

**-R**, **\-\-record**
:   Ne joue pas l'intro normalement, mais écrit chaque image (50 par seconde)
    dans **tdf\_NNNN.png** et toute la bande son dans **tdf.raw** (PCM
    brut, 16 bits signés little-endian, stéréo, 44100 Hz) dans le dossier
    courant. Échap interrompt l'enregistrement.

**-h**, **\-\-help**
:   Affiche une courte aide et quitte.

# TOUCHES

**Échap**, **q**
:   Quitte. En mode développeur, **q** fait descendre la caméra.

**f**
:   Bascule entre plein écran et fenêtre.

Fermer la fenêtre quitte aussi l'intro.

En mode développeur (**-d**) seulement :

**w**, **s**, **a**, **d**
:   Déplacent la caméra vers l'avant, l'arrière, la gauche et la droite.

**e**, **q**
:   Font monter et descendre la caméra.

**Maj**
:   Accélère le déplacement tant qu'elle est enfoncée.

**Alt** gauche, **Alt** droite (**AltGr**)
:   Recule ou avance dans le temps tant qu'elle est enfoncée.

**Espace**
:   Affiche la position de la caméra sur la sortie standard.

**Bouton gauche de la souris**
:   Maintenir et déplacer pour regarder autour de soi.

# FICHIERS

*tdf.raw*, *tdf_NNNN.png*
:   Écrits dans le dossier courant, uniquement avec **\-\-record**.

# BOGUES

L'aide affichée par **-h** indique que **\-\-record** enregistre le son dans
un fichier .wav ; il est en réalité écrit en PCM brut dans *tdf.raw*.

# VOIR AUSSI

<https://www.pouet.net/prod.php?which=65374>,
<https://github.com/faemiyah/faemiyah-demoscene_2015-04_64k-intro_junamatkailuintro>

# AUTEURS

Junamatkailuintro a été réalisée par Faemiyah : TheFlash et Trilkk (code) et
collateralburger (musique et synthétiseur).

Le portage SDL2, la bascule plein écran et la fenêtre redimensionnable ont été
ajoutés pour le paquet Debian par Nicolas HOUDELOT <nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Copyright (c) 2015, Faemiyah. Distribué sous la licence BSD à 3 clauses.
