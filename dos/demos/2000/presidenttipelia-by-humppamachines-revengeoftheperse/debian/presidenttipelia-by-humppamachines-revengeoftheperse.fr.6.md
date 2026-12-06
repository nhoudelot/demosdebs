% presidenttipelia-by-humppamachines-revengeoftheperse(6) presidenttipeliä | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Humppamachines & Revenge The Perse
% 2026-12-05

# NOM
presidenttipelia-by-humppamachines-revengeoftheperse - lance la démo MS-DOS presidenttipeliä de Humppamachines et Revenge The Perse dans DOSBox-X

# SYNOPSIS
**presidenttipelia-by-humppamachines-revengeoftheperse** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**presidenttipeliä** (« le jeu du président ») est une démo pour
MS-DOS réalisée par les groupes finlandais Humppamachines et Revenge
The Perse, avec Mankeli, sur l'élection présidentielle finlandaise de
2000. Elle a été classée 9e dans la compétition de démos PC d'Elevator
2000. La musique est jouée par MIDAS sur une Gravis UltraSound ou une
Sound Blaster.

Code et graphismes : hasisjuna (Revenge The Perse), alias humppa-peke
(Humppamachines). Musique : « hammaspeikkohumppa » (partie 1) de
humppa-peke, « politiikkaa » (partie 2) de kummitusmuna (Mankeli).

**presidenttipelia-by-humppamachines-revengeoftheperse** lance la démo
dans DOSBox-X, avec une Gravis UltraSound émulée et la vitesse du
processeur au maximum. La configuration du son enregistrée dans
MIDAS.CFG choisit la Gravis UltraSound au port 240h. DOSBox-X se ferme
à la fin de la démo, après environ deux minutes.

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
    **PRESIDEN** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/PRESIDEN.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données.

*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/PRESIDEN.S3M*
:   La musique de la démo.

*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/MIDAS.CFG*
:   La configuration du son de MIDAS : Gravis UltraSound au port 240h.

*/usr/share/presidenttipelia-by-humppamachines-revengeoftheperse/presidenttipelia-by-humppamachines-revengeoftheperse.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=4728

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Humppamachines et Revenge The Perse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
