% vapors-by-sndels(6) Vapors | Manuel de l'utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,sndels
% 2026-11-28

# NOM
vapors-by-sndels - lance Vapors, une démo de sndels

# SYNOPSIS
**vapors-by-sndels** [**\-\-help**]

# DESCRIPTION
Vapors est une démo pour Linux sortie par sndels en juin 2017. Elle a
terminé 2e de la compétition combined demo à la Graffathon 2017.

Crédits : sndels (code, graphismes), Creo (musique : « Dimension »).

La démo tourne en plein écran sur l'écran principal, avec la V-Sync. Elle
demande OpenGL 4.1 (profil core). Appuyez sur **Échap** pour quitter.

# OPTIONS
**\-\-help**
:   Affiche une aide courte et quitte.

# FICHIERS
*/usr/lib/x86_64-linux-gnu/vapors-by-sndels/sndels_vapor*
:   L'exécutable précompilé de la démo, lancé depuis ce dossier par le
    lanceur.

*/usr/lib/x86_64-linux-gnu/vapors-by-sndels/sync_\*.track*
:   Les pistes GNU Rocket qui synchronisent la démo avec la musique.

*/usr/share/vapors-by-sndels/res/*
:   Les shaders GLSL et la musique de la démo. La musique est livrée au
    format FLAC et convertie en WAV à l'installation.

# BOGUES
La copie de GLFW liée dans l'exécutable ne gère que X11 : sous Wayland, la
démo passe par XWayland.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=81239

# AUTEURS
Vapors a été réalisée par sndels (Santeri Salmijärvi), sur une musique de
Creo.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
