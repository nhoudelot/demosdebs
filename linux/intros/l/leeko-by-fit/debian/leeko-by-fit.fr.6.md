% leeko-by-fit(6) Manuel utilisateur de Leeko
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-11-26

# NOM
**leeko-by-fit** - la commande qui lance Leeko, une intro 64k de Fit

# SYNOPSIS
**leeko-by-fit** [**-w**] [**-a**] [*LARGEUR* *HAUTEUR*]

# DESCRIPTION
Leeko est une intro 64k de Fit, sortie en août 2003 à l'Assembly, où elle
a fini 3e de la compétition 64k. Elle a été écrite à l'origine pour Linux.

Code et graphismes par Marq, musique par Roz.

Cette version est compilée depuis les sources, portées vers SDL2. Le
ratio 4:3 de l'original est conservé en plein écran et quand la fenêtre
est redimensionnée, avec des bandes noires autour de l'image.

# TOUCHES
**Échap**, **q**
:   Quitter. Fermer la fenêtre ou cliquer avec la souris quitte aussi.

**f**
:   Basculer entre le plein écran et la fenêtre.

# OPTIONS
**-w**
:   Démarrer dans une fenêtre au lieu du plein écran. La fenêtre peut
    être redimensionnée.

**-a**
:   Ne pas demander l'anticrénelage au pilote NVIDIA (*__GL_FSAA_MODE*).

*LARGEUR* *HAUTEUR*
:   Taille de la fenêtre, par exemple **1024 768**. Par défaut :
    **640 480**. En plein écran, la résolution du bureau est utilisée.

# ENVIRONNEMENT
**__GL_FSAA_MODE**
:   Mode d'anticrénelage du pilote NVIDIA. S'il n'est pas défini, et
    sauf avec **-a**, l'intro le met à 4.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=10576

http://www.kameli.net/fit/

# AUTEURS
Leeko a été écrite par Marq et Roz, de Fit.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
