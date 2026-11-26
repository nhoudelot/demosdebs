% lightningroadtoliquidradiator-by-theundeadsceners(6) Manuel utilisateur de Lightning Road To Liquid Radiator
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Undead Sceners
% 2026-11-26

# NOM
**lightningroadtoliquidradiator-by-theundeadsceners** - la commande qui
lance Lightning Road To Liquid Radiator, une intro 64k de The Undead Sceners

# SYNOPSIS
**lightningroadtoliquidradiator-by-theundeadsceners** [*LARGEUR* *HAUTEUR* [**f**]]

**lightningroadtoliquidradiator-by-theundeadsceners** **\-\-help**

# DESCRIPTION
Lightning Road To Liquid Radiator (lr2lr) est une intro 64k pour Linux
écrite par skypers, de The Undead Sceners, sortie en mai 2013 à
l'Outline, où elle a fini 4e de la compétition demo/intro.

L'intro demande OpenGL 3.3 avec l'extension GL_ARB_tessellation_shader.
Sa musique est jouée par ALSA à 44100 Hz.

# OPTIONS
*LARGEUR* *HAUTEUR*
:   Lancer dans une fenêtre de cette taille, par exemple **1920 1080**.
    Sans argument, l'intro tourne dans une fenêtre de 1280x720.

*LARGEUR* *HAUTEUR* **f**
:   Lancer en plein écran à cette résolution.

**-h**, **\-\-help**
:   Afficher une courte aide et quitter.

# FICHIERS
*/usr/lib/x86_64-linux-gnu/lightningroadtoliquidradiator-by-theundeadsceners/lr2lr*
:   Exécutable de l'intro.

# BOGUES
S'il n'y a pas de son, le périphérique ALSA par défaut n'accepte
probablement pas 44100 Hz : installez **pipewire-alsa**, qui convertit la
fréquence d'échantillonnage.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=61355

# AUTEURS
Lightning Road To Liquid Radiator a été écrite par skypers, de The Undead
Sceners.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
