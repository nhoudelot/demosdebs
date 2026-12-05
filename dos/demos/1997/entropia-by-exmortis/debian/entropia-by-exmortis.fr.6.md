% entropia-by-exmortis(6) Entropia | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Exmortis
% 2026-12-05

# NOM
entropia-by-exmortis - lance la démo MS-DOS Entropia d'Exmortis dans DOSBox-X

# SYNOPSIS
**entropia-by-exmortis** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Entropia** est une démo pour MS-DOS réalisée par Exmortis, 1re de la
compétition de démos PC de la General Probe 1997. C'est la version de
la party du 15 février 1997, que ses auteurs disaient inachevée. Sa
musique est jouée par le MIDAS Sound System.

**entropia-by-exmortis** lance la démo dans DOSBox-X, avec une Gravis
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
    **ENTROPIA** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/entropia-by-exmortis/ENTROPIA.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur PMODE/W.

*/usr/share/entropia-by-exmortis/GRIND*, */usr/share/entropia-by-exmortis/HAND_MG.XM*
:   Les données et la musique de la démo.

*/usr/share/entropia-by-exmortis/entropia-by-exmortis.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=6843

# BOGUES
Dans DOSBox-X, la démo n'arrive en général pas à se synchroniser sur
le rafraîchissement de l'écran au démarrage : elle affiche « unable to
synchronise vsync timer » et DOSBox-X se ferme après quelques secondes.
Relancez-la jusqu'à ce qu'elle démarre (voir
*/usr/share/doc/entropia-by-exmortis/README.Debian*).

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Exmortis. Le MIDAS Sound System a été
réalisé par Sahara Surfers, PMODE/W par Charles Scheffold et Thomas
Pytel.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
