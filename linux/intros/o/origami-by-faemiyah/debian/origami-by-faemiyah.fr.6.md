% origami-by-faemiyah(6) Origami | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Faemiyah
% 2026-11-27

# NOM
**origami-by-faemiyah** - lance Origami, une intro 32k de Faemiyah

# SYNOPSIS
**origami-by-faemiyah** [**-f**] [**-d**] [**-r** *LARGEUR*x*HAUTEUR*] [**-fr** *LARGEUR*x*HAUTEUR*]

# DESCRIPTION
**Origami** est une intro 32k pour Linux sortie par Faemiyah en juillet 2005.
Elle a fini 3e de la compétition d'intros 64k combinée de l'Assembly 2005.

Code de Trilkk, code additionnel de Warma, musique de Juippi.

Lancée sans option, l'intro ouvre une boîte de dialogue GTK pour choisir la
résolution, la résolution des fractales, le plein écran et les touches de
débogage. Avec au moins une option, la boîte est sautée et l'intro démarre
dans une fenêtre, sauf si **-f** est donnée.

# OPTIONS
**-f**, **\--fullscreen**
:   Démarre en plein écran (par défaut : fenêtre).

**-d**, **\--debugkeys**
:   Active les touches de débogage (voir **TOUCHES**).

**-r**, **\--resolution** *LARGEUR*x*HAUTEUR*
:   Résolution du rendu, de 160x120 à 3840x2160 (par défaut : 800x600).

**-fr**, **\--fresolution** *LARGEUR*x*HAUTEUR*
:   Résolution des fractales calculées, de 160x120 à 1600x1200 (par défaut :
    512x384). Elle est réduite pour tenir dans la résolution du rendu et dans
    un tampon interne de 1024x768 pixels.

# TOUCHES
**Échap**, **q**
:   Quitte. Fermer la fenêtre quitte aussi.

**f**
:   Bascule entre plein écran et fenêtre. La fenêtre est redimensionnable :
    l'image garde son ratio, avec des bandes noires.

**Gauche**, **Droite**
:   Avec les touches de débogage seulement : recule ou avance.

**Espace**
:   Avec les touches de débogage seulement : affiche le temps courant sur la
    sortie standard.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=18347

# BOGUES
Aucun bogue connu.

# AUTEURS
Origami a été écrite par Trilkk, Warma et Juippi (Faemiyah).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT
Copyright (c) 2005, Faemiyah. Distribuée sous la licence BSD-3-Clause.
