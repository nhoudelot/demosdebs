% rotistmeinekugel-by-rtificial(6) Version 1.0 | Manuel de rot! ist meine kugel
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rtificial
% 2026-11-28

# NOM
**rotistmeinekugel-by-rtificial** - lancer l'intro rot! ist meine kugel de Rtificial

# SYNOPSIS
**rotistmeinekugel-by-rtificial** [**\--help**]

# DESCRIPTION
**rot! ist meine kugel** (rmk) est une intro PC 64k sortie par Rtificial à
la Revision 2014, en avril 2014, où elle a terminé 5e de la compétition
d'intros PC 64k. C'est la première démo du groupe, réalisée pour Linux.

Ce paquet contient la version Linux finale (1920x1080), qui corrige
quelques défauts de la version de la party. Elle utilise SDL 1.2, fournie
par sdl12-compat au-dessus de SDL2, OpenGL et GLEW. L'intro tourne dans
une fenêtre : le plein écran d'origine a été retiré de l'exécutable, car
il est gênant avec plusieurs écrans.

# OPTIONS
**\--help**
:   Affiche une aide courte et quitte.

# FICHIERS
*/usr/lib/i386-linux-gnu/rotistmeinekugel-by-rtificial/rtificial-rmk-linux_1920_1080*
:   L'intro elle-même (exécutable 32 bits).

*/usr/lib/i386-linux-gnu/rotistmeinekugel-by-rtificial/libGLEW.so.1.6*
:   Lien vers la bibliothèque GLEW du système.

# BOGUES
C'est un exécutable 32 bits (i386) : il demande l'architecture i386 et le
pilote OpenGL 32 bits de votre carte graphique. Le lanceur impose le
pilote vidéo X11 de SDL (XWayland sous Wayland).

Avec les pilotes propriétaires NVIDIA récents, le shader « bloom1 » de
l'intro ne compile plus (*error C7623: implicit narrowing of type from
"vec2" to "float"*), et l'intro reste sur son écran de dix carrés gris.
Ce défaut ne peut pas être corrigé sans le code source.

# VOIR AUSSI
https://www.pouet.net/prod.php?which=62936

# AUTEURS
rot! ist meine kugel a été réalisée par Rtificial : code par \_vincent,
ro0mquy et Ps0ke, musique par Dr. B.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
