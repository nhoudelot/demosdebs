% x220-by-hackers(6) Version 1.0 | Manuel utilisateur de X220
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Hackers
% 2026-12-03

# NOM
**x220-by-hackers** - X220, démo de Hackers

# SYNOPSIS
**x220-by-hackers** [*options*]

# DESCRIPTION
**X220** est une démo de Hackers entièrement en rendu logiciel, faite pour
l'ordinateur portable Lenovo X220 et les compatibles. Elle est sortie en mai
2017 et a été classée 2e du concours freestyle de la Skrolli Party 2017.

Sans option, la démo démarre en plein écran, à la résolution du bureau. Le
rendu utilise plusieurs threads et les instructions AVX : le processeur doit
gérer AVX.

# OPTIONS
Les options sont transmises telles quelles à la démo et peuvent être
combinées.

**\-\-windowed**
:   Démarre dans une fenêtre carrée de 800x800 (mode « Desktop Adventures »,
    au ratio 1:1).

**\-\-maximized**
:   Démarre dans une fenêtre maximisée.

**\-\-fullscreen**
:   Démarre en plein écran (par défaut).

**\-\-display** *N*
:   Ouvre la démo sur l'écran numéro *N* (0 est le premier écran).

**\-\-lores**, **\-\-medres**, **\-\-hires**
:   Utilise une résolution de rendu basse, moyenne ou haute. Essayez
    **\-\-lores** ou **\-\-medres** si la démo est trop lente sur votre
    ordinateur.

**\-\-nosound**
:   Démarre sans musique.

**\-\-help**
:   Affiche l'aide du lanceur et quitte.

# ENVIRONNEMENT
**SDL_AUDIODRIVER**
:   Si la musique sort sur le mauvais périphérique, essayez
    **SDL_AUDIODRIVER=alsa**.

# FICHIERS
*/usr/lib/x86_64-linux-gnu/x220-by-hackers/*
:   Exécutable et modules d'effets de la démo.

*/usr/share/x220-by-hackers/data/*
:   Données de la démo (modèles, images et musique).

# BOGUES
L'exécutable n'existe qu'en amd64, car Hackers n'a pas publié ses sources.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=70012>

# AUTEURS
Code et idée d'Ash Checksum, aide au monde du jeu et au design de Hi-Stack,
musique de Van Damme.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
