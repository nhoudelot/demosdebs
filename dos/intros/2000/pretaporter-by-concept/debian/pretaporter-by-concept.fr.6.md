% pretaporter-by-concept(6) Prêt à porter | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Concept
% 2026-12-04

# NOM
pretaporter-by-concept - lance l'intro MS-DOS Prêt à porter de Concept dans DOSBox-X

# SYNOPSIS
**pretaporter-by-concept** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Prêt à porter** est une intro 64k pour MS-DOS réalisée par le groupe
espagnol Concept. Elle a gagné la compétition d'intros 64k de la Fallas
Party 2000. Il s'agit de la version finale. La musique est jouée par le
Useless Sound System 1.1 de FreddyV/Useless.

Code : Ago. Graphismes : Bugnick. Musique : Naif.

**pretaporter-by-concept** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. La configuration du son de l'intro demande d'abord la carte
son, puis son port : le lanceur appuie deux fois sur **Entrée** avec la
commande **AUTOTYPE** de DOSBox-X, pour accepter la Gravis UltraSound et
le port 240h. DOSBox-X se ferme à la fin de l'intro.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'intro dans une fenêtre.

**\-\-fullscreen**
:   Lance l'intro en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de l'intro, sans la lancer. Tapez
    **PRET** pour la lancer, puis appuyez sur **Entrée** aux deux
    questions de la configuration du son.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/pretaporter-by-concept/pret.exe*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/pretaporter-by-concept/pretaporter-by-concept.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/pretaporter-by-concept/pret.nfo*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=243

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Concept.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
