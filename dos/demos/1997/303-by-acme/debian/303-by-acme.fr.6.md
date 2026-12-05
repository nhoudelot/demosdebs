% 303-by-acme(6) 303 | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Acme
% 2026-12-05

# NOM
303-by-acme - lance la démo MS-DOS 303 d'Acme dans DOSBox-X

# SYNOPSIS
**303-by-acme** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**303** est une démo pour MS-DOS réalisée par Acme pour la X 1997, où
elle a fini 1re de la compétition de démos PC. Elle a été terminée dix
minutes avant la compétition, quatre heures après la date limite. Sa
bande-son est une chanson originale chantée par vic, jouée par le MIDAS
Sound System avec les extensions vocales de statix. C'est la version
corrigée publiée après la party, qui corrige une erreur de
synchronisation à la fin.

Code : Alex « statix » Evans. Voix : vic. Design et graphismes : AAP.
Dessins : Acryl. Breakdancer : Harlequin.

**303-by-acme** lance la démo dans DOSBox-X, avec une Gravis UltraSound
émulée sur le port 240h et la vitesse du processeur au maximum. La démo
décompresse d'abord ses voix. À la fin, l'écran passe au noir et la
démo attend : appuyez sur **Échap** pour quitter, et DOSBox-X se ferme.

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
    **303** pour la lancer, ou **303 /?** pour afficher ses propres
    options (**-n** sans son, **-s** pour choisir la carte son, **-p**
    *n* pour laisser plus de temps à la décompression des voix).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/303-by-acme/303.EXE*
:   L'exécutable MS-DOS de la démo, avec l'extendeur PMODE/W.

*/usr/share/303-by-acme/\*.PAK*, */usr/share/303-by-acme/\*.LZW*
:   Les données de la démo : images, musique et voix.

*/usr/share/303-by-acme/303-by-acme.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

*/usr/share/doc/303-by-acme/303.NFO*, */usr/share/doc/303-by-acme/README.NOW*
:   Les textes publiés avec la démo et avec la version corrigée.

# INFOS
https://www.pouet.net/prod.php?which=44

# BOGUES
La démo ne quitte pas seule à la fin : appuyez sur **Échap** quand
l'écran est noir.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Acme. Le MIDAS Sound System a été réalisé
par Sahara Surfers, PMODE/W par Charles Scheffold et Thomas Pytel.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
