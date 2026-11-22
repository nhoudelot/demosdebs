% IXALANCE(1) ixalance 1.0.6 | Commandes utilisateur
% Packaged for Debian/Ubuntu by Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5
% Novembre 2026

# NOM

ixalance - lecteur des démos de The Black Lotus (fichiers .ixa)

# SYNOPSIS

**ixalance** [*options*] *démo.ixa* [*options*]

**ixalance** **-h**

# DESCRIPTION

**ixalance** est le système de chargement de démos iXalance, écrit par
le groupe The Black Lotus (TBL), puis porté sous Linux et SDL par Jarno
Paananen. Il charge les démos de TBL contenues dans des archives
**.ixa** (Stash, Astral Blur, Jizz…), exécute leur code 32 bits en mode
protégé et leur permet d'afficher les images et de jouer la musique.

Cette version Debian affiche les images avec SDL2 et joue la musique
avec libopenmpt au lieu du MIDAS Sound System. Chaque partie de la démo
choisit sa résolution (320×200, 640×480 ou 800×600) ; l'image est mise
à la taille de la fenêtre en gardant ses proportions, avec des bandes
noires si nécessaire. La fenêtre peut être redimensionnée.

Les options peuvent être placées avant ou après le fichier de la démo.

# OPTIONS

**-s***L***x***H*
:   Fixe la taille initiale de la fenêtre à *L*×*H* pixels (par exemple
    **-s1280x800**). La taille par défaut est 640×400.

**-d**
:   Écrit un journal de débogage dans
    *$XDG_STATE_HOME/ixalance/debug.txt*. Son emplacement est affiché
    sur la sortie d'erreur.

**-t**
:   Affiche le nombre d'images par seconde sur la sortie standard.

**-F**
:   Démarre en plein écran.

**-h**, **-\-help**
:   Affiche la liste des options et quitte.

Les options MIDAS du programme d'origine (**-m***x* fréquence de
mixage, **-o***x* mode de sortie, **-f***x* filtre, **-i**
suréchantillonnage) sont encore acceptées, mais sans effet.

# TOUCHES

**F**
:   Bascule entre le plein écran et la fenêtre. Le plein écran utilise
    la résolution du bureau (**SDL_WINDOW_FULLSCREEN_DESKTOP**).

**Échap**
:   Quitte le programme.

# FICHIERS

*$XDG_STATE_HOME/ixalance/debug.txt*
:   Journal de débogage écrit avec **-d**. Si **XDG_STATE_HOME** n'est
    pas défini, *~/.local/state/ixalance/debug.txt* est utilisé.

# CODE DE RETOUR

**0**
:   La démo est terminée, l'utilisateur a quitté avec **Échap**, ou
    **-h** a été donné.

**1**
:   Aucun fichier de démo n'a été donné, ou il est illisible.

# BOGUES

Seules les archives **.ixa** créées avec le système de démos de TBL
peuvent être lues : ce n'est pas un émulateur DOS. Le code des démos
est du code x86 32 bits natif, le programme n'existe donc que pour
i386.

# VOIR AUSSI

La page d'iXalance : <https://www.libsdl.org/projects/ixalance/>

La page d'origine d'iXalance/Linux : <http://www.s2.org/iXalance/>

# AUTEURS

Jurjen Katsman (The Black Lotus) a écrit le système iXalance d'origine.
Jarno Paananen <jpaana@s2.org> l'a porté sous Linux et SDL.

Paquet Debian/Ubuntu réalisé par Nicolas HOUDELOT <nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

iXalance is distributed under the GNU General Public License, version 2
or later.
