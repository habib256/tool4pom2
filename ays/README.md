# AYS v1

[MBTracker](../mbtracker) permet de composer et de sauvegarder des morceaux AYS. Pour les écouter dans Viewer, activez la Mockingboard dans POM2 et ouvrez `DEMO/MUSIC` avec **Entrée**.

- [DEMO.AYS](DEMO.AYS) et [WG.AYS](WG.AYS) sont les exemples de MBTracker.
- [ECHOES.AYS](ECHOES.AYS) reprend la démo à six voix. La deuxième puce répond deux lignes plus tard, une octave plus bas.

Viewer reconnaît la signature AYS v1 des fichiers BIN ou sans type, même renommés. Il accepte trois ou six voix et jusqu’à **4 096 octets** en mémoire principale, sans utiliser le disque RAM. Pour les morceaux plus longs, utilisez MBTracker. **P** suspend ou reprend la lecture, **R** relance le morceau et **Échap** revient au dossier.

Depuis la racine, lancez `make mbtracker` puis `python3 ays/examples.py --check` pour vérifier les exemples. Sans `--check`, le script les régénère. Le [format](https://github.com/habib256/pom2games/blob/77cb1c7481ef7434f0c6ec556c4ade4ba63ad7c3/dev/lib/apple2/AYSONG_FORMAT.md), le moteur 6502 et le convertisseur Python proviennent du kit partagé de pom2games.
