% kayttokuksa-by-taat(6) Käyttökuksa | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,tAAt
% 2026-12-05

# NOM
kayttokuksa-by-taat - lance la démo MS-DOS Käyttökuksa de tAAt dans DOSBox-X

# SYNOPSIS
**kayttokuksa-by-taat** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Käyttökuksa** est une démo pour MS-DOS réalisée par le groupe finlandais
tAAt, classée 4e dans la compétition de démos PC accélérées de
l'Assembly 1999 (version 1.1). La musique est jouée par MIDAS sur une
Gravis UltraSound ou une Sound Blaster.

**kayttokuksa-by-taat** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée, 32 Mo de mémoire et la vitesse du processeur au
maximum. Au démarrage, la démo demande le mode vidéo : le lanceur
répond **a**, le meilleur mode pour la qualité graphique. DOSBox-X se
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
    **KUKSA** pour la lancer, puis choisissez un mode vidéo (**a** pour
    la meilleure qualité graphique, **b** ou Entrée pour la vitesse, ou
    un numéro).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/kayttokuksa-by-taat/KUKSA.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/kayttokuksa-by-taat/KUKSA.DAT*, */usr/share/kayttokuksa-by-taat/KUKSA.XM*
:   Les données et la musique de la démo.

*/usr/share/kayttokuksa-by-taat/kayttokuksa-by-taat.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=790

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par tAAt.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
