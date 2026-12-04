% falco-by-cryogen(6) Falco - The Space Rider | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Cryogen
% 2026-12-04

# NOM
falco-by-cryogen - lance l'intro MS-DOS Falco - The Space Rider de Cryogen dans DOSBox-X

# SYNOPSIS
**falco-by-cryogen** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Falco - The Space Rider** est une intro 64k pour MS-DOS réalisée par
le groupe polonais Cryogen. Elle a fini 9e de la compétition d'intros
64k PC de la Mekka & Symposium 2000. Elle demande une carte graphique
VESA 2.0, et une Gravis UltraSound pour la musique.

**falco-by-cryogen** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X se
ferme à la fin de l'intro.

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
    **FALCO** pour la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/falco-by-cryogen/FALCO.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/falco-by-cryogen/falco-by-cryogen.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/falco-by-cryogen/!READ.ME*
:   Le texte publié avec l'intro.

*/usr/share/doc/falco-by-cryogen/CRYOGEN.NFO*
:   La présentation du groupe Cryogen.

# INFOS
https://www.pouet.net/prod.php?which=1771

# BOGUES
La version Windows 95/98 pour Sound Blaster, présente dans l'archive
d'origine, n'est pas installée : elle ne fonctionne pas dans DOSBox-X.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Cryogen.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
