% reicast-joyconfig(6) Version 20.04 | Manuel utilisateur de reicast
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,reicast team
% 2026-11-28

# NOM
**reicast-joyconfig** - éditeur de correspondances de manettes pour reicast

# SYNOPSIS
**reicast-joyconfig** [**-h** | [**-d** *NUMÉRO*] [**-f** *FICHIER*]]

# DESCRIPTION
**reicast-joyconfig** vous aide à créer des correspondances de manettes
personnalisées pour l'émulateur Dreamcast **reicast**(6).

Sans option, il affiche la liste des périphériques disponibles, puis lance
l'assistant de correspondance :

    reicast-joyconfig

Pour créer une correspondance pour */dev/input/event3* :

    reicast-joyconfig -d 3

Pour créer une correspondance pour */dev/input/event3* et l'enregistrer dans
un fichier :

    reicast-joyconfig -d 3 -f ~/.local/share/reicast/mappings/ma_manette.cfg

# OPTIONS
**-h**, **\--help**
:   Affiche une aide courte.

**-d** *NUMÉRO*, **\--device-id** *NUMÉRO*
:   Crée une correspondance pour un périphérique précis. Le numéro est le X
    de */dev/input/eventX*.

**-f** *FICHIER*, **\--file** *FICHIER*
:   Enregistre la correspondance dans un fichier. Par défaut, elle est
    affichée sur la sortie standard.

# PROBLÈMES CONNUS
Avec une manette sans fil, allumez-la avant de créer la correspondance :
certaines manettes envoient des signaux « bouton appuyé/relâché » à
l'allumage, ce qui peut fausser la correspondance.

# PYTHON
Dans ce paquet, reicast-joyconfig fonctionne avec Python 3 et le module
evdev du paquet python3-evdev.

# AUTEURS
reicast est développé par de nombreuses personnes, listées sur
<https://github.com/reicast/reicast-emulator/graphs/contributors>.

C'est un logiciel libre, distribué sous les termes de la licence publique
générale GNU (version 2).

Cette page de manuel a été traduite par Claude Opus 5.5
<noreply@anthropic.com> d'après la page de manuel amont, pour le paquet
Debian, et relue par Nicolas HOUDELOT <nicolas@demosdebs.org>.

# VOIR AUSSI
**reicast**(6)
