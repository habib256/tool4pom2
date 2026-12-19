# tool4pom2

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
make                 # quatre images dans a2FileCommander/dist/
make Viewer          # uniquement les deux Viewer
make DiskTools       # uniquement les deux DiskTools
make test            # lecteurs, fichiers et formatage sur volumes jetables
make test-merlin     # détection et lecture Merlin sur hôte, 6502 et 65C02
```

Le banc POM2 utilise macOS, les ports locaux 6739, 6741, 6743 et 6835 et `$POM2_ROOT/build/libpom2_core.a` déjà compilée. Par défaut, `POM2_ROOT` vaut `~/src/pom2`.
Les tests tournent sur les deux architectures. Ils utilisent uniquement des copies temporaires des images de démarrage et des volumes de travail créés pour chaque session.

- Viewer ouvre les fichiers SYS, BASIC et HGR, identifie des formats à extension trompeuse et contrôle la lecture MCS. Les volumes sont comparés octet par octet après la session.
- DiskTools copie avec remplacement, déplace, annule une suppression puis en confirme une autre. Le banc relit les dossiers et les fichiers après l’arrêt de POM2 et vérifie la structure ProDOS.
- Dans les deux éditions, le banc ouvre une image DOS 3.3, vérifie Entrée, H et T sur son fichier texte, puis ouvre un volume ProDOS `.HDV`. Il compare les deux disques de la session à leurs copies initiales.
- Le banc FORMAT contrôle la protection du disque de démarrage, les confirmations, le changement de disquette, la protection en écriture et le formatage de la RAM, d’une disquette et d’un disque de 65 535 blocs. Il relit les répertoires et les cartes des blocs libres. Il ne simule pas de coupure électrique.

La cible `make test-merlin` nécessite `cl65` et `sim65`. Au premier lancement, elle récupère [Merlin-8 DOS 3.3 chez Asimov](https://www.apple.asimov.net/images/programming/assembler/merlin/MERLIN-8_DOS33.dsk) dans `~/.cache/a2fc/asimov_corpus/raw/images/programming/assembler/merlin/`. Elle vérifie la taille et la somme SHA-256 à chaque lancement et refuse de remplacer une copie différente. Les exécutions suivantes fonctionnent hors ligne.

Sur les neuf fichiers texte de la disquette, huit doivent être reconnus comme sources ou macros Merlin. Le neuvième, `PI.NAMES`, doit conserver le lecteur par défaut. La commande vérifie aussi la lecture DOS et les erreurs de catalogue.

## Origine

Adaptation d’[A2 File Cmd 1.0, révision 2614cdf](https://github.com/habib256/a2filecmd/tree/2614cdf5197157cec63c9d33c8b5bccf7c9e0311) d’Arnaud Verhille. [Licence GPL v3](LICENSE) et [crédits des composants et exemples](a2FileCommander/docs/CREDITS.md).
