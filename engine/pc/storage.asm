; Hardcore Crystal: box storage where any Pokemon can sit in any slot.
;
; The design is the "newbox" system that Pokemon Ambrosia (andrewc101) carries,
; which by its naming comes from Polished Crystal (Rangi42).  Ours keeps their
; slot and database bookkeeping and drops their compressed entry format, so a
; boxed Pokemon is stored exactly as it was (box struct, names, egg marker).
;
; A box is 20 pointers into a shared database of entries.  Moving a Pokemon only
; moves a pointer.  There are two copies of the pointers: the one being played
; with and the one that belongs to the save file.  An entry that either copy
; points at is never overwritten, so resetting without saving cannot lose or
; clone a Pokemon that the save file knows about.

; ---- slots ----------------------------------------------------------------

_PointBoxMeta:
; hl = metadata of box b (1-based; above NUM_BOXES is the saved copy).
; SRAM must be open.
	push bc
	ld a, b
	ld hl, sBoxMeta1 - BOXMETA_LENGTH
	ld bc, BOXMETA_LENGTH
	call AddNTimes
	pop bc
	ret

_FlagBit:
; hl = flag array, a = index from 0.  Returns hl = its byte and a = its mask.
	push bc
	ld c, a
	srl a
	srl a
	srl a
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, c
	and 7
	ld c, a
	inc c
	ld a, %10000000
.shift
	rlca
	dec c
	jr nz, .shift
	pop bc
	ret

_PointBankBit:
; hl = box metadata, c = slot.  Returns the database flag of that slot.
	ld de, BOXMETA_BANKS
	add hl, de
	ld a, c
	dec a
	jr _FlagBit

GetStorageBoxPointer::
; de = the entry that box b, slot c points at.
; d = database (1 or 2), e = entry (0 means the slot is empty).
	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	push hl
	call _PointBoxMeta
	push hl
	ld a, c
	dec a
	ld e, a
	ld d, 0
	add hl, de
	ld a, [hl]
	pop hl
	push af
	call _PointBankBit
	and [hl]
	ld d, 1
	jr z, .got_database
	inc d
.got_database
	pop af
	ld e, a
	pop hl
	jp CloseSRAM

RemoveStorageBoxMon::
; Empties box b, slot c.  b = 0 removes a party member and closes the gap.
	ld e, 0
	; fallthrough

SetStorageBoxPointer::
; Points box b, slot c at entry de.  For a party slot (b = 0) the entry is
; copied into the party, or the member removed if e = 0.  Preserves bc, de, hl.
	push hl
	push de
	push bc
	ld a, b
	and a
	jr z, .party

	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	call _PointBoxMeta
	push de
	push hl
	ld a, e
	push af
	ld a, c
	dec a
	ld e, a
	ld d, 0
	add hl, de
	pop af
	ld [hl], a
	pop hl
	call _PointBankBit
	pop de
	dec d
	jr z, .first_database
	or [hl]
	jr .write_flag
.first_database
	cpl
	and [hl]
.write_flag
	ld [hl], a
	call CloseSRAM
	jr .done

.party
	call GetStorageMon
	jr nz, .occupied

	call ShiftPartySlotToEnd
	ld hl, wPartyCount
	dec [hl]
	ld c, [hl]
	ld b, 0
	ld hl, wPartySpecies
	add hl, bc
	ld [hl], -1
	jr .done

.occupied
	ld a, [wPartyCount]
	cp c
	jr nc, .copy
	inc a
	ld c, a
	ld [wPartyCount], a
	ld e, a
	ld d, 0
	ld hl, wPartySpecies
	add hl, de
	ld [hl], -1
.copy
	ld b, 0
	call CopyBetweenPartyAndTemp

.done
	pop bc
	pop de
	pop hl
	ret

; ---- moving ----------------------------------------------------------------

