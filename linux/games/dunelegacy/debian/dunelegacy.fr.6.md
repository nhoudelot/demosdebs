% dunelegacy(6) Version 0.99.5 | Manuel utilisateur de Dune Legacy
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Richard Schaller
% 2026-11-29

# NOM
**dunelegacy** - réimplémentation moderne du jeu de stratégie Dune II

# SYNOPSIS
**dunelegacy** [**\--showlog**] [**-f** | **\--fullscreen** | **-w** | **\--window**] [**\--PlayerName=***nom*] [**\--ServerPort=***port*]

# DESCRIPTION
**Dune Legacy** est une réimplémentation de *Dune II*, le premier jeu de
stratégie en temps réel. Il reste aussi proche que possible du jeu original,
tout en ajoutant les fonctions d'interface des jeux de stratégie modernes,
comme la sélection de plusieurs unités, et le multijoueur en réseau.

Dirigez l'une des trois maisons interplanétaires, Atréides, Harkonnen ou
Ordos, et récoltez le plus d'épice possible dans les dunes. Raffinez vos
réserves d'épice en crédits et bâtissez une armée capable de contrer les
autres maisons.

Les fichiers PAK du Dune II original (graphismes, sons et scénarios) sont
nécessaires. Copiez-les dans *~/.local/share/games/dunelegacy/data/* (ou dans
*/usr/share/games/dunelegacy/* pour tous les utilisateurs).

# OPTIONS
**\--showlog**
:   Affiche le journal dans la console au lieu de l'écrire dans le fichier
    journal.

**-f**, **\--fullscreen**
:   Lance le jeu en plein écran.

**-w**, **\--window**
:   Lance le jeu dans une fenêtre.

**\--PlayerName=***nom*
:   Règle le nom du joueur.

**\--ServerPort=***port*
:   Règle le port du serveur multijoueur.

Les réglages donnés en ligne de commande sont enregistrés dans le fichier de
configuration.

# FICHIERS
*$XDG_DATA_HOME/games/dunelegacy/*
:   le dossier de l'utilisateur (par défaut
    *~/.local/share/games/dunelegacy/*) : configuration *Dune Legacy.ini*,
    journal *Dune Legacy.log*, fichiers PAK du jeu original dans *data/*,
    sauvegardes dans *save/* et *mpsave/*, cartes dans *maps/*, rediffusions
    dans *replay/* et mods dans *mods/*.

*/usr/share/games/dunelegacy/*
:   les données de Dune Legacy (LEGACY.PAK, OPENSD2.PAK, GFXHD.PAK, cartes,
    traductions).

# BOGUES
Aucun bogue connu. Les fichiers de données du Dune II original ne sont pas
fournis.

# VOIR AUSSI
Page du projet : <https://sourceforge.net/projects/dunelegacy>

# AUTEURS
Dune Legacy a été écrit par Richard Schaller et l'équipe de Dune Legacy.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
