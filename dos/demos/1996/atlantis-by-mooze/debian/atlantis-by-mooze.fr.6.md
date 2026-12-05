% atlantis-by-mooze(6) Atlantis | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Mooze
% 2026-12-05

# NOM
atlantis-by-mooze - lance la démo MS-DOS Atlantis de Mooze dans DOSBox-X

# SYNOPSIS
**atlantis-by-mooze** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Atlantis** (« our last hope? ») est une démo pour MS-DOS réalisée par
le groupe finlandais Mooze pour la compétition de démos PC de
l'Assembly 1996. La musique est jouée par le MIDAS Sound System sur une
Gravis UltraSound, et la démo utilise l'extendeur DOS PMODE/W.

Réalisée par Juffo-Wup et Unsigned ; un des objets et l'écran de fin
sont de Breadfan.

**atlantis-by-mooze** lance la démo dans DOSBox-X, avec une Gravis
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
    **ATLANTIS** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/atlantis-by-mooze/ATLANTIS.EXE*, */usr/share/atlantis-by-mooze/ATLANTIS.XM*
:   L'exécutable MS-DOS de la démo et sa musique.

*/usr/share/atlantis-by-mooze/atlantis-by-mooze.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/atlantis-by-mooze/ATLANTIS.NFO*, */usr/share/doc/atlantis-by-mooze/RIGHTS.TXT*
:   Le texte et la licence publiés avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=11427

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Mooze.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
