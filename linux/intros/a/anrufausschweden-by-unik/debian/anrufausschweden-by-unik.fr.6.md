% anrufausschweden-by-unik(6) anruf aus schweden | Manuel de l'utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,unik
% 2026-11-26

# NOM
anrufausschweden-by-unik - lance anruf aus schweden, une intro 64k de unik

# SYNOPSIS
**anrufausschweden-by-unik** [*OPTION*]

# DESCRIPTION
anruf aus schweden est une intro 64k sortie par unik en septembre 2004. Elle
a terminé 1re de la compétition pc 64k à l'Evoke 2004.

Crédits : warp (code), tomic (graphismes 3D), dhg (musique).

Cette version est compilée depuis les sources Windows d'origine, portées
vers SDL2, avec libxmp pour la musique. L'intro dure environ deux minutes
et demie et quitte à la fin.

L'image 16:9 de l'intro est conservée en plein écran et quand la fenêtre
est redimensionnée, avec des bandes noires autour.

L'intro a besoin d'un pilote OpenGL qui gère les programmes ARB de
sommets et de fragments (GL_ARB_vertex_program, GL_ARB_fragment_program).

# TOUCHES
**Échap**, **q**
:   Quitte. Fermer la fenêtre quitte aussi.

**f**
:   Bascule entre le plein écran et la fenêtre.

# OPTIONS
**-f**, **\-\-fullscreen**
:   Lance l'intro en plein écran, à la résolution du bureau. C'est le
    choix par défaut.

**-w**, **\-\-window**
:   Lance l'intro dans une fenêtre de 1024x576, redimensionnable.

**-h**, **\-\-help**
:   Affiche une aide courte et quitte.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=13621

# AUTEURS
anruf aus schweden a été réalisée par unik : warp (Markus Gnauck, code),
tomic (graphismes 3D) et dhg (musique).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
