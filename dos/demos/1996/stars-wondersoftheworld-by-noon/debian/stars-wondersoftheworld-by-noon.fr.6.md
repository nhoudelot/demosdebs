% stars-wondersoftheworld-by-noon(6) Stars: Wonders of the World | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,NoooN
% 2026-12-05

# NOM
stars-wondersoftheworld-by-noon - lance la démo MS-DOS Stars: Wonders of the World de NoooN dans DOSBox-X

# SYNOPSIS
**stars-wondersoftheworld-by-noon** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Stars: Wonders of the World** est une démo pour MS-DOS réalisée par
le groupe français NoooN pour l'Assembly 1995, à Helsinki, où elle a
gagné la compétition de démos PC. Elle tourne en mode protégé avec
PMODE 3.07 de Tran, et sa musique demande une Gravis UltraSound.

Système et effets spéciaux : Karl. Mouvements 3D et sommets : Barti.
Scénario et pixels : Ra. Musique : Groo. Son : LCA.

**stars-wondersoftheworld-by-noon** copie STARS.EXE dans un dossier de
travail de l'utilisateur (la démo écrit dans son propre exécutable),
puis lance la démo dans DOSBox-X, avec une Gravis UltraSound émulée sur
le port 240h et la vitesse du processeur au maximum. DOSBox-X se ferme
à la fin de la démo.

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
    **STARS** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/stars-wondersoftheworld-by-noon/STARS.EXE.init*
:   L'exécutable MS-DOS de la démo, avec ses données, copié dans le
    dossier de travail.

*/usr/share/stars-wondersoftheworld-by-noon/stars-wondersoftheworld-by-noon.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*$XDG_RUNTIME_DIR/stars-wondersoftheworld-by-noon/*
:   Le dossier de travail de la démo, supprimé à la fermeture de DOSBox-X.

*/usr/share/doc/stars-wondersoftheworld-by-noon/STARS.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=301

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par NoooN.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
