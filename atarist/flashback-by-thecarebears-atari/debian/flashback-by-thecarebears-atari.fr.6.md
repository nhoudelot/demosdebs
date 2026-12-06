% flashback-by-thecarebears-atari(6) Flashback | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Carebears
% 2026-12-06

# NOM
flashback-by-thecarebears-atari - lance la démo Atari ST Flashback de The Carebears dans Hatari

# SYNOPSIS
**flashback-by-thecarebears-atari** [**\-\-window** | **\-\-fullscreen** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**Flashback** est une démo pour Atari ST réalisée par le groupe suédois
The Carebears, sortie en 1993 sur disquette.

**flashback-by-thecarebears-atari** lance la démo dans l'émulateur
Hatari, comme un Atari ST avec 2 Mo de mémoire et la ROM EmuTOS, avec
l'image de la disquette dans le lecteur A:, protégée en écriture. La
démo démarre depuis la disquette : le chargement dure environ 40
secondes sur un écran noir.

Hatari démarre en plein écran, sans sa barre d'état. **F11** (ou **AltGr+F**) bascule entre plein écran et
fenêtre, **F12** ouvre les options de Hatari, **AltGr+X** bascule la
vitesse maximale (pour charger plus vite) et **AltGr+Q** quitte, sans
confirmation.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance la démo dans une fenêtre.

**\-\-fullscreen**
:   Lance la démo en plein écran (par défaut).

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/flashback-by-thecarebears-atari/FLASH.MSA*
:   L'image de la disquette de la démo.

*/usr/share/hatari/tos.img*
:   L'image ROM d'EmuTOS, du paquet hatari-emutos.

*~/.config/hatari/hatari.cfg*
:   La configuration de Hatari (son, affichage, clavier...). Les options
    données par le lanceur sont prioritaires.

# INFOS
https://www.pouet.net/prod.php?which=11784

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**hatari**(1)

# AUTEURS
La démo a été réalisée par The Carebears.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
