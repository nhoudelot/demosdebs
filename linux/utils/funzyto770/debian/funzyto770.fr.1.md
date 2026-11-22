% funzyto770(1) | Manuels utilisateur funzyto770
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sylvain Huet
% 2026-11-22

# NOM

funzyto770 - émulateur de micro-ordinateurs Thomson TO7 et TO7-70

# SYNOPSIS

**funzyto770** [**-k** *fichier_clavier*] [**-gray**] [**-mono**]

**funzyto770** **-h**

# DESCRIPTION

**funzyto770** émule les Thomson TO7 et TO7-70, micro-ordinateurs français
8 bits fondés sur le processeur Motorola 6809E. L'émulateur nécessite un
affichage X11 et émule le matériel suivant :

- processeur Motorola 6809E
- stylo optique (light pen)
- manettes de jeu (2)
- lecteur de cassette (.k7)
- cartouches ROM memo7 amovibles (16 ko chacune)

Au démarrage, l'émulateur charge le fichier de configuration du clavier
**keyto7**, la ROM haute du TO7 **romto770** et, si elle est présente, la
cartouche BASIC **memo7/basic** (voir **FICHIERS** pour l'ordre de
recherche). Il entre ensuite dans le moniteur interactif, où la commande
**go** lance l'émulation.

Le paquet Debian fournit une configuration de clavier par défaut, mais ni
la ROM du TO7-70 ni la cartouche BASIC : installez-les à part (voir
**FICHIERS**). Elles peuvent être extraites d'enregistrements de cassettes
avec **funzy_wav2k7**(1), **funzy_getrom**(1) et **funzy_getmemo7**(1).

## Moniteur

Le moniteur est une interface texte permettant de contrôler l'émulateur.
Les commandes disponibles sont les suivantes :

**go**
:   Démarrer ou reprendre l'émulation.

**reset**
:   Simuler l'appui sur le bouton reset du TO7.

**k7** *fichier*
:   Charger un nouveau fichier cassette (format .k7).

**seek** *hex*
:   Positionner la bande cassette (valeur hexadécimale).

**load** *fichier*
:   Charger une image de cartouche memo7.

**speed** [*hex*]
:   Régler le compteur de la boucle de ralentissement exécutée après chaque
    instruction émulée (hexadécimal). 0, la valeur par défaut, correspond à
    la vitesse maximale. Sans argument, affiche la valeur actuelle.
    Augmentez-la si l'émulation est trop rapide.

**dir**
:   Lister les fichiers du répertoire courant.

**cd** *répertoire*
:   Changer le répertoire courant.

**pwd**
:   Afficher le répertoire courant.

**q**
:   Quitter l'émulateur.

## Commandes souris pendant l'émulation

**Bouton droit**
:   Suspendre l'émulation et revenir au moniteur.

**Bouton du milieu**
:   Déplacer le stylo optique sur l'écran (maintenu enfoncé lors du
    déplacement).

**Bouton gauche**
:   Appuyer sur la pointe du stylo optique (déclencheur).

# OPTIONS

**-k** *fichier_clavier*
:   Fichier de configuration du clavier, généré par **funzy_enterkey**(1).
    Sans cette option, **keyto7** est cherché comme indiqué dans
    **FICHIERS**.

**-gray**
:   Utiliser une palette de niveaux de gris (pour les écrans en niveaux
    de gris).

**-mono**
:   Utiliser un rendu strictement monochrome (pour les écrans monochromes).

**-h**
:   Afficher une aide courte et quitter.

# FICHIERS

Chaque fichier est d'abord cherché dans le répertoire courant, comme le
faisait l'émulateur d'origine, puis dans le répertoire de l'utilisateur
indiqué ci-dessous, puis dans */usr/share/funzyto770/*.

*keyto7*, *$XDG_CONFIG_HOME/funzyto770/keyto7*
:   Fichier de configuration du clavier (68 codes de touches X11, un par
    ligne), écrit par **funzy_enterkey**(1). *$XDG_CONFIG_HOME* vaut
    *~/.config* par défaut.

*romto770*, *$XDG_DATA_HOME/funzyto770/romto770*
:   Image de la ROM haute du TO7-70 (6144 octets), obligatoire.
    *$XDG_DATA_HOME* vaut *~/.local/share* par défaut. Peut être extraite
    d'une cassette avec **funzy_getrom**(1).

*memo7/basic*, *$XDG_DATA_HOME/funzyto770/memo7/basic*
:   Image de la cartouche BASIC (16384 octets), chargée au démarrage si
    elle est trouvée. Peut être extraite d'une cassette avec
    **funzy_getmemo7**(1).

*/usr/share/funzyto770/romto770*
:   Image de la ROM du TO7-70 pour tout le système, non fournie par le
    paquet.

*/usr/share/funzyto770/keyto7*
:   Configuration de clavier par défaut fournie par le paquet Debian.

# EXEMPLES

Lancer l'émulateur avec la configuration clavier par défaut :

    funzyto770

Lancer l'émulateur avec une configuration clavier personnalisée :

    funzyto770 -k monclavier

Utiliser la cartouche BASIC extraite d'un enregistrement de cassette :

    funzy_wav2k7 basic.wav
    funzy_getmemo7 basic.k7
    mkdir -p ~/.local/share/funzyto770/memo7
    mv basic.rom ~/.local/share/funzyto770/memo7/basic

Une fois dans le moniteur, démarrer l'émulation :

    ok
    0000 > go

Charger un programme depuis une cassette et le lancer :

    ok
    0000 > k7 monprog.k7
    ok
    0000 > go

# VOIR AUSSI

**funzy_enterkey**(1), **funzy_getrom**(1), **funzy_getmemo7**(1),
**funzy_wav2k7**(1)

# BOGUES

L'émulation n'est pas synchronisée sur le temps réel : sur un ordinateur
récent, elle est bien plus rapide qu'un vrai TO7-70. Utilisez la commande
**speed** du moniteur pour la ralentir.

# AUTEURS

Écrit par Sylvain Huet en 1996. Empaquetage Debian par Nicolas HOUDELOT
<nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
