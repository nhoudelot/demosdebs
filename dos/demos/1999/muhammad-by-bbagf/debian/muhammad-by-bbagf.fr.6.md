% muhammad-by-bbagf(6) Muhammad | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Outbreak
% 2026-12-05

# NOM
muhammad-by-bbagf - lance la démo MS-DOS Muhammad d'Outbreak dans DOSBox-X

# SYNOPSIS
**muhammad-by-bbagf** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Muhammad** est une démo humoristique pour MS-DOS, une sortie
non officielle du groupe suédois Outbreak, classée 2e dans la
compétition de démos de la Hype 1999 à Malmö. La musique est jouée par
le Useless Sound System sur une Gravis UltraSound ou une Sound Blaster.

Code : Breakin. Graphismes : Grip, Abdullah. Musique : Fugue. Chant et
guitare : Bliss. Caméra : Adde.

**muhammad-by-bbagf** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée, 24 Mo de mémoire et la vitesse du processeur au
maximum. DOSBox-X se ferme à la fin de la démo.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance la démo dans une fenêtre.

**\-\-fullscreen**
:   Lance la démo en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de la démo, sans la lancer. Tapez
    **MUHAMMAD** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/muhammad-by-bbagf/MUHAMMAD.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/muhammad-by-bbagf/MUHAMMAD.DAT*
:   Les données et la musique de la démo.

*/usr/share/muhammad-by-bbagf/muhammad-by-bbagf.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://files.scene.org/view/parties/1999/hype99/demo/otb-muha.zip

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Outbreak.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
