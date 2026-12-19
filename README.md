# tool4pom2

## Applications Apple II

| Application | Image de démarrage | WOZ |
| --- | --- | --- |
| [Logo](logo) · programmation et dessin avec la tortue | [LOGO.dsk](images/LOGO.dsk) | [LOGO.woz](images/woz/LOGO.woz) |
| [MBTracker](mbtracker) · composition sur Mockingboard | [MBTRACKER.po](images/MBTRACKER.po) | [MBTRACKER.woz](images/woz/MBTRACKER.woz) |

## A2FileCommander

La [version originale A2 File Cmd 1.0](https://github.com/habib256/tool4pom2/releases/tag/a2filecmd-1.0) reste disponible avec ses quatre images disque, le manuel PDF et les sommes SHA-256. Son [code source](https://github.com/habib256/tool4pom2/tree/a2filecmd-1.0) correspond au tag de publication original.

Deux éditions natives d’**A2FileCommander** pour Apple II et [POM2](https://github.com/habib256/pom2). Chaque image ProDOS démarre directement sur deux panneaux. Il faut 128 Ko de RAM et 80 colonnes.

| Édition | 6502 · clavier | 65C02 · clavier et souris |
| --- | --- | --- |
| Viewer | [Viewer 6502](images/A2FC-Viewer-6502.2mg) | [Viewer 65C02](images/A2FC-Viewer-65C02.2mg) |
| DiskTools | [DiskTools 6502](images/A2FC-DiskTools-6502.2mg) | [DiskTools 65C02](images/A2FC-DiskTools-65C02.2mg) |

Dans POM2, montez une copie du fichier `.2mg` comme premier disque dur de démarrage. Ajoutez votre volume de travail comme second disque. Choisissez la version 6502 en cas de doute. La version 65C02 convient notamment à l’Apple //e Enhanced.

## Viewer

Le panneau droit ouvre `DEMO`. Appuyez sur **Tab**, choisissez un dossier avec les flèches puis appuyez sur **Entrée**. Sur un fichier, Entrée sélectionne un lecteur à partir du contenu, du type ProDOS, de l’adresse auxiliaire, du nom et de la taille. Essayez ces fichiers.

| Fichier | Résultat attendu |
| --- | --- |
| `MUSIC/ECHOES.AYS` | [Musique AYS](ays) à six voix sur Mockingboard |
| `PROGRAMS/HELLO` | Listing Applesoft |
| `PICTURES/ALBUM/TIGER` | Image HGR, flèches pour parcourir l’album |
| `DOCUMENTS/LETTER` | Document AppleWorks |
| `A2FILE.SYSTEM` à la racine | Désassemblage du programme |

**!** indique le format et la taille. **T** force la lecture texte ou le listing, **H** affiche les octets. **Échap** revient en arrière, **/** liste les volumes et **?** affiche l’aide. Pour les fichiers ProDOS SYS, Applesoft et AppleWorks, le type passe avant une extension trompeuse. Les fichiers INT restent examinés pour distinguer les sources assembleur du BASIC entier. Un texte nommé `.PT3` doit avoir une signature musicale pour ouvrir le lecteur PT3. Viewer reconnaît aussi les exports Music Construction Set enregistrés en TXT avec le suffixe `.MCS`, la longueur de 2 304 octets et des notes valides dans l’échantillon.

Les formats sans signature fiable restent parfois ambigus. Les binaires inconnus s’ouvrent en hexadécimal. Les images disque ProDOS, y compris les fichiers `.HDV`, se parcourent comme des dossiers. Un fichier texte de 512 octets nommé `NOTE.PO` reste un texte. Pour extraire une archive, utilisez DiskTools.

Viewer retire les commandes de gestion de fichiers et désactive la sauvegarde automatique de configuration. Certains lecteurs utilisent la mémoire auxiliaire. Sauvegardez le contenu de `/RAM` avant d’accepter sa réinitialisation.

## DiskTools

Le panneau droit affiche les volumes. **!** ouvre directement la catégorie disques du menu, avec notamment l’examen des blocs, la vérification, la récupération et la réparation. **Échap** donne accès aux autres catégories. **W** ouvre les opérations sur les images disque, **F** le formatage, **C** la copie et **V** le déplacement. Entrée ouvre les dossiers et les images disque ou affiche les octets d’un fichier ordinaire.

Travaillez sur des copies et vérifiez la destination avant toute écriture. Une coupure pendant une écriture physique peut endommager le volume.

## Compilation et tests

Les deux éditions partagent le code dans [a2FileCommander](a2FileCommander). [Les profils](a2FileCommander/config/editions.mk) sélectionnent les modules et séparent les répertoires de compilation. La documentation historique du sous-dossier décrit aussi les anciennes distributions d’A2FC.

Il faut Make, Python 3, cc65 2.19 dans le PATH pour le 65C02 et [cc65 e11fb5c](https://github.com/cc65/cc65/tree/e11fb5c) pour le 6502. Installez ce dernier dans `~/opt/cc65-head` ou indiquez son préfixe avec `CC65_HEAD`.

```sh
make                 # A2FC dans a2FileCommander/dist/, Logo et MBTracker dans images/
make sdk             # préparer les dépendances partagées
make logo
make mbtracker
make test-apps       # Logo, MBTracker, exemples AYS et images WOZ
make Viewer          # uniquement les deux Viewer
make DiskTools       # uniquement les deux DiskTools
make test            # lecteurs, fichiers et formatage sur volumes jetables
make test-merlin     # détection et lecture Merlin sur hôte, 6502 et 65C02
```

La première compilation de Viewer, Logo ou MBTracker récupère avec Git le kit Apple II et les sources musicales de Wargalagaii à une [révision fixe de pom2games](https://github.com/habib256/pom2games/tree/1f61b49e52881bcd6ae5341ff7495d84c2a922e4). Le script utilise Python 3.9 ou supérieur, conserve les dépendances dans `.sdk/` et crée le lien local `dev`. Pour compiler hors ligne, indiquez un dépôt local contenant cette révision avec `POM2GAMES_SOURCE=/chemin/absolu/pom2games make sdk`.

Le banc POM2 utilise macOS, les ports locaux 6739, 6741, 6743, 6745 et 6835 et `$POM2_ROOT/build/libpom2_core.a` déjà compilée. Par défaut, `POM2_ROOT` vaut `~/src/pom2`.
Les tests tournent sur les deux architectures. Ils utilisent uniquement des copies temporaires des images de démarrage et des volumes de travail créés pour chaque session.

- Viewer ouvre les fichiers SYS, BASIC et HGR, identifie des formats à extension trompeuse et contrôle la lecture MCS. Les volumes sont comparés octet par octet après la session.
- DiskTools copie avec remplacement, déplace, annule une suppression puis en confirme une autre. Le banc relit les dossiers et les fichiers après l’arrêt de POM2 et vérifie la structure ProDOS.
- Dans les deux éditions, le banc ouvre une image DOS 3.3, vérifie Entrée, H et T sur son fichier texte, puis ouvre un volume ProDOS `.HDV`. Il compare les deux disques de la session à leurs copies initiales.
- Le banc FORMAT contrôle la protection du disque de démarrage, les confirmations, le changement de disquette, la protection en écriture et le formatage de la RAM, d’une disquette et d’un disque de 65 535 blocs. Il relit les répertoires et les cartes des blocs libres. Il ne simule pas de coupure électrique.

La cible `make test-merlin` nécessite `cl65` et `sim65`. Au premier lancement, elle récupère [Merlin-8 DOS 3.3 chez Asimov](https://www.apple.asimov.net/images/programming/assembler/merlin/MERLIN-8_DOS33.dsk) dans `~/.cache/a2fc/asimov_corpus/raw/images/programming/assembler/merlin/`. Elle vérifie la taille et la somme SHA-256 à chaque lancement et refuse de remplacer une copie différente. Les exécutions suivantes fonctionnent hors ligne.

Sur les neuf fichiers texte de la disquette, huit doivent être reconnus comme sources ou macros Merlin. Le neuvième, `PI.NAMES`, doit conserver le lecteur par défaut. La commande vérifie aussi la lecture DOS et les erreurs de catalogue.

Les [huit exemples PT3 et le corpus facultatif](a2FileCommander/docs/SAMPLE-MEDIA.md#modules-pt3-zx-spectrum-12-septembre-2026) restent disponibles pour tester le lecteur musical. Les anciennes images web se trouvent dans [l’historique d’A2FC](https://github.com/habib256/tool4pom2/tree/54ed3cec78a77d92095e09af64b9fe746a8e5f05/a2FileCommander/web).

## Origine

Adaptation d’[A2 File Cmd 1.0, révision 2614cdf](https://github.com/habib256/tool4pom2/releases/tag/a2filecmd-1.0) d’Arnaud Verhille. [Licence GPL v3](LICENSE) et [crédits des composants et exemples](a2FileCommander/docs/CREDITS.md).
