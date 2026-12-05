% vip-by-popsyteam(6) VIP 1 | Jeux
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,Popsy Team
% 2026-12-05

# NOM
vip-by-popsyteam - lance l'invitation MS-DOS VIP 1 de Popsy Team dans DOSBox-X

# SYNOPSIS
**vip-by-popsyteam** [**\-\-window** | **\-\-fullscreen** | **\-\-debug** | **\-\-version** | **\-\-help**]

# DESCRIPTION
**VIP 1** est une démo pour MS-DOS réalisée par le groupe français
Popsy Team, classée 2e dans la compétition de démos PC de l'Arf!Party
1999. Elle invite à la Very Important Party, organisée à Saint-Priest
près de Lyon en juillet 1999. La musique est jouée par MIDAS sur une
Gravis UltraSound ou une Sound Blaster.

Code : U2 et G-Hell. Graphismes 2D et design : G-Hell, KilliaN et U2.
Modélisation 3D : G-Hell et SirPsycho. Musique : remix par U2 de Tiara
de Symbiote.

**vip-by-popsyteam** lance la démo dans DOSBox-X, avec une Gravis
UltraSound émulée et la vitesse du processeur au maximum. Au démarrage,
le lanceur valide la configuration du son de MIDAS et choisit le mode
vidéo 4 (320x200, 32 bits par pixel). À la fin, la démo affiche le
texte de l'invitation en boucle : **Échap** la quitte, et DOSBox-X avec
elle.

DOSBox-X démarre en plein écran, sans sa barre de menu. **F12+F**
bascule entre plein écran et fenêtre, et **Ctrl+F9** quitte.

# OPTIONS
Une seule option peut être donnée.

**\-\-window**
:   Lance la démo dans une fenêtre.

**\-\-fullscreen**
:   Lance la démo en plein écran (par défaut).

**\-\-debug**
:   Lance DOSBox-X sur le lecteur de la démo, sans la lancer. Tapez
    **VIP** pour la lancer, ou **POPSY** pour voir les membres de Popsy
    Team.

**\-\-version**
:   Affiche le nom du lanceur et les informations de copyright, puis quitte.

**\-\-help**
:   Affiche l'aide de la commande et quitte.

# FICHIERS
*/usr/share/vip-by-popsyteam/VIP.EXE.init*
:   L'exécutable MS-DOS de la démo, avec ses données. Il s'ouvre
    lui-même en lecture-écriture : le lanceur en place une copie
    modifiable, nommée VIP.EXE, dans un dossier de travail propre à
    l'utilisateur, *$XDG_RUNTIME_DIR/vip-by-popsyteam*, supprimé à la
    fermeture de DOSBox-X.

*/usr/share/vip-by-popsyteam/POPSY.COM*
:   Un petit programme qui présente les membres de Popsy Team.

*/usr/share/vip-by-popsyteam/vip-by-popsyteam.conf*
:   La configuration de DOSBox-X utilisée par le lanceur.

# INFOS
https://www.pouet.net/prod.php?which=47

# BOGUES
Aucun bogue connu.

# VOIR AUSSI
**dosbox-x**(1)

# AUTEURS
La démo a été réalisée par Popsy Team.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
