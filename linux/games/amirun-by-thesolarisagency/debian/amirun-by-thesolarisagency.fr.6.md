% amirun-by-thesolarisagency(6) Version 1.1.5 | Manuel utilisateur d'AmiRun
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,The Solaris Agency
% 2026-11-28

# NOM
**amirun-by-thesolarisagency** - AmiRun, jeu de plates-formes de The Solaris Agency

# SYNOPSIS
**amirun-by-thesolarisagency** [**\--help**]

# DESCRIPTION
**AmiRun** est un jeu de plates-formes réalisé avec le moteur Godot par The
Solaris Agency (TSA), sorti en août 2020 et classé 1er de la compétition
interactive de la Novoque 2020.

Le héros doit se rendre au plus vite à Cologne, où se tient la party Evoke,
mais un grave accident survient au DevLab voisin et le chaos éclate.
Aidez-le pendant son périlleux voyage.

Les touches et le déroulement du jeu sont décrits dans le manuel du jeu,
*/usr/share/doc/amirun-by-thesolarisagency/tsa_29-09-2020_evoke-2020_ami-run_1-1-5_linux_Manual.pdf*.

# OPTIONS
**\--help**
:   Affiche l'aide du lanceur et quitte.

Le jeu tourne avec le moteur Godot 3 de la distribution : le lanceur
démarre **godot3-runner --main-pack** avec les données du jeu. Le jeu
s'ouvre en plein écran.

# FICHIERS
*/usr/share/amirun-by-thesolarisagency/AmiRun_v1.1.5_Linux.pck*
:   les données du jeu.

*~/.local/share/godot/app_userdata/AmiRun/*
:   les meilleurs scores, les réglages et le journal du jeu.

# BOGUES
Aucun bogue connu. Les données du jeu ont été créées avec Godot 3.2.3 et
fonctionnent avec les versions de Godot 3 plus récentes.

# VOIR AUSSI
Page Pouët : <https://www.pouet.net/prod.php?which=86766>

Page du projet : <https://suicide-rabbits.de/de/projekt/amirun-the-quest-for-the-party>

Page itch.io : <https://justepyx.itch.io/amirun>

# AUTEURS
AmiRun a été réalisé par The Solaris Agency : code et graphismes par Epyx,
musique et effets par Skyrunner, voix par AMItac.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
