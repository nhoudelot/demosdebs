% cannonball(6) Version 0.34 | Manuel utilisateur de CannonBall
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Chris White
% 2026-11-28

# NOM
**cannonball** - moteur amélioré pour le jeu de course d'arcade OutRun

# SYNOPSIS
**cannonball** [**-cfgfile** *fichier*] [**-file** *circuit*]

**cannonball** **-help**

# DESCRIPTION
**CannonBall** est une réimplémentation du moteur d'*OutRun*, le jeu de
course d'arcade de Yu Suzuki et Sega (1986). Le code 68000 et Z80 d'origine a
été réécrit en C++, ce qui apporte une fréquence d'images plus élevée, des
modes écran large et haute résolution, des modes contre-la-montre et continu,
et les circuits créés avec l'éditeur LayOut.

Le jeu de ROM d'OutRun révision B est nécessaire. Par défaut, il est lu dans
*/usr/share/games/cannonball/rom/* ; un autre dossier se règle avec
**rompath** dans le fichier de configuration. Renommez les fichiers si besoin,
ou laissez **crc32** activé pour qu'ils soient reconnus par leur contenu.

# OPTIONS
**-cfgfile** *fichier*
:   Lit et enregistre la configuration dans *fichier* au lieu de
    *~/.config/cannonball/config.xml*.

**-file** *circuit*
:   Charge un circuit créé avec l'éditeur LayOut.

**-help**
:   Affiche l'aide et quitte.

# TOUCHES
Les touches du jeu se redéfinissent dans le menu ou dans le fichier de
configuration.

**Flèches**
:   diriger (gauche, droite) et parcourir le menu.

**Z**, **X**
:   accélérer, freiner.

**Espace**
:   changer de vitesse.

**1**, **5**
:   démarrer, insérer une pièce.

**F1**
:   pause.

**F2**
:   avance d'une image (pendant la pause).

**F3**
:   active ou désactive le chronomètre.

**F5**
:   ouvre le menu.

**Échap**
:   quitte le jeu.

# FICHIERS
*/etc/cannonball/config.xml*
:   la configuration par défaut, copiée dans le dossier de l'utilisateur au
    premier lancement.

*$XDG_CONFIG_HOME/cannonball/config.xml*
:   la configuration de l'utilisateur (par défaut
    *~/.config/cannonball/config.xml*). Elle est écrite quand les réglages
    sont modifiés dans le menu.

*$XDG_DATA_HOME/cannonball/*
:   les meilleurs scores (par défaut *~/.local/share/cannonball/*), sauf si
    **savepath** désigne un autre dossier dans la configuration.

*/usr/share/games/cannonball/rom/*
:   le dossier par défaut des ROM d'OutRun.

*/usr/share/games/cannonball/res/*
:   les tilemaps pour l'écran large et les correspondances des manettes SDL.

# BOGUES
Aucun bogue connu. Les ROM ne sont pas fournies.

# VOIR AUSSI
Manuel de CannonBall : <https://github.com/djyt/cannonball/wiki/Cannonball-Manual>

Page du projet : <https://github.com/djyt/cannonball>

# AUTEURS
CannonBall a été écrit par Chris White (Reassembler).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, d'après la page de manuel
amont, et relue par Nicolas HOUDELOT <nicolas@demosdebs.org>.
