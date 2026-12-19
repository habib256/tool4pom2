.NOTPARALLEL:
.PHONY: all Viewer DiskTools
all: Viewer DiskTools logo mbtracker

.PHONY: sdk logo mbtracker test-apps
sdk:
	python3 tools/sdk.py

Viewer logo mbtracker: sdk
logo mbtracker:
	$(MAKE) -C $@

test-apps: logo mbtracker
	$(MAKE) -C dev/tools/a2run
	$(MAKE) -C dev/tools/a2shot
	$(MAKE) -C logo test
	$(MAKE) -C mbtracker test
	python3 ays/examples.py --check
	python3 dev/tools/dsk2woz.py --check images

Viewer DiskTools:
	$(MAKE) -C a2FileCommander ARCH=enh EDITION=$@ edition
	$(MAKE) -C a2FileCommander ARCH=6502 EDITION=$@ edition

.PHONY: test
test: all test-apps
	python3 a2FileCommander/tools/test_ays.py
	python3 a2FileCommander/tools/test_fs_keys.py
	$(MAKE) -C a2FileCommander pom2host
	cd a2FileCommander && PYTHONPATH=tools python3 bench/ays.py
	cd a2FileCommander && PYTHONPATH=tools python3 bench/editions.py
	cd a2FileCommander && PYTHONPATH=tools python3 bench/edition_cases.py
	cd a2FileCommander && PYTHONPATH=tools python3 bench/edition_images.py
	cd a2FileCommander && python3 bench/test_disktools.py

.PHONY: test-merlin
test-merlin:
	python3 a2FileCommander/tools/merlin_fixture.py
	cd a2FileCommander/tools && python3 -m unittest -v test_merlin_ident test_dosmerlin \
		test_dos_names.Names.test_original_merlin_unnamed_sources_when_available \
		test_dos_names.Names.test_cc65_on_both_cpus
