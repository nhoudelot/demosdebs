% tungsram-by-haujobb(6) Tungsram | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Haujobb
% 2026-12-04

# NOM
tungsram-by-haujobb - lance l'intro MS-DOS Tungsram de Haujobb dans DOSBox-X

# SYNOPSIS
**tungsram-by-haujobb** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Tungsram** est une intro 64k pour MS-DOS réalisée par le groupe
Haujobb et publiée en décembre 1998. Elle a fini 1re de la compétition
d'intros 64k PC de la Jumper 1998. Elle s'affiche en 320x240 en
hicolour, et la musique (*jalayt*, un module FastTracker 2) est jouée
par le MIDAS Sound System. Le texte publié avec l'intro demande un
Pentium 200 et une Gravis UltraSound. Il s'agit de la version finale
publiée après la party, qui dépasse 64 Ko, avec la musique dans un
fichier à part.

Crédits de TUNGSRAM.NFO : batterie par Muffler, mappeur de polygones
en perspective par Hellfire, graphismes par Warpig, caméra par Cynic,
idée par D-Lee, code musical offert par Digisnap/Matrix, mémoire
étendue par Tran.

**tungsram-by-haujobb** lance l'intro dans DOSBox-X, avec 24 Mo de
mémoire, une Gravis UltraSound émulée et la vitesse du processeur au
maximum. L'intro trouve la carte toute seule et ne demande aucune
touche au démarrage. Elle dure environ trois minutes, puis DOSBox-X
se ferme.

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
    **TUNGSRAM** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/tungsram-by-haujobb/TUNGSRAM.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/tungsram-by-haujobb/JALAYT.XM*
:   La musique de l'intro.

*/usr/share/tungsram-by-haujobb/tungsram-by-haujobb.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/tungsram-by-haujobb/TUNGSRAM.NFO*, */usr/share/doc/tungsram-by-haujobb/FILE_ID.DIZ*
:   Les textes publiés avec l'intro.

# INFOS
https://www.pouet.net/prod.php?which=2115

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Haujobb.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
