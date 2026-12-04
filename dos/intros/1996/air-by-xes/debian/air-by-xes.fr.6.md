% air-by-xes(6) Air | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Xes
% 2026-12-03

# NOM
air-by-xes - lance l'intro MS-DOS Air de Xes dans DOSBox-X

# SYNOPSIS
**air-by-xes** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Air** est une intro 64k pour MS-DOS réalisée par le groupe finlandais
Xes. Elle a fini 3e de la compétition d'intros 64k PC de l'Abduction
1996. La musique est jouée sur une Gravis UltraSound.

Code : d-Mon, Pallo. Graphismes : Smuumi. Musique : Dune. Lecteur :
Asmu. Mode protégé : Tran.

**air-by-xes** lance l'intro dans DOSBox-X, avec une Gravis UltraSound
émulée et la vitesse du processeur au maximum. DOSBox-X se ferme à la
fin de l'intro.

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
    **AIR** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/air-by-xes/AIR.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/air-by-xes/air-by-xes.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=11124

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Xes.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
