% trx(6) Version 1.12 | Manuel utilisateur de TRX
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NOM
**trx** - moteur de Tomb Raider I-III: Community Edition

# SYNOPSIS
**trx** [*options*]

# DESCRIPTION
**TRX** est une réimplémentation libre de *Tomb Raider* (1996),
*Tomb Raider II* (1997) et *Tomb Raider III* (1998), réalisée par
LostArtefacts à partir de la décompilation des jeux originaux. Un seul moteur
fait tourner les trois jeux, leurs extensions et des niveaux personnalisés,
chacun avec les mécaniques de son moteur d'origine. Il corrige de nombreux
bogues et ajoute un rendu moderne, l'écran large et les hautes résolutions, un
mode photo, des mouvements supplémentaires, une console de développement, des
scripts Lua et de nombreuses options réglables dans le jeu.

Sans option, **trx** lance le dernier jeu utilisé, ou affiche la liste des
jeux disponibles. **tr1x**, **tr2x** et **tr3x** lancent directement un jeu.

Les données des jeux originaux sont nécessaires, voir **FICHIERS**.

# OPTIONS
**\--mod** *id*
:   Lance directement un jeu ou un mod. Les jeux de TRX sont **tr1**,
    **tr1-ub** (Unfinished Business), **tr1-demo-pc** (démo PC), **tr2**,
    **tr2-gm** (Golden Mask), **tr3**, **tr3-la** (The Lost Artifact) et
    **tr4** (en cours) ; **tr1-level**, **tr2-level**, **tr3-level** et
    **tr4-level** jouent un seul niveau indiqué par **\--level**. **\--help**
    liste les jeux dont les données sont installées.

**-e**, **\--engine** *1*|*2*|*3*|*4*
:   Choisit explicitement le moteur de jeu.

**-l**, **\--level** *chemin*|*num*
:   Lance un fichier de niveau, ou le niveau numéro *num* du jeu.

**-s**, **\--save** *num*|**q**[*num*]
:   Charge la sauvegarde de l'emplacement *num* (à partir de 1), ou une
    sauvegarde rapide.

**-q**, **\--quiet**
:   N'affiche que les erreurs dans le journal.

**\--test-record** *chemin*
:   Enregistre les actions de jeu dans un fichier.

**\--test-replay** *chemin*, **\--test-play** *chemin*
:   Rejoue les actions de jeu d'un fichier.

**\--headless**
:   Rejoue sans afficher de fenêtre.

**\--headless-fps** *num*
:   Fréquence d'images du rejeu sans fenêtre.

**\--check-lua-api**
:   Charge et scelle l'API Lua, puis quitte.

**\--debug-render-performance**
:   Affiche des informations de diagnostic après chaque image.

**-g**, **\--gold**
:   Lance l'extension Gold du jeu choisi (obsolète, utilisez **\--mod**).

**\--demo-pc**
:   Lance la démo PC de TR1 (obsolète, utilisez **\--mod tr1-demo-pc**).

**-h**, **\--help**
:   Affiche les options et les jeux disponibles, et quitte.

# FICHIERS
*/usr/share/games/trx/*
:   les fichiers libres de TRX (configuration, shaders, traductions,
    déroulement des jeux, scripts et injections de niveaux), installés par
    **trx-data**.

*$XDG_DATA_HOME/trx/*
:   le dossier de TRX pour l'utilisateur (par défaut *~/.local/share/trx/*).
    Le lanceur y crée à chaque démarrage des liens vers les fichiers de
    */usr/share/games/trx/* ; un fichier de l'utilisateur portant le même nom
    est utilisé à la place. Il contient *games/\<id\>/* avec les données de
    chaque jeu, les sauvegardes dans *saves/*, les captures dans
    *screenshots/* et le journal *TRX.log*.

*$XDG_DATA_HOME/trx/games/\<id\>/*
:   les données des jeux originaux de l'utilisateur, par exemple pour
    Tomb Raider I : *levels/\*.phd*, *fmv/* et *music/* ; pour Tomb Raider II :
    *levels/\*.tr2*, *main.sfx*, *fmv/* et *music/* ; pour Tomb Raider III :
    *levels/\*.tr2*, *main.sfx*, *audio/cdaudio.wad*, *cuts/* et *fmv/*. Les
    fichiers placés par l'administrateur dans
    */usr/share/games/trx/games/\<id\>/* y sont aussi reliés. Voir
    */usr/share/doc/trx/README.Debian*.

*$XDG_CONFIG_HOME/trx/*
:   la configuration (par défaut *~/.config/trx/*) : *TR1X.json5*,
    *TR2X.json5*, *TR3X.json5*, *shell.json5* et les historiques de la
    console.

*$XDG_CACHE_HOME/trx/*
:   le cache (par défaut *~/.cache/trx/*).

La configuration, les sauvegardes et les données des jeux originaux des
anciens paquets **tr1x** et **tr2x** (*~/.local/share/games/tr1x/*,
*/usr/share/games/tr1x/*, et de même pour tr2x) y sont copiées ou reliées au
premier démarrage.

# ENVIRONNEMENT
**TRX_DIR**, **TRX_CONFIG_DIR**, **TRX_CACHE_DIR**
:   définies par le lanceur avec les dossiers ci-dessus.

**TRX_GAMES_DIR**, **TRX_SAVES_DIR**, **TRX_SCREENSHOTS_DIR**
:   dossier des jeux, des sauvegardes et des captures (par défaut *games/*,
    *saves/* et *screenshots/* dans **TRX_DIR**).

# BOGUES
Les données des jeux originaux ne sont pas fournies. Les images des menus
viennent des paquets de ressources de LostArtefacts, qui ne sont pas fournis
non plus.

# VOIR AUSSI
**tr1x**(6), **tr2x**(6), **tr3x**(6)

Page du projet : <https://github.com/LostArtefacts/TRX>

# AUTEURS
TRX est développé par LostArtefacts.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
