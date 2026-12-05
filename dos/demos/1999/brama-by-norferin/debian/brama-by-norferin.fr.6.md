% brama-by-norferin(6) Brama | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Norferin
% 2026-12-05

# NOM
brama-by-norferin - lance la démo MS-DOS Brama de Norferin dans DOSBox-X

# SYNOPSIS
**brama-by-norferin** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Brama** (« La Porte ») est une démo pour MS-DOS réalisée par le groupe
polonais Norferin pour la compétition de démos PC de l'Analogue 1999 à
Cracovie, où elle a fini 3e. Elle montre des images calculées par lancer
de rayons et peintes à la main, en couleurs vraies, sur un poème de
R. D. Laing. La musique est jouée par MIDAS sur une Gravis UltraSound.

Code, lancer de rayons et design : Zsacul. Code, graphismes et design :
dr.Frankenstein. Musique : Juve. Scènes 3D : Soulless, Yasi.

**brama-by-norferin** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée, 24 Mo de mémoire et la vitesse du processeur au
maximum. La démo charge d'abord ses images, puis affiche un menu des
modes vidéo : le lanceur appuie sur Entrée pour choisir le mode
recommandé, 320x200 en couleurs vraies sur 32 bits. DOSBox-X se ferme à
la fin de la démo.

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
    **NFNBRAMA** pour la lancer, puis appuyez sur Entrée dans le menu
    des modes vidéo.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/brama-by-norferin/NFNBRAMA.EXE*
:   L'exécutable MS-DOS de la démo ; ses images sont dans *DANE/* et sa
    musique dans *KILL_ME.IT*.

*/usr/share/brama-by-norferin/brama-by-norferin.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/brama-by-norferin/BRAMA.INF*
:   Le fichier d'information de la démo (crédits, configuration
    requise, poème).

# INFOS
https://www.pouet.net/prod.php?which=15049

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Norferin.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