SwapStorageBoxSlots::
; Moves what is in box d, slot e to box b, slot c, swapping if both are taken.
; Box 0 is the party.  c = 0 means "the first free slot of box b", and c is
; then set to the slot used.  Preserves de.  Returns in a:
;   0 done, 1 save needed first, 2 party full, 3 box full,
;   4 that would leave no healthy party member
	ld h, -1
	ld a, b
	cp d
	ld a, c
	jr nz, .not_equal
	ld h, e
	cp e
	jr nz, .not_equal
.nothing_to_do
	xor a
	ret

.not_equal
	push de
	and a
	jr nz, .got_dest

	ld e, PARTY_LENGTH
	ld a, b
	and a
	jr z, .dest_loop
	ld e, MONS_PER_BOX
.dest_loop
	inc c
	call GetStorageBoxMon
	jr z, .got_dest
	ld a, c
	cp h
	jr nz, .dest_next
	; only our own slot is before any gap, so it stays where it is
	pop de
	jr .nothing_to_do

.dest_next
	cp e
	jr nz, .dest_loop
	pop de
	cp MONS_PER_BOX
	ld a, 2
	ret c
	inc a
	ret

.got_dest
	pop de
	push de
	push bc
	call .do_it
	pop bc
	pop de
	ret

.do_it
	; order the pair so that b <= d, which puts a party slot in bc
	ld a, d
	cp b
	jr nc, .ordered
	push bc
	ld b, d
	ld c, e
	pop de
.ordered
	ld a, d
	and a
	jp z, .party_swap
	ld a, b
	and a
	jr nz, .box_swap

	; party slot bc and box slot de
	push de
	push bc
	ld a, c
	dec a
	ld [wCurPartyMon], a
	call GetStorageBoxMon ; the party member
	jr z, .allowed
	call CheckCurPartyMonFainted
	jr nc, .allowed

	; it is the last healthy one, so the box slot must give a healthy one back
	pop bc
	pop de
	push de
	push bc
	push bc
	ld b, d
	ld c, e
	call GetStorageBoxMon
	jr z, .no_box_mon
	ld hl, wBufferMonHP
	ld a, [hli]
	or [hl]
.no_box_mon
	pop bc
	push af
	call GetStorageBoxMon ; buffer holds the party member again
	pop af
	jr nz, .allowed

	ld a, 4
	pop bc
	pop de
	ret

.allowed
	pop bc
	ld de, 0
	ld a, [wBufferMonSlot]
	and a
	call nz, NewStoragePointer
	jr nc, .got_entry
	pop de
	ld a, 1
	ret

.got_entry
	call AddStorageMon
	pop hl ; box slot
	push bc ; party slot
	ld b, h
	ld c, l
	push de ; the party member's new entry
	call GetStorageBoxPointer
	ld h, d
	ld l, e
	pop de
	push hl ; the box mon's entry
	call SetStorageBoxPointer
	pop de
	pop bc
	call SetStorageBoxPointer
	xor a
	ret

.party_swap
	ld a, [wPartyCount]
	cp c
	jr c, .to_the_end
	call SwapPartyMons
	xor a
	ret

.to_the_end
	ld c, e
	call ShiftPartySlotToEnd
	xor a
	ret

.box_swap
	push de
	call GetStorageBoxPointer
	pop hl
	push bc
	ld b, h
	ld c, l
	push de
	call GetStorageBoxPointer
	ld h, d
	ld l, e
	pop de
	push hl
	call SetStorageBoxPointer
	pop de
	pop bc
	call SetStorageBoxPointer
	xor a
	ret

CheckCurPartyMonFainted::
; Carry if every party member except wCurPartyMon has fainted.
	ld hl, wPartyMon1HP
	ld de, PARTYMON_STRUCT_LENGTH
	ld b, 0
.loop
	ld a, [wCurPartyMon]
	cp b
	jr z, .skip
	ld a, [hli]
	or [hl]
	jr nz, .healthy
	dec hl
