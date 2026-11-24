% rocket(1) Version 0.11.0 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Rocket contributors
% novembre 2026

# NOM

rocket - éditeur de sync-tracker pour les productions demoscène

# SYNOPSIS

**rocket** [*FICHIER*.rocket]

# DESCRIPTION

**rocket** est l'éditeur graphique de Rocket, un sync-tracker : un outil
qui synchronise la musique et les visuels des productions demoscène. Il est
fourni par le paquet **rocket-sync-tracker**.

L'éditeur est organisé comme un tracker musical : les pistes (colonnes)
contiennent des variables nommées, et les lignes représentent des instants
discrets. Des images-clés peuvent être placées sur n'importe quelle ligne,
et Rocket interpole entre deux images-clés voisines selon le mode
d'interpolation choisi pour chacune.

Pendant le développement, la démo est liée à **librocket** (C, paquet
**librocket-dev**) ou utilise **jsRocket** (JavaScript, paquet
**node-jsrocket**). Elle se connecte à l'éditeur, qui pilote la position de
lecture et lui transmet chaque modification en temps réel. Pour la version
finale, la démo est compilée en mode lecteur et relit les données exportées
depuis l'éditeur, sans connexion réseau.

# OPTIONS

*FICHIER*.rocket
:   Ouvre ce fichier de projet au démarrage. Un seul fichier est accepté :
    avec plus d'arguments, l'éditeur affiche un message d'usage.

Le programme n'a pas d'autre option, en dehors des options standard de Qt
(par exemple **-platform**, **-style** ou **-geometry**), décrites dans la
documentation de Qt.

# MODES D'INTERPOLATION

**Step** (palier)
:   Renvoie toujours la valeur exacte de l'image-clé (aucune interpolation).

**Linear** (linéaire)
:   Interpole linéairement entre la valeur de l'image-clé courante et celle
    de la suivante.

**Smooth** (lissé)
:   Applique une interpolation en S (smooth-step) entre les deux valeurs.

**Ramp** (rampe)
:   Comme Linear, avec une élévation à une puissance du facteur
    d'interpolation.

# RACCOURCIS CLAVIER

## Navigation

**Haut**/**Bas**/**Gauche**/**Droite**
:   Déplacer le curseur.

**Tab**/**Maj+Tab**
:   Passer à la piste suivante ou précédente.

**PgUp**/**PgDn**
:   Déplacer le curseur de 16 lignes vers le haut ou le bas.

**Début**/**Fin**
:   Aller à la première ou à la dernière ligne.

**Ctrl+Début**/**Ctrl+Fin**
:   Aller à la première ou à la dernière piste.

**Ctrl+Gauche**/**Ctrl+Droite**
:   Déplacer la piste courante vers la gauche ou la droite.

**k**
:   Poser ou retirer un signet sur la ligne courante.

**Alt+PgUp**/**Alt+PgDn**
:   Aller au signet précédent ou suivant.

**Ctrl+1** ... **Ctrl+8**, **Ctrl+9**
:   Afficher l'onglet de page indiqué, ou le dernier.

## Édition

*valeur*, puis **Entrée**
:   Taper un nombre commence l'édition de l'image-clé sous le curseur ;
    **Entrée** la valide et **Échap** l'annule.

**Suppr**
:   Supprimer les images-clés de la sélection.

**i**
:   Passer au mode d'interpolation suivant.

**Maj+Haut**/**Bas**/**Gauche**/**Droite**
:   Étendre la sélection.

**Ctrl+A**, **Ctrl+T**
:   Tout sélectionner, ou sélectionner la piste courante.

**Ctrl+C**, **Ctrl+X**, **Ctrl+V**
:   Copier, couper et coller.

**Ctrl+Z**, **Maj+Ctrl+Z**
:   Annuler et rétablir.

**Ctrl+B**
:   Décaler (biaiser) les images-clés sélectionnées d'une valeur donnée.

**Maj+Ctrl+Haut**/**Maj+Ctrl+Bas**
:   Décalage rapide de la sélection de +0,1/-0,1.

**Ctrl+Haut**/**Ctrl+Bas**
:   Décalage rapide de la sélection de +1/-1.

**Ctrl+PgUp**/**Ctrl+PgDn**
:   Décalage rapide de la sélection de +10/-10.

**Maj+Ctrl+PgUp**/**Maj+Ctrl+PgDn**
:   Décalage rapide de la sélection de +100/-100.

**Ctrl+R**
:   Fixer le nombre de lignes du document.

## Fichiers et lecture

**Ctrl+N**, **Ctrl+O**, **Ctrl+S**, **Maj+Ctrl+S**
:   Nouveau, ouvrir, enregistrer et enregistrer sous.

**Ctrl+E**
:   Export distant : demande à la démo connectée d'écrire ses fichiers de
    pistes.

**Espace**
:   Mettre en pause ou relancer la démo connectée.

**Ctrl+Q**
:   Quitter.

# FICHIERS

*\*.rocket*
:   Fichier de projet XML contenant toutes les pistes et images-clés d'une
    production.

*$XDG_CONFIG_HOME/GNU Rocket Foundation/GNU Rocket Editor.conf*
:   Réglages de l'utilisateur : fichiers récents et police des pistes.
    **$XDG_CONFIG_HOME** vaut *~/.config* par défaut.

*/usr/share/rocket-sync-tracker/examples/*
:   Exemple en C++ (paquet **librocket-dev**).

*/usr/share/javascript/jsrocket/*
:   Versions de jsRocket pour navigateur (paquet **node-jsrocket**).

# NOTES

L'éditeur écoute sur le port TCP **1338** pour les démos liées à
**librocket**, et sur le port WebSocket **1339** pour les démos web qui
utilisent **jsRocket**. Les deux serveurs écoutent sur toutes les interfaces
réseau.

Une démo est compilée en mode lecteur en définissant le symbole
préprocesseur **SYNC_PLAYER**, et liée à *librocket-player.a* au lieu de
*librocket.a*.

# BOGUES

Signaler les bogues sur <https://github.com/rocket/rocket/issues>.

# VOIR AUSSI

*/usr/share/doc/rocket-sync-tracker/README.md*,
<https://github.com/rocket/rocket>

# AUTEURS

Rocket a été écrit par Erik Faye-Lund et les contributeurs de Rocket.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Rocket est distribué sous la licence zlib.
