% tr3x(6) Version 1.12 | Manuel utilisateur de TRX
% Nicolas HOUDELOT <nicolas@demosdebs.org>,Claude Opus 5.5,LostArtefacts
% 2026-11-29

# NOM
**tr3x** - réimplémentation libre de Tomb Raider III

# SYNOPSIS
**tr3x** [*options*]

# DESCRIPTION
**tr3x** lance *Tomb Raider III* (1998) avec le moteur TRX de LostArtefacts :
il exécute **trx \--mod tr3** avec les options données. TRX corrige de
nombreux bogues du jeu original et ajoute un rendu moderne, l'écran large et
les hautes résolutions, des graphismes améliorés et de nombreuses options.

Les données du jeu original sont nécessaires (CD-ROM PC de Tomb Raider III,
GOG ou Steam) : copiez les fichiers *.tr2* de *data/* dans
*~/.local/share/trx/games/tr3/levels/*, *data/main.sfx* dans
*~/.local/share/trx/games/tr3/*, *audio/cdaudio.wad* dans
*~/.local/share/trx/games/tr3/audio/*, et les dossiers *cuts/* et *fmv/* dans
*~/.local/share/trx/games/tr3/*. Les niveaux de l'extension The Lost Artifact
vont dans *~/.local/share/trx/games/tr3-la/levels/* et son *main.sfx* dans
*~/.local/share/trx/games/tr3-la/* ; lancez
**tr3x \--mod tr3-la** pour y jouer.

# OPTIONS
Les options de **trx**(6). Une option **\--mod** donnée à **tr3x** remplace
**tr3**.

# FICHIERS
Voir **trx**(6) et */usr/share/doc/trx/README.Debian*.

# VOIR AUSSI
**trx**(6), **tr1x**(6), **tr2x**(6)

# AUTEURS
TRX est développé par LostArtefacts.

Cette page de manuel a été écrite par Claude Opus 5.5
<noreply@anthropic.com> pour le paquet Debian, et relue par Nicolas
HOUDELOT <nicolas@demosdebs.org>.
