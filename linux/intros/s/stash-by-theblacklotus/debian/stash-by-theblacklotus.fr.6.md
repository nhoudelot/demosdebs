% stash-by-theblacklotus(6) Version 1.0 | Manuels utilisateur de Stash
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Black Lotus
% 2026-11-28

# NOM
**stash-by-theblacklotus** - lancer l'intro 64k Stash de The Black Lotus

# SYNOPSIS
**stash-by-theblacklotus** [**-\-fullscreen** | **-\-help**]

# DESCRIPTION
**Stash** est une intro 64\ Ko publiée par **The Black Lotus** à The Party
1997, où elle a remporté la compétition PC 64k. Elle propose 3,5\ Mo de
graphismes en couleurs et 4\ Mo de musique échantillonnée en
16\ bits/44\ kHz, le tout contenu dans un exécutable de 64\ Ko.

Ce paquet joue la version iXalance de l'intro (*STASH.IXA*) avec
**ixalance**(1), qui affiche avec SDL2 et joue la musique avec libopenmpt.
L'intro démarre dans une fenêtre redimensionnable ; les proportions de
l'image sont conservées, avec des bandes noires si nécessaire.

# OPTIONS
**-\-fullscreen**
:   Démarrer en plein écran.

**-\-help**
:   Afficher les informations d'utilisation et quitter.

# TOUCHES
**F**
:   Basculer entre plein écran et fenêtre.

**Échap**
:   Quitter.

# FICHIERS
*/usr/share/stash-by-theblacklotus/STASH.IXA*
:   L'intro, au format d'archive iXalance.

# VOIR AUSSI
**ixalance**(1)

<https://www.pouet.net/prod.php?which=3>

# BOGUES
Aucun bogue connu.

# AUTEURS
**Stash** a été créée par The Black Lotus : Jace et Balance (code), Nix
(code, mode protégé et VESA), Probe (musique), Danny (graphismes) et
Sjaak/Trepaan (logos).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT
Copyright 1997 The Black Lotus. The intro may be copied in its original,
complete form, for non-commercial use only. Voir
*/usr/share/doc/stash-by-theblacklotus/copyright*.
