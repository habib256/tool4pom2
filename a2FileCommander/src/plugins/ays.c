/* MBTracker AYS v1, MAIN $3000-$3FFF. No IRQ installation or AUX use. */
#include <string.h>
#include "../a2fc_plugin.h"
#include "ays_validate.h"
void __fastcall__ plugin_entry(const struct A2fcApi*);
struct Header {unsigned int signature; unsigned char flags;
    void __fastcall__ (*entry)(const struct A2fcApi*); unsigned char r[3]; char desc[40];};
#pragma rodata-name(push,"OVLHDR")
const struct Header __plugin_header = {
    MEDIA_PLUGIN_MAGIC, OVERLAY_BIG | OVERLAY_AUDIO, plugin_entry,{0,0,0},
    "MBTracker AYS v1 - Mockingboard"};
#pragma rodata-name(pop)
static const struct A2fcApi *A;
#include "hgr_io.h"
#define SONG ((unsigned char*)0x3000)
void __fastcall__ mb_hw_start(unsigned char);
unsigned char mb_tick(void);
void mb_silence(void);
void mb_hw_stop(void);
void ays_start(void);
unsigned char ays_frame(void);
void ays_resume(void);

void __fastcall__ plugin_entry(const struct A2fcApi *a)
{
    FILE *f;
    unsigned n;
    unsigned char key, bad, paused;
    A = a;
    if (!A->arg) { scpy(A->note,"No Mockingboard."); return; }
    f = fopn(A->full,"rb");
    if (!f) { scpy(A->note,"Cannot open AYS."); return; }
    n = frd(SONG,1,4096,f);
    bad = ferror(f) != 0;
    if (frd(A->copy_buf,1,1,f) || ferror(f)) bad = 1;
    if (fcls(f)) bad = 1;
    if (bad || !ays_valid(SONG,n)) {
        scpy(A->note,"Invalid AYS, over 4 KB or read error."); return;
    }
    A->clrscr();
    A->cputs("MBTracker AYS - "); A->cputs(A->selected->name);
    A->cputs(SONG[4]==6 ? "   6 voices" : "   3 voices");
    A->cputs("\r\n\r\nP Pause/resume    R Restart    ESC Back");
    mb_hw_start(A->arg);
    mb_silence();
    ays_start();
    paused = 0;
    for (;;) {
        key = *(volatile unsigned char*)0xC000;
        if (key & 128) {
            *(volatile unsigned char*)0xC010 = 0;
            key &= 127;
            if (key == 27) break;
            if (key == 'P' || key == 'p') {
                paused = !paused;
                if (paused) mb_silence(); else ays_resume();
            }
            if (key == 'R' || key == 'r') { ays_start(); paused = 0; }
        }
        if (mb_tick() && !paused && !ays_frame()) break;
    }
    mb_hw_stop();
    scpy(A->reselect,A->selected->name);
}
