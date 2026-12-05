% okiedokie-by-soopadoopa(6) okiedokie | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Soopa Doopa
% 2026-12-05

# NOM
okiedokie-by-soopadoopa - lance la démo MS-DOS okiedokie de Soopa Doopa dans DOSBox-X

# SYNOPSIS
**okiedokie-by-soopadoopa** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**okiedokie** est une démo pour MS-DOS réalisée par le groupe Soopa
Doopa, classée 4e dans la compétition de démos PC de The Gathering
1999. La musique est jouée par MIDAS sur une Gravis UltraSound ou une
Sound Blaster.

Code : craft et vipa. Design, graphismes et 3D : thorsten. Graphismes :
mads. Musique : falcon. La liste complète des crédits est à la fin de
la démo.

**okiedokie-by-soopadoopa** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée, 24 Mo de mémoire et la vitesse du processeur au
maximum. Au démarrage, le lanceur valide la configuration du son de
MIDAS (Gravis UltraSound, port 240h, 16 bits stéréo). DOSBox-X se ferme
à la fin de la démo.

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
    **DEMO** pour la lancer, avec **-32**, **-24** ou **-15** pour une
    profondeur de couleurs, ou **-8** pour un mode en niveaux de gris.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/okiedokie-by-soopadoopa/DEMO.EXE*
:   L'exécutable MS-DOS de la démo, avec ses données.

*/usr/share/okiedokie-by-soopadoopa/MLB_TOUR.XM*
:   La musique de la démo.

*/usr/share/okiedokie-by-soopadoopa/okiedokie-by-soopadoopa.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/okiedokie-by-soopadoopa/OKSOURCE.ZIP*
:   Le code source de la démo (Watcom C 11.0, TASM, MIDAS).

# INFOS
https://www.pouet.net/prod.php?which=468

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Soopa Doopa.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
