% insectjazz-by-damage(6) Insect Jazz | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Damage
% 2026-12-05

# NOM
insectjazz-by-damage - lance la démo MS-DOS Insect Jazz de Damage dans DOSBox-X

# SYNOPSIS
**insectjazz-by-damage** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Insect Jazz** est une démo « lo-fi » pour MS-DOS réalisée par le
groupe finlandais Damage, classée 3e dans la compétition de démos PC
d'Elevator 2000. La musique, un module Impulse Tracker, est jouée par
MIDAS sur une Gravis UltraSound ou une Sound Blaster.

Code : ther. Graphismes : teppo-. Musique : db_.

**insectjazz-by-damage** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée, le cœur normal du processeur et la vitesse au
maximum. MIDAS détecte lui-même la Gravis UltraSound. DOSBox-X se ferme
à la fin de la démo, après environ deux minutes et demie.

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
    **INSECT** pour la lancer, ou **INSECT M** pour choisir la carte son
    dans la configuration de MIDAS.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/insectjazz-by-damage/INSECT.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur DOS/32A.

*/usr/share/insectjazz-by-damage/JAZZ.DAT*, */usr/share/insectjazz-by-damage/KIMONO.KEU*, */usr/share/insectjazz-by-damage/ISOD.IT*
:   Les données et la musique de la démo.

*/usr/share/insectjazz-by-damage/insectjazz-by-damage.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=686

# BOGUES
Avec le cœur dynamique de DOSBox-X, la démo s'arrête au bout de 40
secondes : le lanceur utilise le cœur normal.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Damage.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
