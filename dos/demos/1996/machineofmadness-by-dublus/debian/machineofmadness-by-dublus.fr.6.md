% machineofmadness-by-dublus(6) Machines of Madness | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Dubius
% 2026-12-05

# NOM
machineofmadness-by-dublus - lance la démo MS-DOS Machines of Madness de Dubius dans DOSBox-X

# SYNOPSIS
**machineofmadness-by-dublus** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Machines of Madness** est une démo pour MS-DOS réalisée par le groupe
finlandais Dubius pour l'Assembly 1996, à Helsinki, où elle a gagné la
compétition de démos PC. Son moteur 3D montre des scènes ombrées
modélisées dans 3D Studio, et son lecteur de musique gère la Gravis
UltraSound. Le nom du paquet garde l'ancienne orthographe « dublus » du
groupe.

Code, moteur 3D et lecteur de musique : Tremor. Musique : Nitro.
Graphismes et polices : Tonic. Modélisation 3D : Tremor, Nitro, Sol.

**machineofmadness-by-dublus** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée sur le port 240h et la vitesse du processeur
au maximum. L'écran reste noir quelques secondes pendant le chargement.
DOSBox-X se ferme à la fin de la démo.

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
    **MACHINES** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/machineofmadness-by-dublus/MACHINES.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur DOS/32A.

*/usr/share/machineofmadness-by-dublus/MACHINES.DAT*
:   Les données et la musique de la démo.

*/usr/share/machineofmadness-by-dublus/machineofmadness-by-dublus.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/machineofmadness-by-dublus/MACHINES.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=312

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Dubius. This product uses DOS/32 Advanced
DOS Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