.skip
	inc b
	ld a, [wPartyCount]
	cp b
	jr z, .none
	add hl, de
	jr .loop
.none
	scf
	ret
.healthy
	and a
	ret

; ---- the party --------------------------------------------------------------

SwapPartyMons:
; Swaps party slots c and e (from 1).  Preserves bc, de, hl.
	push hl
	push de
	push bc
	ld d, c
	dec d
	dec e
	ld hl, wPartyMon1
	ld bc, PARTYMON_STRUCT_LENGTH
	call .swap
	ld hl, wPartyMonNicknames
	ld bc, MON_NAME_LENGTH
	call .swap
	ld hl, wPartyMonOTs
	ld bc, NAME_LENGTH
	call .swap
	ld hl, wPartySpecies
	ld bc, 1
	call .swap
	pop bc
	pop de
	pop hl
	ret

.swap
	push de
	push hl
	ld a, d
	call AddNTimes
	ld a, e
	ld d, h
	ld e, l
	pop hl
	call AddNTimes
.byte
	ld a, [de]
	ld b, a
	ld a, [hl]
	ld [de], a
	inc de
	ld a, b
	ld [hli], a
	dec c
	jr nz, .byte
	pop de
	ret

ShiftPartySlotToEnd:
; Moves party slot c down to the last place, shifting the others up.
	ld a, [wPartyCount]
	cp c
	ret z
	ret c
	ld e, c
	inc c
	call SwapPartyMons
	jr ShiftPartySlotToEnd

CopyBetweenPartyAndTemp:
; Copies party slot c (from 1) into the buffer (b = 1) or back (b = 0).
	dec c
	ld hl, wPartyMon1
	ld de, wBufferMon
	ld a, PARTYMON_STRUCT_LENGTH
	call .copy
	ld hl, wPartyMonNicknames
	ld de, wBufferMonNickname
	ld a, MON_NAME_LENGTH
	call .copy
	ld hl, wPartyMonOTs
	ld de, wBufferMonOT
	ld a, NAME_LENGTH
	call .copy
	ld hl, wPartySpecies
	ld de, wBufferMonAltSpecies
	ld a, 1
.copy
	push bc
	push de
	ld d, b
	ld e, a
	ld a, c
	ld c, e
	ld b, 0
	call AddNTimes
	ld a, d
	pop de
	and a
	jr nz, .go
	push de
	ld d, h
	ld e, l
	pop hl
.go
	call CopyBytes
	pop bc
	ret

; ---- reading and writing entries -------------------------------------------

GetStorageBoxMon::
; Reads box b, slot c into wBufferMon (b = 0 is the party).  z if empty.
; Preserves bc, de, hl.
	xor a
	ld [wBufferMonSlot], a
	ld a, b
	ld [wBufferMonBox], a
	and a
	jr z, .party
	push de
	call GetStorageBoxPointer
	call GetStorageMon
	pop de
	ret z
	ld a, c
	ld [wBufferMonSlot], a
	ret

.party
	ld a, [wPartyCount]
	cp c
	jr nc, .occupied
	xor a
	ret
.occupied
	ld a, c
	ld [wBufferMonSlot], a
	push hl
	push de
	push bc
	ld b, 1
	call CopyBetweenPartyAndTemp
	ld a, [wBufferMonSpecies]
	ld [wCurSpecies], a
	call GetBaseData
	pop bc
	pop de
	pop hl
	or 1
	ret

GetStorageMon:
; Reads entry de into wBufferMon and works out its stats.  z if e = 0.
; Preserves bc, de, hl.
	ld a, e
	and a
	ret z
	push hl
	push de
	push bc
	call OpenPokeDB
	ld de, wBufferMon
	ld bc, BOXMON_STRUCT_LENGTH
	call CopyBytes
	ld de, wBufferMonAltSpecies
	ld bc, 1 + MON_NAME_LENGTH + NAME_LENGTH
	call CopyBytes
	call CloseSRAM
	call SetTempPartyMonData
	pop bc
	pop de
	pop hl
	or 1
	ret

