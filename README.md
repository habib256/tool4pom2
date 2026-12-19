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

**!** indique le format et la taille. **T** force la lecture texte ou le listing, **H** affiche les octets. **Échap** revient en arrière, **/** liste les volumes et **?** affiche l’aide. La détection reste heuristique. Les binaires inconnus s’ouvrent en hexadécimal. Les images disque ProDOS se parcourent comme des dossiers avec les limites du navigateur A2FC. Pour extraire une archive, utilisez DiskTools.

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
make test            # contrôles ProDOS et démarrage sur copies temporaires
```

Le banc POM2 utilise macOS, le port local 6739 et `$POM2_ROOT/build/libpom2_core.a` déjà compilée. Par défaut, `POM2_ROOT` vaut `~/src/pom2`. Il vérifie l’ouverture de SYS, BASIC et HGR, l’intégrité du disque Viewer après lecture et le menu DiskTools. Les opérations destructrices ne font pas partie de ce test.

## Origine

Adaptation d’[A2 File Cmd 1.0, révision 2614cdf](https://github.com/habib256/a2filecmd/tree/2614cdf5197157cec63c9d33c8b5bccf7c9e0311) d’Arnaud Verhille. [Licence GPL v3](LICENSE) et [crédits des composants et exemples](a2FileCommander/docs/CREDITS.md).
