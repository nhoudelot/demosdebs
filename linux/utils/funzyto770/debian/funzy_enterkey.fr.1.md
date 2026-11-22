% funzy_enterkey(1) | Manuels utilisateur funzyto770
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Sylvain Huet
% 2026-11-22

# NOM

funzy_enterkey - définir interactivement la configuration clavier de funzyto770

# SYNOPSIS

**funzy_enterkey** [*fichier*]

**funzy_enterkey** **-h** | **\-\-help**

# DESCRIPTION

**funzy_enterkey** est un utilitaire X11 interactif qui crée le fichier de
configuration clavier **keyto7** utilisé par **funzyto770**(1). Il invite
l'utilisateur à appuyer sur chacune des 68 touches une par une : 58 touches
du clavier TO7 et 10 directions et boutons de manettes de jeu (5 par
manette).

Le programme ouvre une fenêtre X11 vide. Gardez le pointeur de la souris
dans cette fenêtre pendant toute la procédure. Le nom de chaque touche à
presser est affiché dans le terminal.

Sans argument, le fichier est écrit dans
*$XDG_CONFIG_HOME/funzyto770/keyto7* (*~/.config/funzyto770/keyto7* par
défaut) ; le répertoire est créé si nécessaire. **funzyto770**(1) lit ce
fichier automatiquement. Le chemin du fichier écrit est affiché à la fin.

Le paquet fournit déjà une configuration par défaut : ce programme n'est
utile que si les touches ne correspondent pas à votre clavier.

# OPTIONS

*fichier*
:   Écrire la configuration dans *fichier* au lieu de l'emplacement par
    défaut. Utilisez-la ensuite avec **funzyto770 -k** *fichier*.

**-h**, **\-\-help**
:   Afficher une aide courte et quitter.

# FICHIERS

*$XDG_CONFIG_HOME/funzyto770/keyto7*
:   Configuration clavier écrite par défaut : 68 codes de touches X11, un
    par ligne.

*/usr/share/funzyto770/keyto7*
:   Configuration par défaut fournie par le paquet Debian, utilisée par
    **funzyto770**(1) quand il n'existe pas de configuration personnelle.

# EXEMPLES

Définir sa propre configuration clavier :

    funzy_enterkey

Écrire une deuxième configuration et l'utiliser :

    funzy_enterkey ~/qwerty.keyto7
    funzyto770 -k ~/qwerty.keyto7

# VOIR AUSSI

**funzyto770**(1)

# BOGUES

Les codes de touches dépendent du serveur X : une configuration créée sur
un système peut ne pas fonctionner sur un autre.

# AUTEURS

Écrit par Sylvain Huet en 1994. Empaquetage Debian par Nicolas HOUDELOT
<nicolas@demosdebs.org>.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
