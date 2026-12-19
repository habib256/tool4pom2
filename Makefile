.NOTPARALLEL:
.PHONY: all Viewer DiskTools
all: Viewer DiskTools
Viewer DiskTools:
	$(MAKE) -C a2FileCommander ARCH=enh EDITION=$@ edition
	$(MAKE) -C a2FileCommander ARCH=6502 EDITION=$@ edition

.PHONY: test
test: all
	$(MAKE) -C a2FileCommander pom2host
	cd a2FileCommander && PYTHONPATH=tools python3 bench/editions.py
	cd a2FileCommander && PYTHONPATH=tools python3 bench/edition_cases.py
	cd a2FileCommander && python3 bench/test_disktools.py
