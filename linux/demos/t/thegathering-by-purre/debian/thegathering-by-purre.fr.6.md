% thegathering-by-purre(6) The Gathering | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Purre
% 2026-12-03

# NOM
thegathering-by-purre - lance la démo The Gathering de Purre

# SYNOPSIS
**thegathering-by-purre**

**thegathering-by-purre** **\-\-help**

# DESCRIPTION
**The Gathering** est une démo Linux publiée par Purre en avril 2017 :
une scène en ray marching, dessinée par un fragment shader. Elle a fini
6e de la compétition de démos de The Gathering 2017.

La démo tourne en plein écran. Appuyez sur **Échap** pour quitter.

# OPTIONS
**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/lib/x86_64-linux-gnu/thegathering-by-purre/ShaderViewer*
:   L'exécutable publié par Purre, lancé par **thegathering-by-purre**.

*/usr/share/thegathering-by-purre/music.bmm*
:   Musique de la démo.

# INFOS
https://www.pouet.net/prod.php?which=69753

# BOGUES
L'exécutable plante quand il quitte (erreur de segmentation dans le
thread audio, qui lit encore la musique une fois celle-ci fermée).
L'archive ne contient pas la texture *text.png* : Qt affiche
« QOpenGLTexture::setData() tried to set a null image » au démarrage.

# AUTEURS
La démo a été réalisée par Purre.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
