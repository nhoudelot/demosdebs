% propulse(1) Version 0.9.6.1 | Commandes utilisateur
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,hukka
% 2026-11-23

# NOM

**propulse** - tracker multiplateforme compatible avec les modules Amiga ProTracker

# SYNOPSIS

**propulse**

# DESCRIPTION

**Propulse** est un tracker permettant de créer et de jouer des modules
compatibles Amiga ProTracker (.MOD), avec une interface inspirée d'Impulse
Tracker et de Schism Tracker.

Il dispose d'un moteur de lecture très fidèle, basé sur le travail de
8bitbubsy, lui-même issu d'un désassemblage du ProTracker original de
l'Amiga. Les cas de test tels que *black_queen.mod* et les modules de test
MPT sont joués correctement.

Les modules et les échantillons s'ouvrent avec les sélecteurs de fichiers
intégrés (**F9** et l'écran des échantillons), ou en déposant un fichier sur
la fenêtre.

Fonctionnalités :

- Raccourcis clavier familiers issus d'Impulse Tracker et de Schism Tracker
- Raccourcis clavier, palettes de couleurs, polices bitmap et dispositions
  d'écran entièrement configurables
- Export WAV avec bouclage et fondu de fin optionnels
- Éditeur d'échantillons intégré, piloté à la souris

# OPTIONS

**propulse** n'accepte aucune option ni aucun argument en ligne de commande.

# FORMATS PRIS EN CHARGE

**MOD**
:   Charge et enregistre les modules Amiga ProTracker, et charge les modules
    Ultimate SoundTracker à 15 échantillons, les modules NoiseTracker et les
    fichiers PowerPacked.

**P61A**
:   Importe les modules compressés au format The Player 6.1a.

**IT**, **S3M**
:   Importe les modules Impulse Tracker et Scream Tracker 3.

**Échantillons**
:   Raw, IFF 8SVX et WAV, ainsi que MP3 et Ogg Vorbis grâce à la
    bibliothèque BASS.

# TOUCHES

Voici les raccourcis globaux par défaut. **F1** affiche, sur chaque écran,
les raccourcis propres à cet écran. Tous peuvent être modifiés dans
*keyboard.ini*.

**Échap**
:   Menu principal.

**F1**, **Ctrl+F1**
:   Aide de l'écran courant, écran « À propos ».

**F2**, **F3**, **F11**, **F12**
:   Éditeur de motifs, liste des échantillons, liste d'ordre, configuration.

**F4**
:   Journal des messages.

**F5**, **F6**, **F7**, **F8**
:   Jouer le morceau, jouer le motif, jouer depuis le curseur, arrêter.

**F9**, **Ctrl+O**
:   Charger un module.

**F10**, **Ctrl+S**
:   Enregistrer sous, enregistrer le module courant.

**Maj+F10**
:   Rendre la sélection du motif dans un échantillon.

**Ctrl+1** à **Ctrl+4**
:   Couper ou rétablir le son d'une voie.

**Alt+Entrée**
:   Basculer en plein écran.

**Ctrl+Q**
:   Quitter.

# FICHIERS

*\$XDG_CONFIG_HOME/propulse/propulse.ini*
:   Réglages du programme. *\$XDG_CONFIG_HOME* vaut *~/.config* par défaut.

*\$XDG_CONFIG_HOME/propulse/keyboard.ini*
:   Raccourcis clavier.

*\$XDG_CONFIG_HOME/propulse/palette.ini*
:   Palette de couleurs courante.

*\$XDG_CONFIG_HOME/propulse/bookmarks-modules.ini*, *\$XDG_CONFIG_HOME/propulse/bookmarks-samples.ini*
:   Dossiers favoris des sélecteurs de modules et d'échantillons.

*/usr/share/propulse/data/*
:   Données partagées : polices bitmap, palettes de couleurs, dispositions
    d'écran, définitions des contrôleurs MIDI et texte d'aide.

# BOGUES

Merci de signaler les bogues sur <https://github.com/hukkax/Propulse/issues>.

# VOIR AUSSI

**schismtracker**(1)

# AUTEURS

Propulse a été écrit par hukka (Joel Toivonen) <https://github.com/hukkax>.
Son moteur de lecture est adapté de pt2play d'Olav Sørensen (8bitbubsy).

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.

# COPYRIGHT

Copyright 2016-2022 Joel Toivonen (hukka). Propulse is distributed under the
GNU Lesser General Public License version 3.
