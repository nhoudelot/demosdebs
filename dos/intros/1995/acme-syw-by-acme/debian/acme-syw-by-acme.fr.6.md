% acme-syw-by-acme(6) ACME Smoke Yellow Weed | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Acme
% 2026-12-03

# NOM
acme-syw-by-acme - lance l'intro MS-DOS Smoke Yellow Weed d'Acme dans DOSBox-X

# SYNOPSIS
**acme-syw-by-acme** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Smoke Yellow Weed** (SYW) est une intro 64k pour MS-DOS publiée par
Acme en juillet 1995. Elle a fini 1re de la compétition d'intros 64k
PC de la Somewhere in Holland 1995. La musique est jouée par PolyPlayer
2.0 de Lone Ranger/Acme et demande une Gravis UltraSound.

**acme-syw-by-acme** lance l'intro dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. DOSBox-X se
ferme à la fin de l'intro.

La touche **Échap** arrête l'intro. DOSBox-X démarre en plein écran,
sans sa barre de menu. **F12+F** bascule entre plein écran et fenêtre,
et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance l'intro dans une fenêtre.

**\-\-fullscreen**
:   Lance l'intro en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de l'intro, sans la lancer.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/acme-syw-by-acme/ACME-SYW.EXE*
:   L'exécutable MS-DOS de l'intro.

*/usr/share/acme-syw-by-acme/acme-syw-by-acme.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=2454

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
L'intro a été réalisée par Acme.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
