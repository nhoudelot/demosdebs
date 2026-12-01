% fit039boy-by-fit(6) Version 1.0+1 | Manuel utilisateur de fit-039: Boy
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Fit
% 2026-12-01

# NOM
**fit039boy-by-fit** - fit-039: Boy, démo de Fit

# SYNOPSIS
**fit039boy-by-fit** [**-w**] [**-nofsaa**] [**-nosound**] [**-text**]
[**-pink**] [**-res** *X* *Y*]

# DESCRIPTION
**fit-039: Boy** est une démo de Fit, sortie en juin 2008. Elle a été classée
1re du concours de démos de l'Icons 2008.

La démo démarre en plein écran, sauf avec **-w**. La fenêtre peut être
redimensionnée, et le ratio 4:3 est conservé.

# OPTIONS
**-w**
:   Exécute la démo dans une fenêtre.

**-nofsaa**
:   N'utilise pas l'anticrénelage plein écran (laid mais rapide).

**-nosound**
:   Exécute la démo sans le son.

**-text**
:   Affiche aussi l'image sous forme de texte dans le terminal.

**-res** *X* *Y*
:   Définit la taille de la fenêtre. Utilisez une taille 4:3.

**-pink**
:   Exécute la version alternative de la démo. Elle a besoin de
    *carrot_porn.mp3*, qui n'est pas dans le paquet.

# TOUCHES
**f**
:   Bascule entre le plein écran et la fenêtre.

**q**, **Échap**
:   Quitte la démo.

# EXEMPLES
Exécuter la démo en mode texte dans le terminal :

    fit039boy-by-fit -w -text -res $COLUMNS $LINES

# FICHIERS
*/usr/share/fit039boy-by-fit/data/carrot_porn.mp3*
:   La musique de **-pink**, à télécharger depuis
    <http://ftp.kameli.net/pub/fit/boy/carrot_porn.mp3>.

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=50696>

# AUTEURS
fit-039: Boy a été réalisée par Marq (code, graphismes) et roz (musique).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
