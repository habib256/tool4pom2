; Share the existing foreground VIA timer and shutdown path with MB1.
.include "music.s"
.importzp ptr2
.export _ays_start, _ays_frame, _ays_resume, _ays_regs
.segment "CODE"
AYSONG_VOICES = 6
ays_zp = ptr2                  ; ptr2..ptr4, scratch across C calls
.macro AYSONG_WRITE
        jsr write_ay
.endmacro
write_ay:
        pha
        jsr mb_via
        cpy #0
        beq :+
        lda #$80
        sta ptr1
:       pla
        jmp mb_write
_ays_start:
        lda #0
        ldy #$30
        jmp ays_init
_ays_frame:
        jsr ays_tick
        lda ays_play
        ldx #0
        rts
_ays_resume:
        ; mb_silence changed R7..10 on both chips. Restore those shadows.
        ldx #10
:       lda ays_regs,x
        ldy #0
        jsr write_ay
        lda ays_regs+16,x
        ldy #1
        jsr write_ay
        dex
        cpx #6
        bne :-
        rts
.include "../../../dev/lib/apple2/aysong.asm"
_ays_regs = ays_regs