AddStorageMon:
; Writes wBufferMon into entry de.  Does nothing if e = 0.  Preserves bc, de, hl.
	ld a, e
	and a
	ret z
	call SetStorageAllocationFlag
	push hl
	push de
	push bc
	call OpenPokeDB
	ld d, h
	ld e, l
	ld hl, wBufferMon
	ld bc, BOXMON_STRUCT_LENGTH
	call CopyBytes
	ld hl, wBufferMonAltSpecies
	ld bc, 1 + MON_NAME_LENGTH + NAME_LENGTH
	call CopyBytes
	call CloseSRAM
	pop bc
	pop de
	pop hl
	ret

OpenPokeDB::
; Opens the SRAM bank of entry de and points hl at it.  e must not be 0.
	push bc
	ld a, BANK(sDBMons1)
	ld hl, sDBMons1
	dec d
	jr z, .got_database
	ld a, BANK(sDBMons2)
	ld hl, sDBMons2
.got_database
	inc d
	call OpenSRAM
	ld a, e
	dec a
	ld bc, DBMON_LENGTH
	call AddNTimes
	pop bc
	ret

SetTempPartyMonData:
; A boxed Pokemon comes out with fresh stats, full HP and PP and no status.
	ld a, [wBufferMonSpecies]
	ld [wCurSpecies], a
	call GetBaseData
	ld a, [wBufferMonLevel]
	ld [wCurPartyLevel], a
	ld b, TRUE
	ld hl, wBufferMonStatExp - 1
	ld de, wBufferMonMaxHP
	predef CalcMonStats

	xor a
	ld [wBufferMonStatus], a
	ld [wBufferMonUnused], a

	ld hl, wBufferMonMaxHP
	ld de, wBufferMonHP
	ld a, [hli]
	ld [de], a
	inc de
	ld a, [hl]
	ld [de], a

	ld a, [wBufferMonAltSpecies]
	cp EGG
	jr nz, .not_egg
	xor a
	ld [de], a
	dec de
	ld [de], a
.not_egg
	; fallthrough

_RestoreBufferPP:
	ld hl, wBufferMonMoves
	ld de, wBufferMonPP
	ld a, NUM_MOVES
.loop
	push af
	ld a, [hli]
	and a
	jr z, .done
	push hl
	push de
	dec a
	ld hl, Moves + MOVE_PP
	ld bc, MOVE_LENGTH
	call AddNTimes
	ld a, BANK(Moves)
	call GetFarByte
	; each PP Up adds a fifth of the base, never more than 7
	ld b, a
	ld c, 0
.fifths
	sub 5
	jr c, .got_step
	inc c
	jr .fifths
.got_step
	ld a, c
	cp 8
	jr c, .step_ok
	ld c, 7
.step_ok
	pop de
	ld a, [de]
	and PP_UP_MASK
	ld h, a
	rlca
	rlca
	and 3
	jr z, .no_ups
	ld l, a
	ld a, b
.add
	add c
	dec l
	jr nz, .add
	ld b, a
.no_ups
	ld a, h
	or b
	ld [de], a
	inc de
	pop hl
	pop af
	dec a
	jr nz, .loop
	ret
.done
	pop af
	ret

; ---- the database ------------------------------------------------------------

_PointUsedFlag:
; de = entry.  Returns hl = its byte in the used list and a = its mask.
	ld hl, wDBUsed1
	ld a, d
	dec a
	jr z, .got_database
	ld hl, wDBUsed2
.got_database
	ld a, e
	dec a
	jp _FlagBit

IsStorageUsed::
; z if entry de is free (or e = 0).  Preserves bc, de, hl.
	ld a, e
	and a
	ret z
	push hl
	call _PointUsedFlag
	and [hl]
	pop hl
	ret

