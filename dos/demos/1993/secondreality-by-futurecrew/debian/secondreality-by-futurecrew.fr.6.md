% secondreality-by-futurecrew(6) Second Reality | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Future Crew
% 2026-12-04

# NOM
secondreality-by-futurecrew - lance la démo MS-DOS Second Reality de Future Crew dans DOSBox-X

# SYNOPSIS
**secondreality-by-futurecrew** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Second Reality** est une démo pour MS-DOS réalisée par le groupe
finlandais Future Crew. Elle a gagné la compétition de démos PC de
l'Assembly 1993, et a été publiée le 7 octobre 1993. La musique est
jouée par une Gravis UltraSound, une Sound Blaster ou une Sound Blaster
Pro.

Code : Psi, Trug, Wildfire. Musique : Purple Motion, Skaven.
Graphismes : Marvel, Pixel.

**secondreality-by-futurecrew** lance la démo dans DOSBox-X, avec une
Gravis UltraSound émulée sur le port 240h et la vitesse d'un 486 DX2 à
66 MHz. La démo affiche d'abord son écran SETUP (carte son, qualité du
son, boucle) : le lanceur le valide avec **Entrée**, grâce à la commande
**AUTOTYPE** de DOSBox-X. DOSBox-X se ferme à la fin de la démo.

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
    **SECOND** pour la lancer, ou **SECOND** suivi d'un chiffre de **1**
    à **5** pour commencer à une autre partie (1 : début, 2 : écran de
    titre, 3 : paysage, 4 : partie vectorielle, 5 : générique de fin).
    Modifiez si besoin les réglages de l'écran SETUP, puis appuyez sur
    **Entrée**.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/secondreality-by-futurecrew/SECOND.EXE*
:   L'exécutable MS-DOS de la démo.

*/usr/share/secondreality-by-futurecrew/REALITY.FC*
:   Le fichier de données de la démo.

*/usr/share/secondreality-by-futurecrew/secondreality-by-futurecrew.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/secondreality-by-futurecrew/README.1ST*
:   Le texte publié avec la démo.

*/usr/share/doc/secondreality-by-futurecrew/FCINFO10.TXT*
:   Les informations sur Future Crew publiées avec la démo.

# INFOS
https://www.pouet.net/prod.php?which=63

Le code source a été publié en 2013 : https://github.com/mtuomi/SecondReality

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Future Crew.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
