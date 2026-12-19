; Hardcore Crystal: effectiveness markers in the battle move menu.
; This file is included in the bank of TypeMatchups (engine/battle/effect_commands.asm), so the table is read directly.
; A marker is drawn in the last free column of the move list (column 18) next to each damaging move:
;   ! super effective, ▼ not very effective, × no effect, nothing for neutral (tile $61, the up arrow, is the HP label in battle). It reads the same type chart as the damage code
;   (including the Foresight/Odor Sleuth rows) and the foe's current types, and ignores everything else (weather, items).

HC_MoveHints::
	ld hl, wBattleMonMoves
	decoord 18, 13
	ld b, NUM_MOVES
.loop
	ld a, [hli]
	and a
	ret z
	push bc
	push hl
	push de
	call .One
	pop de
	and a
	jr z, .next
	ld [de], a
.next
	ld hl, SCREEN_WIDTH
	add hl, de
	ld d, h
	ld e, l
	pop hl
	pop bc
	dec b
	jr nz, .loop
	ret

.One:
; a = move ID. Returns the marker tile in a, or 0.
	cp HIDDEN_POWER
	jr z, .none
	dec a
	ld hl, Moves
	ld bc, MOVE_LENGTH
	call AddNTimes
	push hl
	ld bc, MOVE_POWER
	add hl, bc
	ld a, BANK(Moves)
	call GetFarByte
	pop hl
	and a
	jr z, .none
	ld bc, MOVE_TYPE
	add hl, bc
	ld a, BANK(Moves)
	call GetFarByte
	ld d, a ; move type
	ld a, [wEnemyMonType1]
	ld b, a
	ld a, [wEnemyMonType2]
	ld c, a
	ld e, EFFECTIVE ; running multiplier, 10 = neutral
	ld hl, TypeMatchups
.row
	ld a, [hli]
	cp -1
	jr z, .done
	cp -2
	jr nz, .check
	ld a, [wEnemySubStatus1]
	bit SUBSTATUS_IDENTIFIED, a
	jr nz, .done
	jr .row

.check
	cp d
	jr nz, .skip
	ld a, [hli]
	cp b
	jr z, .hit
	cp c
	jr nz, .skip2
.hit
	ld a, [hli]
	and a
	jr z, .immune
	cp SUPER_EFFECTIVE
	jr nz, .half
	sla e
	jr .row

.half
	cp NOT_VERY_EFFECTIVE
	jr nz, .row
	srl e
	jr .row

.immune
	ld e, 0
	jr .row

.skip
	inc hl
.skip2
	inc hl
	jr .row

.done
	ld a, e
	cp EFFECTIVE
	jr z, .none
	jr c, .lower
	ld a, '!'
	ret

.lower
	and a
	jr z, .noeffect
	ld a, '▼'
	ret

.noeffect
	ld a, '×'
	ret

.none
	xor a
	ret
