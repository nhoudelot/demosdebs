% juice-by-psychiclink(6) Juice | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Psychic Link
% 2026-12-04

# NOM
juice-by-psychiclink - lance la démo MS-DOS Juice de Psychic Link dans DOSBox-X

# SYNOPSIS
**juice-by-psychiclink** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Juice** (the second act) est une démo pour MS-DOS réalisée par le
groupe britannique Psychic Link, 2e de la compétition de démos PC de
l'Assembly 1995. C'est la version de la party, publiée le 11 août 1995.
La musique, composée avec leur propre DisorderTracker 2.0, est jouée sur
la Gravis UltraSound ou la Sound Blaster.

Code : Statix, S-Cubed. Graphismes : Statix. Musique : Skywalker.

**juice-by-psychiclink** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. La démo
affiche d'abord la carte son détectée : le lanceur l'accepte avec
**Entrée**, tapée par la commande **AUTOTYPE** de DOSBox-X. DOSBox-X se
ferme à la fin de la démo.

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
    **JUICE** pour la lancer, puis **Entrée** pour accepter la carte son.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/juice-by-psychiclink/JUICE.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/juice-by-psychiclink/juice-by-psychiclink.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/juice-by-psychiclink/JUICE.NFO*
:   Le texte publié avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=69

# BOGUES
Sans son, la démo peut rester bloquée sur l'écran du tunnel (bogue connu
de la version de la party, décrit dans JUICE.NFO).

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Psychic Link.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
