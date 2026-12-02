% ozymandias-by-fcccf(6) Manuel utilisateur d'Ozymandias
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,FCCCF
% 2026-12-02

# NOM
**ozymandias-by-fcccf** - la commande qui lance Ozymandias, une démo de FCCCF

# SYNOPSIS
**ozymandias-by-fcccf** [**\-\-help**]

# DESCRIPTION
Ozymandias est une démo sortie par FCCCF (Funny Curly Cat Code Factory)
en août 2019 à l'Assembly, où elle a fini 11e de la compétition de
démos PC. Elle s'inspire du poème Ozymandias de Percy Shelley, du jeu
vidéo Journey et de la chanson The Old Ways de Loreena McKennitt.

Code, conception et graphismes par muffintrap, musique par Bass cadet.

La commande lance l'exécutable .NET d'origine avec Mono (C#, OpenTK,
OpenGL 3.0). Par défaut, la démo est en plein écran, en 1920x1080.

# OPTIONS
**\-\-help**
:   Affiche une courte aide et quitte.

# FICHIERS
*/usr/lib/x86_64-linux-gnu/ozymandias-by-fcccf/*
:   L'exécutable (*fcccf_ozymandias_linux.exe*) et ses bibliothèques
    .NET (MuffinSpace, OpenTK, NAudio, NVorbis).

*/usr/share/ozymandias-by-fcccf/data/settings.cfg*
:   Réglages lus au démarrage : résolution, plein écran, titre de la
    fenêtre, son et synchronisation.

*/usr/share/ozymandias-by-fcccf/data/*
:   Modèles, textures, shaders, pistes de synchronisation GNU Rocket
    (*.track*) et musique de la démo.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**mono**(1)

https://www.pouet.net/prod.php?which=82453

# AUTEURS
Ozymandias a été réalisée par FCCCF.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
