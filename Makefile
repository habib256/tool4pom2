.NOTPARALLEL:
.PHONY: all Viewer DiskTools
all: Viewer DiskTools
Viewer DiskTools:
	$(MAKE) -C a2FileCommander ARCH=enh EDITION=$@ edition
	$(MAKE) -C a2FileCommander ARCH=6502 EDITION=$@ edition

.PHONY: test
test: all
	python3 a2FileCommander/tools/test_fs_keys.py
	$(MAKE) -C a2FileCommander pom2host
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
