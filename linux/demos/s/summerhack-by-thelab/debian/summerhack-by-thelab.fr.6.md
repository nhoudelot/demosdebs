% summerhack-by-thelab(6) Version 1.0+git20221216 | Manuel utilisateur de Summer Hack
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Lab
% 2026-12-02

# NOM
**summerhack-by-thelab** - Summer Hack, démo de The Lab

# SYNOPSIS
**summerhack-by-thelab** [**-m**] [**-r** [**-f** *ips*] [**-p** *chemin*]] [**-h**]

# DESCRIPTION
**Summer Hack** est une démo OpenGL de The Lab, sortie le 2005-09-15 et
réalisée avec le moteur 3dengfx, sur une musique de Tourmpadakis.

Le paquet Debian est compilé depuis les sources et porté en SDL2. La démo
est rendue en 1440x1080 et démarre en plein écran ; dans une fenêtre, qui
peut être redimensionnée, le format 4:3 est conservé avec des bandes
noires.

# OPTIONS
**-m**
:   Active ou coupe la musique (active par défaut).

**-r**
:   Enregistre la démo sous forme d'une suite d'images Targa au lieu de
    la jouer.

**-f** *ips*
:   Nombre d'images par seconde de l'enregistrement de **-r** (25 par
    défaut).

**-p** *chemin*
:   Dossier des images de **-r** (*frames* par défaut, relatif au dossier
    courant).

**-h**
:   Affiche l'aide de la commande.

# CONTRÔLES AU CLAVIER ET À LA SOURIS
**f**
:   Bascule entre plein écran et fenêtre.

**Échap**, **q**
:   Quitte. Fermer la fenêtre quitte aussi la démo.

**a**, **z**
:   Rapproche ou éloigne la caméra (aussi avec la molette de la souris).

Bouton droit de la souris
:   Glisser pour tourner et déplacer la caméra.

**\`** (accent grave)
:   Enregistre une capture d'écran (Targa) dans le dossier courant.

# FICHIERS
*/usr/share/summerhack-by-thelab/3dengfx.conf*
:   Résolution et réglage du plein écran de la démo.

*/usr/share/summerhack-by-thelab/data/*
:   Images, modèles 3D, courbes, systèmes de particules et musique de la
    démo.

*$XDG_STATE_HOME/summerhack-by-thelab/3dengfx.log*
:   Journal du moteur 3dengfx (par défaut
    *~/.local/state/summerhack-by-thelab/3dengfx.log*).

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=18823>

3dengfx : <https://github.com/jtsiomb/3dengfx>

# AUTEURS
Code de la démo par Nuclear, moteur 3D par Nuclear et Samurai, système
sonore par Savvy, musique de Tourmpadakis.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT
Released under the GNU General Public License.
