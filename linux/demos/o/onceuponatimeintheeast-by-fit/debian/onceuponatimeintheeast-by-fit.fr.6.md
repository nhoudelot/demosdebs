% onceuponatimeintheeast-by-fit(6) Manuel utilisateur de Once upon a Time in the East
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-12-02

# NOM
**onceuponatimeintheeast-by-fit** - la commande qui lance Once upon a Time in the East, une démo de Fit

# SYNOPSIS
**onceuponatimeintheeast-by-fit** [**-w**]

# DESCRIPTION
Once upon a Time in the East est une démo sortie par Fit en septembre
2012 à la Buenzli, où elle a fini 5e de la compétition de démos.

Code et graphismes par Marq, graphismes par manu, musique par roz et
yzi (code additionnel par yzi).

La démo est rendue en 640x480. Cette version utilise SDL2 à la place de
SDL 1.2 : l'image garde son ratio 4:3 d'origine en plein écran et quand
la fenêtre est redimensionnée, avec des bandes noires autour. La V-Sync
est activée.

# TOUCHES
**Échap**, **q**
:   Quitte. Fermer la fenêtre quitte aussi.

**f**
:   Bascule entre le plein écran et la fenêtre.

**Espace**
:   Avance rapide tant que la touche est enfoncée.

# OPTIONS
**-w**
:   Lance la démo dans une fenêtre redimensionnable au lieu du plein
    écran. Par défaut, la démo est en plein écran, à la résolution du
    bureau.

# FICHIERS
*/usr/share/onceuponatimeintheeast-by-fit/data/*
:   Images, modèle 3D (*gun.bare*) et module de musique
    (*luckystalin_4.mod*) de la démo.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=59910

http://ftp.kameli.net/pub/fit/once_upon/

# AUTEURS
Once upon a Time in the East a été réalisée par Fit.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
