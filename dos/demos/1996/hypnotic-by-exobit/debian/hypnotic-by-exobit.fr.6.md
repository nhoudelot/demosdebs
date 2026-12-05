% hypnotic-by-exobit(6) Hypnotic | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Exobit
% 2026-12-05

# NOM
hypnotic-by-exobit - lance la démo MS-DOS Hypnotic d'Exobit dans DOSBox-X

# SYNOPSIS
**hypnotic-by-exobit** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Hypnotic** est la première démo du groupe espagnol Exobit, présentée
en version bêta à l'Euskal Party IV en juillet 1996, où elle a fini 2e
de la compétition de démos PC. Voici la version finale de février 1997,
qui gère aussi la Sound Blaster. Elle est écrite en assembleur, avec
des scènes en 3D temps réel (bulles transparentes, planète texturée,
étoile de feu, jeune femme, feux d'artifice) dans un mode 320x240, et
le lecteur XM du groupe.

Code et moteur 3D : Khroma. Musique, lecteur XM, feux d'artifice :
Mentat. Graphismes : Artqvo.

**ATTENTION :** certains effets visuels de cette démo peuvent être
dangereux pour les personnes épileptiques.

**hypnotic-by-exobit** copie HYPNOTIC.DAT dans un dossier de travail de
l'utilisateur, puis lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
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
    **HYPNOTIC** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/hypnotic-by-exobit/HYPNOTIC.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur PMODE.

*/usr/share/hypnotic-by-exobit/HYPNOTIC.DAT.init*
:   Les données de la démo, copiées dans le dossier de travail.

*/usr/share/hypnotic-by-exobit/hypnotic-by-exobit.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/hypnotic-by-exobit/*
:   Le dossier de travail de la démo, supprimé à la fermeture de DOSBox-X.

*/usr/share/doc/hypnotic-by-exobit/SPANISH.NFO*
:   Le texte publié avec la démo, en espagnol (HYPNOTIC.NFO en anglais).

# INFOS
https://www.pouet.net/prod.php?which=1645

https://github.com/khromalabs/Hypnotic (sources de la démo)

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Exobit.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
