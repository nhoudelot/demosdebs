% jade-by-eclipse(6) Jade | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Eclipse
% 2026-12-03

# NOM
jade-by-eclipse - lance l'intro MS-DOS Jade d'Eclipse dans DOSBox-X

# SYNOPSIS
**jade-by-eclipse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Jade** est une intro 64k pour MS-DOS réalisée par le groupe français
Eclipse pour la compétition d'intros 64k de The Party 1994, où elle n'a
pas été projetée. Elle a ensuite fini 1re de la compétition d'intros
combinée de la Volcanic 1995. La musique est jouée par GusPlay 1.5 de
Robban/Cascada et demande une Gravis UltraSound.

Code : Light Show. Graphismes : Zany Bird, Profil. Musique : Rez.

**jade-by-eclipse** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. L'intro demande d'abord le port de la carte : le lanceur
répond **4** (240h) avec la commande **AUTOTYPE** de DOSBox-X.
DOSBox-X se ferme à la fin de l'intro.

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
    **JADE** pour la lancer, puis **4** à la question du port.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/jade-by-eclipse/JADE.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/jade-by-eclipse/jade-by-eclipse.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/jade-by-eclipse/JADE.DOC*
:   Le texte publié avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=95

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Eclipse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
