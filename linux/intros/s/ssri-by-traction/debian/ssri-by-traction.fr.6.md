% ssri-by-traction(6) Version 1.0 | Manuels utilisateur de SSRI
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Traction
% 2026-11-28

# NOM
**ssri-by-traction** - lancer l'intro 64k SSRI de Traction

# SYNOPSIS
**ssri-by-traction** [*options*]

# DESCRIPTION
**SSRI** est une intro 64k publiée par Traction en octobre 2005 à la
Function 2005, où elle a remporté la compétition 64k combinée.

Cette version est compilée depuis les sources du portage Linux/OS X de
Waffle/ExHouse, migré vers SDL2 et libopenmpt. La fenêtre peut être
redimensionnée ; le format 4:3 d'origine est toujours respecté, avec des
bandes noires si nécessaire. La synchronisation verticale (V-Sync) est
activée.

# OPTIONS
**-f**, **-\-fullscreen**
:   Démarrer en plein écran, à la résolution du bureau (par défaut).

**-w**, **-\-window**
:   Démarrer dans une fenêtre de 1024×768.

**-h**, **-\-help**
:   Afficher la liste des options et quitter.

# TOUCHES
**F**
:   Basculer entre plein écran et fenêtre.

**Échap**, **Q**
:   Quitter. Fermer la fenêtre quitte aussi.

# FICHIERS
*/usr/share/ssri-by-traction/music.xm*
:   La musique de l'intro.

# VOIR AUSSI
<https://www.pouet.net/prod.php?which=19434>

# BOGUES
Le filtre de halo travaille sur une zone de 512×512 pixels de l'écran :
dans une fenêtre de moins de 512 pixels de haut, certaines scènes sont
mal dessinées.

# AUTEURS
**SSRI** a été réalisée par Traction ; portage Linux et OS X par
Waffle/ExHouse.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
