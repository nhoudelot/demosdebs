% bashoholics-by-boozoholics(6) Version 1.0 | Manuel utilisateur de Bashoholics
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Boozoholics
% 2026-11-30

# NOM
**bashoholics-by-boozoholics** - Bashoholics, démo de Boozoholics

# SYNOPSIS
**bashoholics-by-boozoholics** [**\--help**]

# DESCRIPTION
**Bashoholics** est une démo de Boozoholics, sortie en novembre 2006. Elle a été
classée 3e du concours de démos de Kindergarden 2006.

La démo est un script bash, qui s'exécute dans un terminal d'au moins 60
colonnes et 20 lignes. Elle est prévue pour 80x24 : elle s'adapte aux tailles
supérieures, avec un aspect différent. La musique est jouée par **mpg321**(1) et
les calculs sont faits par **bc**(1).

La démo précalcule d'abord ses effets, pendant que « Loading.. » est affiché.
Appuyez sur Ctrl+C pour quitter.

# OPTIONS
**\--help**
:   Affiche l'aide du lanceur et quitte.

# FICHIERS
*\$XDG_RUNTIME_DIR/bashoholics.XXXXXXXXXX*
:   Dossier temporaire privé, supprimé à la fin. Il est créé dans */tmp* quand
    **XDG_RUNTIME_DIR** n'est pas définie.

# BOGUES
Les effets sont synchronisés avec la musique : ils sont en retard sur un
ordinateur lent.

# VOIR AUSSI
**bash**(1), **bc**(1), **mpg321**(1)

Page Pouët : <https://www.pouet.net/prod.php?which=27080>

# AUTEURS
Boozoholics.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
