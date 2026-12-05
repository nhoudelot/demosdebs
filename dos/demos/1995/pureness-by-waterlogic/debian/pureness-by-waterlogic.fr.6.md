% pureness-by-waterlogic(6) Pureness | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,WaterLogic
% 2026-12-04

# NOM
pureness-by-waterlogic - lance la démo MS-DOS Pureness de WaterLogic dans DOSBox-X

# SYNOPSIS
**pureness-by-waterlogic** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Pureness** est une démo pour MS-DOS réalisée en dix mois par le groupe
singapourien WaterLogic, gagnante de la compétition de démos de The
Scene 1995, tenue à Singapour le 2 juillet 1995. La musique est jouée
par un système sonore basé sur MikMod 2.03, et demande une Gravis
UltraSound.

Code : Rex Deathstar. Graphismes : Agen. Musique : Zane.

**pureness-by-waterlogic** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X se
ferme à la fin de la démo.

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
    **PURENESS** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/pureness-by-waterlogic/PURENESS.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/pureness-by-waterlogic/PURENESS.DAT*, */usr/share/pureness-by-waterlogic/NEVER.S3M*
:   Les données et la musique de la démo.

*/usr/share/pureness-by-waterlogic/WATERLOG.IC!.init*
:   Un fichier vide de l'archive. La démo l'ouvre en lecture-écriture :
    le lanceur en place une copie modifiable, nommée WATERLOG.IC!, dans
    un dossier de travail propre à l'utilisateur,
    *$XDG_RUNTIME_DIR/pureness-by-waterlogic*, supprimé à la fermeture
    de DOSBox-X.

*/usr/share/pureness-by-waterlogic/pureness-by-waterlogic.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/pureness-by-waterlogic/PURENESS.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=5076

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par WaterLogic.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
