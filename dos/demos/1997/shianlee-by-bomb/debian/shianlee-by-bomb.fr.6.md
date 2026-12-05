% shianlee-by-bomb(6) Shian Lee | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Bomb
% 2026-12-05

# NOM
shianlee-by-bomb - lance la démo MS-DOS Shian Lee de Bomb dans DOSBox-X

# SYNOPSIS
**shianlee-by-bomb** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Shian Lee**, « the revenge », est une démo pour MS-DOS réalisée par le
groupe français Bomb pour la Volcanic 3, en France en février 1997, où
elle a fini 1re de la compétition de démos PC. Sa musique est jouée sur
la Gravis UltraSound par le cubic tiny GUS XM player.

Code : Zappy, Patapom, Mick. Design : Made, Haplo. Musique : Rez.

**shianlee-by-bomb** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée sur le port 240h et la vitesse du processeur au
maximum. Après le générique, la démo tourne en boucle sur son dernier
écran (« BOMB, we have explosive ») : appuyez sur **Échap** pour
quitter, et DOSBox-X se ferme.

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
    **SHIANLEE** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/shianlee-by-bomb/SHIANLEE.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données et l'extendeur
    DOS/32A.

*/usr/share/shianlee-by-bomb/shianlee-by-bomb.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/shianlee-by-bomb/BOMB.NFO*
:   Le texte publié avec la démo, avec les crédits et l'histoire de
    Bomb.

# INFOS
https://www.pouet.net/prod.php?which=82

# BOGUES
La démo ne quitte pas seule : appuyez sur **Échap** sur son dernier
écran.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Bomb. This product uses DOS/32 Advanced DOS
Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
