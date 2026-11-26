% fiathomo-by-traction(6) Version 1.0 | Manuel de Fiat Homo
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Traction
% 2026-11-25

# NOM
fiathomo-by-traction - intro 64k de Traction, classée 4e à Assembly 2005

# SYNOPSIS
**fiathomo-by-traction** [**\-\-no-smooth**]

# DESCRIPTION
Fiat Homo est une intro 64k sortie par Traction en juillet 2005, classée
4e de la compétition 64k combinée à Assembly 2005. Elle a été faite sans
aucun outil, « juste en codant ».

Crédits :

: Preacher (code, concept, design), Vulture (code supplémentaire),
  kofeiini (images), griip (musique)

Le portage Linux a été réalisé par Waffle/ExHouse à partir du code source
publié par Preacher. Le paquet Debian utilise SDL2 au lieu de SDL 1.2, et
libopenmpt au lieu de FMOD Ex pour jouer la musique.

L'intro démarre dans une fenêtre redimensionnable de 1024x768, avec la
V-Sync activée. L'image garde ses proportions 4:3 quand la fenêtre est
redimensionnée.

# OPTIONS
**\-\-no-smooth**
:   Désactive le lissage (anticrénelage) des points et des lignes.

# TOUCHES
**F**
:   Bascule entre la fenêtre et le plein écran (à la résolution du bureau).

**Échap**, **Q**
:   Quitte l'intro.

# FICHIERS
*/usr/share/fiathomo-by-traction/music.xm*
:   Module musical joué par l'intro.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=18342

# AUTEURS
Fiat Homo a été écrite par Traction : Preacher, Vulture, kofeiini et griip.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
