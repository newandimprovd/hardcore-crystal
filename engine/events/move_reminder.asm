; Hardcore Crystal: the move tutor of the healing centres (beta 1 review 13).

DEF MOVE_REMINDER_MAX EQU 18 ; the longest level-up list of any species

; special: choose a party Pokemon, list the level-up moves it has passed and does not know, teach the one picked.
; wScriptVar out: 0 nothing taught, 1 taught, 2 that one has nothing to get back
MoveReminder::
	xor a
	ld [wScriptVar], a
	call DisableSpriteUpdates
	call LoadStandardMenuHeader
	call .ChooseMon ; carry: backed out
	jp c, CloseSubmenu

	call .ListMoves
	ld a, [wMoveReminderCount]
	and a
	jr nz, .pick
	ld a, 2
	ld [wScriptVar], a
	jp CloseSubmenu

; the list and the learning both happen over the party screen, as with a TM: the move boxes are made for a full screen
.pick
	ld hl, MoveReminderWhichText
	call PrintText
	call LoadStandardMenuHeader ; keeps the screen under the list
	ld hl, .MenuHeader
	call CopyMenuHeader
	hlcoord 4, 0
	lb bc, 10, 14
	call Textbox
	call WaitBGMap
	farcall _LoadFontsExtra2 ; the up arrow of the list; it sits on an HP bar tile, all under the box
	ld a, 1
	ld [wMenuCursorPosition], a
	xor a
	ld [wMenuScrollPosition], a
	call ScrollingMenu
	call CloseWindow ; back to the screen saved before the list
	call LoadFontsBattleExtra ; and the HP bar tiles back
	ld a, [wMenuJoypad]
	cp PAD_B
	jr z, .done
	ld a, [wMenuSelection]
	cp -1
	jr z, .done
	ld [wPutativeTMHMMove], a
	ld [wNamedObjectIndex], a
	call GetMoveName
	call CopyName1
	predef LearnMove
	ld a, b
	ld [wScriptVar], a
.done
	jp CloseSubmenu

.MenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 5, 1, 18, 10
	dw .MenuData
	db 1 ; default option

.MenuData:
	db SCROLLINGMENU_DISPLAY_ARROWS ; flags
	db 5, 0 ; rows, columns
	db SCROLLINGMENU_ITEMS_NORMAL ; item format
	dbw 0, wMoveReminderCount
	dba .PlaceMoveName
	dba NULL
	dba NULL

.PlaceMoveName:
	push de
	ld a, [wMenuSelection]
	ld [wNamedObjectIndex], a
	call GetMoveName
	pop hl
	jp PlaceString

; the party screen; returns carry if the player backed out
.ChooseMon:
	call ClearBGPalettes
	farcall LoadPartyMenuGFX
	farcall InitPartyMenuWithCancel
	farcall InitPartyMenuGFX
	ld a, PARTYMENUACTION_CHOOSE_POKEMON
	ld [wPartyMenuActionText], a
.again
	farcall WritePartyMenuTilemap
	farcall PlacePartyMenuText
	call WaitBGMap
	call SetDefaultBGPAndOBP
	call DelayFrame
	farcall PartyMenuSelect
	ret c
	ld a, [wCurPartySpecies]
	cp EGG
	jr nz, .chosen
	ld de, SFX_WRONG
	call PlaySFX
	call WaitSFX
	jr .again

.chosen
	and a
	ret

; wMoveReminderCount/List: every level-up move of the species up to its level that it does not know now
.ListMoves:
	ld hl, wMoveReminderCount
	xor a
	ld [hli], a
	ld [hl], -1
	ld a, MON_SPECIES
	call GetPartyParamLocation
	ld a, [hl]
	ld [wCurPartySpecies], a
	dec a
	ld c, a
	ld b, 0
	ld hl, EvosAttacksPointers
	add hl, bc
	add hl, bc
	ld a, BANK(EvosAttacksPointers)
	call GetFarWord
.skip_evolutions
	ld a, BANK(EvosAttacksPointers)
	call GetFarByte
	inc hl
	and a
	jr nz, .skip_evolutions
.next
	ld a, BANK(EvosAttacksPointers)
	call GetFarByte ; level
	inc hl
	and a
	ret z
	ld b, a
	ld a, BANK(EvosAttacksPointers)
	call GetFarByte ; move
	inc hl
	ld c, a
	push hl
	ld a, MON_LEVEL
	call GetPartyParamLocation
	ld a, [hl]
	cp b
	jr c, .skip ; not grown that far yet
	ld a, MON_MOVES
	call GetPartyParamLocation
	ld b, NUM_MOVES
.known
	ld a, [hli]
	cp c
	jr z, .skip
	dec b
	jr nz, .known
	; not already on the list
	ld hl, wMoveReminderList
.listed
	ld a, [hli]
	cp c
	jr z, .skip
	cp -1
	jr nz, .listed
	ld a, [wMoveReminderCount]
	cp MOVE_REMINDER_MAX
	jr nc, .skip
	inc a
	ld [wMoveReminderCount], a
	dec hl ; the terminator
	ld [hl], c
	inc hl
	ld [hl], -1
.skip
	pop hl
	jr .next

MoveReminderWhichText:
	text_far _MoveReminderWhichText
	text_end

SECTION "HC Move Reminder Text", ROMX

_MoveReminderWhichText::
	text "Which one should"
	line "it get back?"
	done

_MoveReminderAskText::
	text "Want me to drag an"
	line "old move back?"
	done

_MoveReminderDoneText::
	text "There. Like it"
	line "never left."
	done

_MoveReminderNothingText::
	text "That one hasn't"
	line "forgotten shit."
	done

_MoveReminderNoText::
	text "Cool. Come back"
	line "when it's drooling."
	done