SetStorageAllocationFlag:
	ld a, e
	and a
	ret z
	push hl
	call _PointUsedFlag
	or [hl]
	ld [hl], a
	pop hl
	ret

NewStoragePointer:
; de = a free entry, or carry if there is none until the game is saved.
; Preserves bc, hl and wBufferMon.
	call .search
	ret nc
	call SanitizeStorageSystem
.search
	ld d, 1
.database
	ld e, 1
.entry
	call IsStorageUsed
	jr z, .found
	inc e
	ld a, e
	cp MONDB_ENTRIES + 1
	jr nz, .entry
	inc d
	ld a, d
	cp 3
	jr nz, .database
	scf
	ret
.found
	and a
	ret

NewStorageBoxPointer::
; Finds room for one more Pokemon: the current box first, then the others.
; Returns b = box, c = slot, de = entry, and
;   nc z: room in the current box      nc nz: room in another box
;    c z: every slot is taken           c nz: save first to free entries
	ld a, [wCurBox]
	inc a
	ld b, a
	ld a, NUM_BOXES
.box
	push af
	ld c, 1
.slot
	call GetStorageBoxPointer
	ld a, e
	and a
	jr z, .found
	inc c
	ld a, c
	cp MONS_PER_BOX + 1
	jr nz, .slot
	ld a, b
	inc a
	cp NUM_BOXES + 1
	jr c, .got_box
	ld a, 1
.got_box
	ld b, a
	pop af
	dec a
	jr nz, .box
	scf
	ret

.found
	pop af
	call NewStoragePointer
	jr nc, .ok
	or 1
	scf
	ret
.ok
	ld a, [wCurBox]
	inc a
	cp b
	ret z
	or 1
	ret

UpdateStorageBoxMonFromTemp::
; Writes wBufferMon back to where wBufferMonBox and wBufferMonSlot say.
; z on success.  nz if the game has to be saved first.
	ld a, [wBufferMonSlot]
	ld c, a
	ld a, [wBufferMonBox]
	ld b, a
	and a
	jr nz, .box
	call CopyBetweenPartyAndTemp
	xor a
	ret

.box
	call GetStorageBoxPointer
	push de ; the old entry
	ld e, 0
	call SetStorageBoxPointer
	call NewStoragePointer
	jr c, .no_room
	call AddStorageMon
	call SetStorageBoxPointer
	pop de
	xor a
	ret

.no_room
	pop de
	call SetStorageBoxPointer
	or 1
	ret

FlushStorageSystem:
; Rebuilds the list of used entries from both copies of the boxes.
	push hl
	push de
	push bc
	ld hl, wDBUsed1
	ld bc, wDBUsedEnd - wDBUsed1
	xor a
	call ByteFill
	ld b, 1
.box
	ld c, 1
.slot
	call GetStorageBoxPointer
	call SetStorageAllocationFlag
	inc c
	ld a, c
	cp MONS_PER_BOX + 1
	jr nz, .slot
	inc b
	ld a, b
	cp NUM_BOXES * 2 + 1
	jr nz, .box
	pop bc
	pop de
	pop hl
	ret

SanitizeStorageSystem::
; Empties any slot that points past the database, then rebuilds the used list.
	push hl
	push de
	push bc
	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	ld hl, sBoxMeta1
	ld b, NUM_BOXES * 2
.box
	ld c, MONS_PER_BOX
.slot
	ld a, [hl]
	cp MONDB_ENTRIES + 1
	jr c, .ok
	ld [hl], 0
.ok
	inc hl
	dec c
	jr nz, .slot
	ld de, BOXMETA_LENGTH - MONS_PER_BOX
	add hl, de
	dec b
	jr nz, .box
	call CloseSRAM
	call FlushStorageSystem
	pop bc
	pop de
	pop hl
	ret

_CountFreeEntries:
; a = free entries, at most 255.  Preserves bc, de, hl.
	push de
	push bc
	ld bc, 0
	ld d, 1
.database
	ld e, 1
