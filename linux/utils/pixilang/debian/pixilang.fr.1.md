% pixilang(1) Version 3.8.6f | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Alexander Zolotov (NightRadio),Mik Razuvaev (Goglus)
% 2026-11-23

# NOM

**pixilang** - interpréteur du langage de programmation orienté pixel

# SYNOPSIS

**pixilang** [*options*] [*fichier* [*argument* ...]]

**pixilang** **clearall**

**pixilang** **-?** | **\-\-help**

# DESCRIPTION

**Pixilang** est un langage de programmation orienté pixel destiné aux
petites applications graphiques et sonores, créé par Alexander Zolotov
(NightRadio) et Mik Razuvaev (Goglus) pour les non-programmeurs, les
auteurs de démos et les artistes.

*fichier* est un fichier source Pixilang (texte UTF-8, en général avec
l'extension *.pixi* ou *.txt*) ou un fichier de bytecode (*.pixicode*).
Le programme est compilé puis exécuté dans une fenêtre. Les arguments qui
suivent *fichier* ne sont pas lus par **pixilang** : ils sont transmis au
programme Pixilang.

Sans *fichier*, **pixilang** ouvre un navigateur de fichiers pour choisir
le programme à lancer. La même fenêtre donne accès aux préférences
(pilote audio, écran, échelle...) et au compilateur de bytecode.

Des programmes d'exemple et les bibliothèques *.pixi* qu'ils incluent sont
fournis par le paquet **pixilang-examples**, dans */usr/share/pixilang/*.

# OPTIONS

Les options doivent précéder *fichier*.

**-?**, **\-\-help**
:   Affiche une aide courte puis quitte. Cette option n'est reconnue
    qu'en premier argument.

**clearall**
:   Supprime tous les réglages et fichiers de travail de Pixilang
    (préférences, liste des fichiers récents, états sauvegardés), puis
    quitte.

**-ncl**
:   Désactive la journalisation dans la console.

**-nfl**
:   Désactive la journalisation dans le fichier journal.

**-cfg** *config*
:   Applique des options de configuration supplémentaires, au format
    *"OPTION1=VALEUR|OPTION2=VALEUR|..."*. Les noms d'options sont ceux du
    fichier de configuration (voir **FICHIERS**). Exemple :
    **pixilang -cfg "width=1280|height=720" demo.pixi**

**-c**
:   Compile *fichier* et enregistre le bytecode dans *fichier*.pixicode
    au lieu de l'exécuter.

**-i** *dossier*
:   Ajoute *dossier* au chemin de recherche des fichiers inclus par la
    directive **include**. Cette option peut être répétée.

**-id** *nombre*
:   Fixe l'identifiant de cette instance du moteur (de 0 à 255, 0 par
    défaut). Il choisit les fichiers où l'état du programme est
    sauvegardé, ce qui permet de lancer plusieurs instances en même temps.

# FICHIERS

*$XDG_CONFIG_HOME/Pixilang/pixilang_config.ini*
:   Fichier de configuration de l'utilisateur (par défaut dans
    *~/.config/Pixilang/*). Un fichier *pixilang_config.ini* du dossier
    courant est lu en premier. Un exemple commenté, qui décrit toutes les
    options (pilote et périphérique audio, fréquence d'échantillonnage,
    taille du tampon, taille de la fenêtre, plein écran, dossiers
    d'inclusion **pixi_idir**...), est installé sous
    */usr/share/doc/pixilang/examples/pixilang_config.ini*.

*$XDG_CONFIG_HOME/Pixilang/*
:   Réglages et fichiers de travail de l'interface, supprimés par
    **pixilang clearall**.

*/tmp/pixilang_log.txt*
:   Fichier journal, désactivé par **-nfl**.

*/usr/share/pixilang/examples/*, */usr/share/pixilang/lib/*
:   Programmes d'exemple et bibliothèques (paquet **pixilang-examples**).
    Copiez-les dans un dossier accessible en écriture avant de lancer les
    exemples qui enregistrent des fichiers.

# ENVIRONNEMENT

**XDG_CONFIG_HOME**
:   Dossier de base du dossier de configuration. *~/.config* est utilisé
    si la variable est absente ou vide.

# BOGUES

Les exemples du dossier *native_library* ont besoin d'une bibliothèque
native : les bibliothèques précompilées de l'archive amont ne sont pas
installées, recompilez *library.so* avec le *Makefile* fourni.

Signalez les bogues du paquet Debian au mainteneur, et les bogues amont
sur <https://warmplace.ru/forum/>.

# VOIR AUSSI

**ffmpeg**(1)

Manuel en ligne : <https://warmplace.ru/soft/pixilang/manual.php>

# AUTEURS

Pixilang a été écrit par Alexander Zolotov (NightRadio) et Mik Razuvaev
(Goglus), <https://warmplace.ru/>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Pixilang is distributed under the MIT license. The example programs and
libraries are in the public domain, unless another license is given
inside the file.
