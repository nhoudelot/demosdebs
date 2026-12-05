% juhlaivb-invitation-by-doomsday-byterapers(6) Juhla IVb Invitation | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Doomsday & Byterapers
% 2026-12-05

# NOM
juhlaivb-invitation-by-doomsday-byterapers - lance l'intro d'invitation MS-DOS Juhla IVb Invitation dans DOSBox-X

# SYNOPSIS
**juhlaivb-invitation-by-doomsday-byterapers** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Juhla IVb Invitation** est une intro d'invitation pour MS-DOS réalisée
par les groupes finlandais Doomsday et Byterapers pour leur party Juhla
IVb, « Koko Perheen Multimediatapahtuma », à Raahe (Finlande) du 7 au 9
mars 1997. Sa musique est jouée par le MIDAS Sound System.

Code : Doom, Micron, Wode. Musique : Swallow.

**juhlaivb-invitation-by-doomsday-byterapers** lance l'intro dans
DOSBox-X, avec une Gravis UltraSound émulée sur le port 240h et la
vitesse du processeur au maximum. DOSBox-X se ferme à la fin de
l'intro.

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
    **JUHLA** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/juhlaivb-invitation-by-doomsday-byterapers/juhla.exe*
:   L'exécutable MS-DOS de l'intro, avec l'extendeur DOS/32A.

*/usr/share/juhlaivb-invitation-by-doomsday-byterapers/juhla.xm*
:   La musique de l'intro.

*/usr/share/juhlaivb-invitation-by-doomsday-byterapers/juhlaivb-invitation-by-doomsday-byterapers.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/juhlaivb-invitation-by-doomsday-byterapers/juhla.nfo*
:   Les informations sur la party, en finnois.

# INFOS
https://www.pouet.net/prod.php?which=5532

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Doomsday et Byterapers. This product uses
DOS/32 Advanced DOS Extender technology.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