.entry
	call IsStorageUsed
	jr nz, .used
	inc bc
.used
	inc e
	ld a, e
	cp MONDB_ENTRIES + 1
	jr nz, .entry
	inc d
	ld a, d
	cp 3
	jr nz, .database
	ld a, b
	and a
	ld a, c
	jr z, .done
	ld a, 255
.done
	pop bc
	pop de
	ret

EnsureStorageSpace::
; z if at least a entries can still be written.
	push bc
	ld b, a
	call _CountFreeEntries
	cp b
	jr nc, .enough
	call SanitizeStorageSystem
	call _CountFreeEntries
	cp b
	jr nc, .enough
	pop bc
	or 1
	ret
.enough
	pop bc
	xor a
	ret

; ---- the stats screen ---------------------------------------------------------

StatsScreenDPad:
; Up and down step through the other Pokemon of the box being looked at.
	ldh a, [hJoyPressed]
	and PAD_A | PAD_B | PAD_RIGHT | PAD_LEFT
	ld [wMenuJoypad], a
	ret nz
	ldh a, [hJoyPressed]
	and PAD_UP
	jr z, .down
	call PrevStorageBoxMon
	jr .stepped
.down
	ldh a, [hJoyPressed]
	and PAD_DOWN
	ret z
	call NextStorageBoxMon
.stepped
	jr z, .nothing
	ld a, [wBufferMonAltSpecies]
	ld [wCurPartySpecies], a
	ld a, [wBufferMonSpecies]
	ld [wCurSpecies], a
	call GetBaseData
	ldh a, [hJoyPressed]
	and PAD_UP | PAD_DOWN
	ld [wMenuJoypad], a
	ret
.nothing
	xor a
	ld [wMenuJoypad], a
	ret

; ---- a newly caught or given Pokemon ----------------------------------------

StoreNewBoxMon::
; Puts wBufferMon into the first free slot.  Carry on success.
	call NewStorageBoxPointer
	jr c, .full
	ld a, b
	ld [wSentBox], a
	ld a, c
	ld [wSentSlot], a
	call AddStorageMon
	call SetStorageBoxPointer
	scf
	ret
.full
	and a
	ret

ReloadSentMon::
; Loads what StoreNewBoxMon last stored back into wBufferMon.
	push bc
	ld a, [wSentBox]
	ld b, a
	ld a, [wSentSlot]
	ld c, a
	call GetStorageBoxMon
	pop bc
	ret

RewriteSentMon::
; Writes wBufferMon over that entry.  The entry was allocated a moment ago, so
; the save file does not point at it.
	push de
	push bc
	ld a, [wSentBox]
	ld b, a
	ld a, [wSentSlot]
	ld c, a
	call GetStorageBoxPointer
	call AddStorageMon
	pop bc
	pop de
	ret

; ---- the whole system ---------------------------------------------------------

InitializeBoxes::
; Empty boxes with their default names, for a new game.  The saved copy is left
; alone until the new game saves over it.
	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	ld hl, sBoxMeta1
	ld bc, NUM_BOXES * BOXMETA_LENGTH
	xor a
	call ByteFill

	ld b, 1
.name
	call _PointBoxMeta
	ld de, BOXMETA_NAME
	add hl, de
	ld de, .Box
	call CopyName2
	dec hl
	ld a, b
	cp 10
	jr c, .ones
	ld [hl], '1'
	inc hl
	sub 10
.ones
	add '0'
	ld [hli], a
	ld [hl], '@'

	call _PointBoxMeta
	ld de, BOXMETA_THEME
	add hl, de
	push hl
	ld hl, BillsPC_DefaultBoxThemes - 1
	ld e, b
	ld d, 0
	add hl, de
	ld a, [hl]
	pop hl
	ld [hl], a

	inc b
	ld a, b
	cp NUM_BOXES + 1
	jr nz, .name
	call CloseSRAM
	jp SanitizeStorageSystem

