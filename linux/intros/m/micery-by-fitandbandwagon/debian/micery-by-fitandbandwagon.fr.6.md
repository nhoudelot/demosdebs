% micery-by-fitandbandwagon(6) Micery | Jeux et démos
% Nicolas HOUDELOT (nicolas@demosdebs.org),Claude Opus 5.5,Fit and Bandwagon
% 2026-11-26

# NOM
micery-by-fitandbandwagon - lance Micery, une démo de Fit et Bandwagon

# SYNOPSIS
**micery-by-fitandbandwagon** [**-w**] [*largeur* *hauteur*]

# DESCRIPTION
Micery est une démo sortie par Fit et Bandwagon en janvier 2004.
Elle a fini 2e de la compétition « dynamic demo » à The Alternative Party 2004.

NF/Bandwagon : code 3D, algorithmes de déplacement, musique
Marq/Fit     : chargeur wavefront, synthétiseur logiciel, modèles

La démo démarre en plein écran, à la résolution du bureau. L'image en 4:3
n'est jamais étirée : des bandes noires remplissent le reste de l'écran ou de
la fenêtre, qui peut être redimensionnée.

# OPTIONS
**-w**
:   Démarre dans une fenêtre au lieu du plein écran. Ce doit être le premier
    argument.

*largeur* *hauteur*
:   Taille de la fenêtre, 800x600 par défaut (par exemple **-w 1024 768**).
    En plein écran, la démo utilise la taille du bureau.

# TOUCHES
**f**
:   Bascule entre plein écran et fenêtre.

**Échap**, **q**
:   Quitte : les souris quittent d'abord l'écran ; un second appui quitte
    immédiatement. Fermer la fenêtre quitte aussi.

# FICHIERS
*/usr/share/micery-by-fitandbandwagon/data/*
:   Modèles, police et trajets des souris de la démo.

# INFOS
https://www.pouet.net/prod.php?which=11369

Créée sous Linux et Mac OS X avec des outils libres comme GCC, gmake, FTE,
RCS et Wings 3D. SDL gère les particularités de chaque plate-forme, comme
l'écran et le son. Le paquet Debian utilise SDL2.

# BOGUES
Aucun bogue connu.

# AUTEURS
Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
