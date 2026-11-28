% eduke32(6) Version 20250704 | Manuel utilisateur d'EDuke32
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,EDuke32 team
% 2026-11-28

# NOM
**eduke32** - portage du code source du jeu de tir Duke Nukem 3D

# SYNOPSIS
**eduke32** [*fichiers*] [*options*]

# DESCRIPTION
**EDuke32** est un portage amélioré du code source de *Duke Nukem 3D*, sorti
par 3D Realms en 1996 sur le moteur Build. Il ajoute un rendu OpenGL
(Polymost) avec textures et modèles haute résolution, des modes écran large,
la visée à la souris, un système de scripts étendu pour les mods, et des modes
de compatibilité pour NAM, NAPALM et WWII GI.

Les données du jeu (*DUKE3D.GRP* de la version complète, Atomic ou
shareware) ne sont pas fournies. Placez-les dans *~/.config/eduke32/* ou dans
*/usr/share/games/eduke32/*. Une fenêtre de démarrage permet de choisir les
données et les réglages vidéo.

Les fichiers donnés en ligne de commande peuvent être de type *grp*, *zip*,
*map*, *con* ou *def*.

# OPTIONS
**-cfg** *fichier.cfg*
:   Utilise un autre fichier de configuration.

**-connect** *hôte*, **-server**
:   Rejoint ou lance une partie multijoueur.

**-c***N*
:   Mode multijoueur : 1 = deathmatch, 2 = coopération, 3 = deathmatch sans
    réapparition.

**-d** *fichier.edm*|*N*
:   Joue une démo.

**-g** *fichier.grp*
:   Charge des données de jeu supplémentaires.

**-game_dir** *dossier*
:   Indique le dossier des données du jeu.

**-gamegrp** *fichier.grp*
:   Choisit le fichier grp principal.

**-h** *fichier.def*
:   Charge un autre fichier de définitions.

**-j** *dossier*
:   Ajoute un dossier à la liste de recherche.

**-l***N*, **-v***N*, **-s***N*
:   Commence au niveau *N*, à l'épisode *N*, en difficulté *N*.

**-map** *fichier.map*
:   Charge une carte externe.

**-mh** *fichier.def*, **-mx** *fichier.con*
:   Ajoute un module de définitions, ou de script CON.

**-x** *game.con*
:   Charge un script CON personnalisé.

**-m**
:   Désactive les ennemis.

**-noffire**
:   Désactive les tirs amis.

**-nam**, **-napalm**, **-ww2gi**
:   Mode de compatibilité NAM, NAPALM ou WWII GI.

**-name** *nom*
:   Nom du joueur en multijoueur.

**-noautoload**
:   Désactive le chargement du dossier autoload.

**-nologo**
:   Saute l'animation d'introduction.

**-ns**, **-nm**
:   Désactive le son, désactive la musique.

**-q***N*
:   Simule une partie multijoueur à *N* joueurs (**-a** : joueurs contrôlés
    par l'IA).

**-r**
:   Enregistre une démo.

**-rts** *fichier.rts*
:   Charge une banque de sons Remote Ridicule personnalisée.

**-setup**, **-nosetup**
:   Active ou désactive la fenêtre de démarrage.

**-t***N*
:   Réapparition : 1 = ennemis, 2 = armes, 3 = objets, x = tout.

**-u***#########*
:   Ordre préféré des armes (par défaut 3425689071).

**-usecwd**
:   Lit les données et la configuration dans le dossier courant.

**-cachesize** *N*
:   Taille du cache en Ko.

**-conversion** *AAAAMMJJ*
:   Choisit la version des scripts CON, pour les anciens mods.

**-rotatesprite-no-widescreen**
:   Étire les dessins des scripts sur tout l'écran.

**-z***N*, **-condebug**
:   Débogage ligne par ligne de la compilation CON au niveau *N*.

**-?**, **-help**, **\--help**
:   Affiche l'aide. **-debughelp** affiche les options de débogage.

# FICHIERS
*~/.config/eduke32/*
:   la configuration (*eduke32.cfg*, *settings.cfg*), les sauvegardes, les
    captures d'écran et les données de l'utilisateur. Ce dossier est créé au
    premier lancement, sauf avec **-usecwd**.

*/usr/share/games/eduke32/*, */usr/local/share/games/eduke32/*
:   les données du jeu pour tout le système.

# BOGUES
Aucun bogue connu. Les données du jeu ne sont pas fournies.

# VOIR AUSSI
**mapster32**(6)

Wiki d'EDuke32 : <https://wiki.eduke32.com/>

# AUTEURS
EDuke32 est développé par l'équipe EDuke32, à partir du moteur Build de Ken Silverman et du
code source de Duke Nukem 3D de 3D Realms.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
