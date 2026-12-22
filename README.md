# tool4pom2

Outils natifs pour Apple II et pour l’émulateur [POM2](https://github.com/habib256/pom2).

| Projet | État | Pour quoi faire |
| --- | --- | --- |
| [A2 File Cmd 1.0](#a2-file-cmd-10--publié) | **Publié** | Gestionnaire de fichiers à deux panneaux, ProDOS et DOS 3.3 |
| [Logo 2.6](#logo-26--publié) | **Publié** | Programmation et dessin avec la tortue, DOS 3.3 |
| [Viewer et DiskTools](#viewer-et-disktools) | En développement | Deux éditions spécialisées dérivées d’A2 File Cmd |
| [MBTracker](#mbtracker) | En développement | Composition sur Mockingboard au format AYS |

**A2 File Cmd 1.0 et Logo 2.6 sont les deux versions publiées.** Viewer, DiskTools et MBTracker sont un travail en cours : leurs images du dossier `images/` sont des compilations de développement, sans numéro de version ni garantie de stabilité.

## A2 File Cmd 1.0 : publié

![A2 File Cmd ProDOS XL en 80 colonnes : la racine du volume à gauche, le dossier DEMO à droite](a2FileCommander/docs/screenshots/prodos-panels-0.9.6.png)

Un panneau est la source, l’autre la destination. Marquez des fichiers d’un côté, copiez-les ou déplacez-les de l’autre, et A2 File Cmd relit ce qu’il a écrit. Il parcourt les dossiers et les images disque, lit les documents, affiche les images, joue la musique et extrait les archives.

**[Essayer dans le navigateur](https://habib256.github.io/pom2/wasm/?preset=iie&url=https://raw.githubusercontent.com/habib256/tool4pom2/54ed3cec78a77d92095e09af64b9fe746a8e5f05/a2FileCommander/web/A2FILECMD-PRODOS-800K-1.0.po)** · [Page de la version](https://github.com/habib256/tool4pom2/releases/tag/a2filecmd-1.0) · [Manuel PDF (anglais)](https://github.com/habib256/tool4pom2/releases/download/a2filecmd-1.0/A2FILECMD-MANUAL-EN-1.0.pdf)

| Votre machine | Image à télécharger |
| --- | --- |
| ProDOS · disque dur ou émulateur, tout IIe | [XL, complète avec les démonstrations](https://github.com/habib256/tool4pom2/releases/download/a2filecmd-1.0/A2FILECMD-PRODOS-XL-1.0.2mg) |
| ProDOS · IIe Enhanced, //c ou IIgs | [XL 65C02, MouseText et souris facultative](https://github.com/habib256/tool4pom2/releases/download/a2filecmd-1.0/A2FILECMD-PRODOS-XL-65C02-enhanced-1.0.2mg) |
| ProDOS · disquette 800 Ko | [800K, sélection d’outils](https://github.com/habib256/tool4pom2/releases/download/a2filecmd-1.0/A2FILECMD-PRODOS-800K-1.0.po) |
| Apple II+ · 48 Ko · deux lecteurs Disk II | [DOS 3.3, édition autonome en 40 colonnes](https://github.com/habib256/tool4pom2/releases/download/a2filecmd-1.0/A2FILECMD-DOS3.3-1.0.dsk) |

- Les éditions ProDOS demandent **128 Ko et 80 colonnes**. En cas de doute, prenez la XL : elle fonctionne sur tout IIe, Enhanced ou non.
- Chaque image démarre seule. Souris et Mockingboard sont facultatives.
- Vérifiez un téléchargement avec [SHA256SUMS-1.0.txt](https://github.com/habib256/tool4pom2/releases/download/a2filecmd-1.0/SHA256SUMS-1.0.txt) et `shasum -a 256 <image>`.

**Premiers pas.** Tab change de panneau, les flèches sélectionnent, Entrée ouvre, Espace marque, **C** copie, **/** liste les volumes et **?** affiche l’aide. Sur la XL, ouvrez `DEMO` : un dossier par type de fichier.

**Vos données.** Faites vos premiers essais sur un disque de secours. A2 File Cmd vérifie les copies et conserve les originaux pendant les remplacements pris en charge, mais une coupure pendant une écriture physique peut endommager un volume. Certains outils ProDOS utilisent la mémoire auxiliaire et peuvent effacer **tous les fichiers de `/RAM`** ; ils demandent confirmation avant. Le manuel décrit la [procédure de récupération](https://github.com/habib256/tool4pom2/blob/a2filecmd-1.0/docs/MANUAL.md#recover-after-an-incident) et les [limites connues](https://github.com/habib256/tool4pom2/blob/a2filecmd-1.0/docs/DATA-SAFETY.md).

Le [code source de la 1.0](https://github.com/habib256/tool4pom2/tree/a2filecmd-1.0) correspond au tag de publication, avec son [manuel](https://github.com/habib256/tool4pom2/blob/a2filecmd-1.0/docs/MANUAL.md) et son [rapport de qualification](https://github.com/habib256/tool4pom2/blob/a2filecmd-1.0/docs/QUALIFICATION-1.0.md). La branche `main` a évolué depuis : elle ne reconstruit plus ces quatre images.

## Logo 2.6 : publié

![Logo sur Apple II : la tortue et son tracé sur l’écran HGR](logo/screenshots/turtle.png)

APPLE-1 LOGO V2.6, édition HGR, pour Apple II+ ou //e. Un interpréteur LOGO à tortue graphique sur l’écran HGR de 280 × 192 points, avec la console en 80 colonnes sur un //e et en 40 sur un II+.

| Image de démarrage | WOZ |
| --- | --- |
| [LOGO.dsk](images/LOGO.dsk) · disquette 5,25" DOS 3.3 | [LOGO.woz](images/woz/LOGO.woz) |

- **Tortue** : `FD` `BK` `RT` `LT` `PU` `PD` `HOME` `CS` `SETXY` `SETH`, avec les noms longs de MIT LOGO en alias, et `SETPC 0..15` pour la couleur.
- **Trois écrans** : texte, partagé et plein graphique, par `TS` / `SS` / `FS` ou Ctrl-T / Ctrl-S / Ctrl-L.
- **Langage** : `REPEAT`, `IF` / `IFELSE`, `MAKE`, `RANDOM` et procédures `TO … END` à deux paramètres. Échap ou Ctrl-G interrompt un programme.

Le [guide de Logo](logo) détaille les commandes, les formes de la tortue et le texte bitmap. Le [manuel en français](logo/doc/APPLE-1_LOGO-2.6-MANUEL.md) et le [manuel en anglais](logo/doc/APPLE-1_LOGO-2.6-MANUAL.md) décrivent le langage.

## En développement

> Rien de ce qui suit n’est publié. Les fonctions, les touches et les formats peuvent changer d’un commit à l’autre. Utilisez ces images sur des copies de vos disques, jamais sur vos originaux.

### Viewer et DiskTools

Deux éditions natives issues du code d’A2 File Cmd, dans [a2FileCommander](a2FileCommander). Chaque image ProDOS démarre directement sur deux panneaux, avec 128 Ko de RAM et 80 colonnes.

| Édition | 6502 · clavier | 65C02 · clavier et souris |
| --- | --- | --- |
| Viewer · ouvrir et consulter | [Viewer 6502](images/A2FC-Viewer-6502.2mg) | [Viewer 65C02](images/A2FC-Viewer-65C02.2mg) |
| DiskTools · disques et volumes | [DiskTools 6502](images/A2FC-DiskTools-6502.2mg) | [DiskTools 65C02](images/A2FC-DiskTools-65C02.2mg) |

Dans POM2, montez une copie du fichier `.2mg` comme premier disque dur de démarrage et ajoutez votre volume de travail comme second disque. Choisissez la version 6502 en cas de doute. La version 65C02 convient notamment à l’Apple //e Enhanced.

**Viewer.** Le panneau droit ouvre `DEMO`. Entrée choisit un lecteur d’après le contenu, le type ProDOS, l’adresse auxiliaire, le nom et la taille.

| Fichier | Résultat attendu |
| --- | --- |
| `MUSIC/ECHOES.AYS` | [Musique AYS](ays) à six voix sur Mockingboard |
| `PROGRAMS/HELLO` | Listing Applesoft |
| `PICTURES/ALBUM/TIGER` | Image HGR, flèches pour parcourir l’album |
| `DOCUMENTS/LETTER` | Document AppleWorks |
| `A2FILE.SYSTEM` à la racine | Désassemblage du programme |

**!** indique le format et la taille, **T** force la lecture texte ou le listing, **H** affiche les octets, **Échap** revient en arrière. Le type ProDOS passe avant une extension trompeuse ; les binaires inconnus s’ouvrent en hexadécimal ; les images disque ProDOS, y compris `.HDV`, se parcourent comme des dossiers. Viewer n’a aucune commande de gestion de fichiers et n’enregistre pas sa configuration. Certains lecteurs utilisent la mémoire auxiliaire : sauvegardez le contenu de `/RAM` avant d’accepter sa réinitialisation.

**DiskTools.** Le panneau droit affiche les volumes. **!** ouvre la catégorie disques : examen des blocs, vérification, récupération et réparation. **W** ouvre les opérations sur les images disque, **F** le formatage, **C** la copie et **V** le déplacement. Vérifiez la destination avant toute écriture.

### MBTracker

| Application | Image de démarrage | WOZ |
| --- | --- | --- |
| [MBTracker](mbtracker) · tracker Mockingboard, ProDOS, //e Enhanced ou //c 128 Ko | [MBTRACKER.po](images/MBTRACKER.po) | [MBTRACKER.woz](images/woz/MBTRACKER.woz) |

MBTracker enregistre des morceaux [AYS v1](ays), que Viewer sait rejouer. Les travaux prévus sont dans [mbtracker/TODO.md](mbtracker/TODO.md).

## Compilation et tests

Ces commandes construisent Logo et les projets en développement. Les images d’A2 File Cmd 1.0 se téléchargent, elles ne se compilent pas depuis `main`.

Il faut Make, Python 3.9 ou supérieur, cc65 2.19 dans le PATH pour le 65C02 et [cc65 e11fb5c](https://github.com/cc65/cc65/tree/e11fb5c) pour le 6502. Installez ce dernier dans `~/opt/cc65-head` ou indiquez son préfixe avec `CC65_HEAD`.

```sh
make                 # Viewer et DiskTools dans a2FileCommander/dist/, Logo et MBTracker dans images/
make sdk             # préparer les dépendances partagées
make Viewer          # uniquement les deux Viewer
make DiskTools       # uniquement les deux DiskTools
make logo
make mbtracker
make test-apps       # Logo, MBTracker, exemples AYS et images WOZ
make test            # lecteurs, fichiers et formatage sur volumes jetables
make test-merlin     # détection et lecture Merlin sur hôte, 6502 et 65C02
```

Les deux éditions partagent le code d’[a2FileCommander](a2FileCommander) ; [les profils](a2FileCommander/config/editions.mk) sélectionnent les modules et séparent les répertoires de compilation.

La première compilation de Viewer, Logo ou MBTracker récupère avec Git le kit Apple II et les sources musicales de Wargalagaii à une [révision fixe de pom2games](https://github.com/habib256/pom2games/tree/77cb1c7481ef7434f0c6ec556c4ade4ba63ad7c3). Les dépendances restent dans `.sdk/`, avec un lien local `dev`. Pour compiler hors ligne, indiquez un dépôt local contenant cette révision : `POM2GAMES_SOURCE=/chemin/absolu/pom2games make sdk`.

<details>
<summary>Ce que couvrent les tests</summary>

Le banc POM2 utilise macOS, les ports locaux 6739, 6741, 6743, 6745 et 6835 et `$POM2_ROOT/build/libpom2_core.a` déjà compilée. Par défaut, `POM2_ROOT` vaut `~/src/pom2`. Les tests tournent sur les deux architectures et n’utilisent que des copies temporaires des images de démarrage et des volumes créés pour chaque session.

- Viewer ouvre les fichiers SYS, BASIC et HGR, identifie des formats à extension trompeuse et contrôle la lecture MCS. Les volumes sont comparés octet par octet après la session.
- DiskTools copie avec remplacement, déplace, annule une suppression puis en confirme une autre. Le banc relit les dossiers et les fichiers après l’arrêt de POM2 et vérifie la structure ProDOS.
- Dans les deux éditions, le banc ouvre une image DOS 3.3, vérifie Entrée, H et T sur son fichier texte, puis ouvre un volume ProDOS `.HDV`. Il compare les deux disques de la session à leurs copies initiales.
- Le banc FORMAT contrôle la protection du disque de démarrage, les confirmations, le changement de disquette, la protection en écriture et le formatage de la RAM, d’une disquette et d’un disque de 65 535 blocs. Il relit les répertoires et les cartes des blocs libres. Il ne simule pas de coupure électrique.

`make test-merlin` nécessite `cl65` et `sim65`. Au premier lancement, la cible récupère [Merlin-8 DOS 3.3 chez Asimov](https://www.apple.asimov.net/images/programming/assembler/merlin/MERLIN-8_DOS33.dsk) dans `~/.cache/a2fc/asimov_corpus/raw/images/programming/assembler/merlin/`. Elle vérifie la taille et la somme SHA-256 à chaque lancement et refuse de remplacer une copie différente ; les exécutions suivantes fonctionnent hors ligne. Sur les neuf fichiers texte de la disquette, huit doivent être reconnus comme sources ou macros Merlin et le neuvième, `PI.NAMES`, doit conserver le lecteur par défaut.

Les [huit exemples PT3 et le corpus facultatif](a2FileCommander/docs/SAMPLE-MEDIA.md#modules-pt3-zx-spectrum-12-septembre-2026) restent disponibles pour tester le lecteur musical.

</details>

## Licence et crédits

A2 File Cmd, Viewer, DiskTools et Logo sont d’Arnaud Verhille ; Viewer et DiskTools adaptent [A2 File Cmd 1.0, révision 2614cdf](https://github.com/habib256/tool4pom2/releases/tag/a2filecmd-1.0). [Licence GPL v3](LICENSE) et [crédits des composants et exemples](a2FileCommander/docs/CREDITS.md). Un problème ? [Ouvrez un ticket](https://github.com/habib256/tool4pom2/issues) en indiquant la version, la machine ou l’émulateur et le format du disque.
