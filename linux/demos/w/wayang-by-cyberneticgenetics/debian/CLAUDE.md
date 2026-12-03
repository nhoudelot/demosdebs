# wayang-by-cyberneticgenetics — Paquet Debian

## Présentation

Démo Linux de **Cybernetic Genetics** (Travis/code, Grass/visuel, Cardinal/musique), sortie à la SceneCON 2009 (4e place). Raconte l'histoire de Jatajus, le vautour qui tente de sauver Sita du roi Ravana — inspirée du théâtre d'ombres indonésien (Wayang) et du Ramayana.

- Page Pouët : <https://www.pouet.net/prod.php?which=53381>
- Archive amont : <https://files.scene.org/view/parties/2009/scenecon09/demo/cg_wayang_final.tar.gz>
- Responsable : Nicolas HOUDELOT `<nicolas@demosdebs.org>`
- Licence : GPL-3.0 (sans « or later », d'après `file_id.diz`)

## Structure des paquets

| Paquet | Architecture | Contenu |
|---|---|---|
| `wayang-by-cyberneticgenetics` | any | binaire (`/usr/bin/`), icône, fichier `.desktop`, pages de manuel (anglais et français) |
| `wayang-by-cyberneticgenetics-data` | all (Multi-Arch: foreign) | données dans `/usr/share/wayang-by-cyberneticgenetics/data/` |

Le binaire dépend de `wayang-by-cyberneticgenetics-data (>= ${source:Upstream-Version})` : le paquet `all` n'est construit que sur resolute et copié dans les autres distributions par les `pulls` de reprepro.

## Construction

```
autopdebuild test_stable_amd64 test          # essai
CROSS_BUILD=yes autopdebuild trixie_arm64 test
autopdebuild automatic demosdebs             # publication (all_pc_rpi)
```

Options de `debian/rules` : `hardening=+all optimize=+lto`, et `dh_fixperms` surchargé pour `wayang.ogg` (644). Les pages de manuel `.6` sont générées par autopdebuild depuis `debian/*.6.md`.

## Patches (debian/patches/)

| Fichier | Objet |
|---|---|
| `01_adapt_makefile.patch` | Modernise le Makefile (pkg-config, `gnu90`) |
| `02_remove_fullscreen.patch` | Démarre en fenêtre au lieu du plein écran |
| `03_adapt_path.patch` | Chemin des données : `/usr/share/wayang-by-cyberneticgenetics/data/` |
| `04_set_window_title.patch` | Titre de la fenêtre |
| `05_update_png16.patch` | Migration vers l'API `libpng16` |
| `06_migrate_to_SDL2.patch` | Migration de SDL1 vers SDL2 (VSync, `AUDIO_S16SYS`…) |
| `07_better_quit.patch` | Quitter avec `q` ou le bouton de fermeture |
| `08_resizable_window.patch` | Fenêtre redimensionnable avec conservation du rapport 4:3 |
| `09_add_fullscreen_key.patch` | Touche `f` pour basculer en plein écran |
| `10_fix_64bit_portability.patch` | `uint32_t` au lieu de `unsigned long int` dans `movements.h/c` |
| `11_makefile_use_cppflags.patch` | `CPPFLAGS` (fortify), `CFLAGS` à l'édition de liens, `LDLIBS`, `CC`/`PKG_CONFIG` non forcés |
| `12_check_movement_bounds.patch` | Index des tables de mouvements borné, `fopen` vérifié |
| `13_run_without_audio.patch` | La démo tourne sans son si la musique ne peut pas être jouée ; erreurs SDL/fenêtre/OpenGL signalées |
| `14_fix_uninitialized_eye_angle.patch` | Angle de la paupière non initialisé dans `DyingJatajus()` |

Toujours créer ou modifier les patches via quilt, jamais en éditant les fichiers `.patch`.

## Overrides Lintian

- `unknown-section demos` : la section `demos` n'existe pas dans Debian.
- `groff-message` : faux positif du préambule pandoc sur les pages de manuel.
- `package-contains-documentation-outside-usr-share-doc` : les `*_move.txt` sont des données de la démo, pas de la documentation.
