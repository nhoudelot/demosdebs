% harpers-friend-by-proxima(6) Harper's Friend | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Proxima
% 2026-12-05

# NOM
harpers-friend-by-proxima - lance la démo MS-DOS Harper's Friend de Proxima dans DOSBox-X

# SYNOPSIS
**harpers-friend-by-proxima** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Harper's Friend** est une démo VGA pour MS-DOS réalisée par le groupe
Proxima, classée 10e dans la compétition de démos PC de The Gathering
1999. La musique est jouée par MIDAS sur une Gravis UltraSound ou une
Sound Blaster.

Code : theo. Graphismes : 720. Musique : oce. Graphismes additionnels :
sunday.

**harpers-friend-by-proxima** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée et la vitesse du processeur au maximum. Après
le message sur le gestionnaire de mémoire (environ 12 secondes), le
lanceur répond à la configuration du son de MIDAS (Gravis UltraSound,
port 240h, 16 bits stéréo). DOSBox-X se ferme à la fin de la démo.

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
    **DEMO** pour la lancer, puis choisissez la carte son dans la
    configuration de MIDAS.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/harpers-friend-by-proxima/DEMO.EXE.init*
:   L'exécutable MS-DOS de la démo, avec ses données. Il s'ouvre
    lui-même en lecture-écriture : le lanceur en place une copie
    modifiable, nommée DEMO.EXE, dans un dossier de travail propre à
    l'utilisateur, *$XDG_RUNTIME_DIR/harpers-friend-by-proxima*,
    supprimé à la fermeture de DOSBox-X.

*/usr/share/harpers-friend-by-proxima/harpers-friend-by-proxima.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=59014

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Proxima.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
