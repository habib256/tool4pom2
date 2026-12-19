# Separate output trees keep CPU, launcher and resident ABI in sync.
ifneq ($(EDITION),)
BUILD = build/$(EDITION)-$(CPU)
TWOMG = $(DIST)/A2FC-$(EDITION)-$(CPU).2mg
ifeq ($(EDITION),Viewer)
PROFILE = A2FC_VIEWER
VOLUME_HD = VIEW$(CPU)
NATIVE_SET = BATCH NAV CATALOG OPEN IMAGE TEXT HEX HELP RUN IMGFS BASLIST AWP
PLUGIN_SET = ays applewr arlequin awdata bsfiler dgmagi dgrview disasm docview dosbas dosfont dosint dosmcs dosnews dosrec dosview duet extasie fontrix fontview gmagic guttext ident idformats idread idv1 intbasic lisav2 lisav3 lisav4 lz4fh macpaint magwin mcs mcsimport mcsplay mdview merlin mousewr multiscr multplan music mvmovie newspage newspan newsroom nrclip packfot paint816 pastext pcsvw pfsfile pfsplan pfswrite printshop psborder psfont pt3 purple scasm shapes teachtxt visicalc wordperf
else ifeq ($(EDITION),DiskTools)
PROFILE = A2FC_DISKTOOLS
VOLUME_HD = TOOLS$(CPU)
NATIVE_SET = $(filter-out IMAGE,$(PLUGINS))
PLUGIN_SET = blkedit blkview bootblk cpm cpmw crc date dirsort diskcmp dos33w dosimage dosput dosrepl dosview doswrite disasm find fixit fixtypes goto imgconv imgput intbasic mkimage move movecopy nibcopy pascal pascalw rename repair rescue sciibin smalldos sync tagpat tree txtconv undelete unsq unwrap verify volinfo volname wipe
else
$(error Unknown EDITION)
endif
CLDEFS += -D$(PROFILE)
CCDEFS += -D$(PROFILE)
ASDEFS += -D $(PROFILE)
endif