.Box:
	db "BOX@"

SaveStorageSystem::
; The boxes as they are now become the saved ones.
	call SanitizeStorageSystem
	ld hl, sBoxMeta1
	ld de, sSavedBoxMeta1
	jr _CopyBoxMeta

LoadStorageSystem::
; Back to the boxes as they were when the game was saved.
	ld hl, sSavedBoxMeta1
	ld de, sBoxMeta1
	call _CopyBoxMeta
	jp SanitizeStorageSystem

_CopyBoxMeta:
	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	ld bc, NUM_BOXES * BOXMETA_LENGTH
	call CopyBytes
	jp CloseSRAM

CountFreeBoxSlots::
; a = empty slots over all boxes, at most 255.
	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	ld hl, sBoxMeta1
	ld de, 0
	ld b, NUM_BOXES
.box
	ld c, MONS_PER_BOX
.slot
	ld a, [hli]
	and a
	jr nz, .taken
	inc de
.taken
	dec c
	jr nz, .slot
	push bc
	ld bc, BOXMETA_LENGTH - MONS_PER_BOX
	add hl, bc
	pop bc
	dec b
	jr nz, .box
	call CloseSRAM
	ld a, d
	and a
	ld a, e
	ret z
	ld a, 255
	ret

GetCurBoxName::
	ld a, [wCurBox]
	inc a
	ld b, a
	; fallthrough
GetBoxName::
; Box b's name into wStringBuffer1.
	ld c, 0
	call _CopyBoxName
	ld a, '@'
	ld [wStringBuffer1 + BOX_NAME_LENGTH], a
	ret

SetBoxName::
; wStringBuffer1 becomes box b's name.
	ld c, 1
	; fallthrough
_CopyBoxName:
	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	call _PointBoxMeta
	ld de, BOXMETA_NAME
	add hl, de
	ld de, wStringBuffer1
	dec c
	jr nz, .copy
	push de
	ld d, h
	ld e, l
	pop hl
.copy
	ld bc, BOX_NAME_LENGTH
	call CopyBytes
	jp CloseSRAM

_PointBoxTheme:
	ld a, BANK(sBoxMeta1)
	call OpenSRAM
	ld a, [wCurBox]
	inc a
	ld b, a
	call _PointBoxMeta
	ld de, BOXMETA_THEME
	add hl, de
	ret

GetBoxTheme::
	push bc
	call _PointBoxTheme
	ld a, [hl]
	pop bc
	jp CloseSRAM

SetBoxTheme::
	push bc
	push af
	call _PointBoxTheme
	pop af
	ld [hl], a
	pop bc
	jp CloseSRAM

PrevStorageBoxMon::
; Loads the Pokemon before wBufferMonSlot in wBufferMonBox.  z if none.
	push bc
	ld a, [wBufferMonSlot]
	ld b, a
	ld c, a
.loop
	dec c
	jr z, .none
	push bc
	ld a, [wBufferMonBox]
	ld b, a
	call GetStorageBoxMon
	pop bc
	jr z, .loop
	pop bc
	ret
.none
	ld a, b
	ld [wBufferMonSlot], a
	pop bc
	ret

NextStorageBoxMon::
; Loads the Pokemon after wBufferMonSlot in wBufferMonBox.  z if none.
	push bc
	ld a, [wBufferMonSlot]
	ld b, a
	ld c, a
.loop
	ld a, c
	cp MONS_PER_BOX
	jr z, .none
	inc c
	push bc
	ld a, [wBufferMonBox]
	ld b, a
	call GetStorageBoxMon
	pop bc
	jr z, .loop
	pop bc
	ret
.none
	ld a, b
	ld [wBufferMonSlot], a
	xor a
	pop bc
	ret

GetBoxThemeInE::
; For callers in other banks, which lose a on the way back.
	call GetBoxTheme
	ld e, a
	ret

INCLUDE "data/pc/default_box_themes.asm"
