; Hardcore Crystal: the CORKBOARD, laid out like the Fame Checker of FireRed (beta 1 review 5).
; A list of people with the portrait of the one under the cursor. A opens that person's six pins, each drawn as the sprite of whoever
; said it, and A on a pin reads the quote. The data is data/hardcore/corkboard.asm (made by tools/hardcore/areas/cork.py).

DEF CORK_ROWS EQU 6     ; names on the list at once
DEF CORK_PIN_SIZE EQU 10 ; dw flag, db sprite, db palette, dw title, dw place, dw quote
DEF CORK_ALL EQU HC_CORK_PEOPLE * HC_CORK_PINS

CorkboardScript::
	callasm HC_Corkboard
	refreshmap
	closetext
	end

HC_Corkboard::
	call DisableSpriteUpdates
	call LoadStandardMenuHeader
	call ClearBGPalettes
	call ClearSprites
	call LoadStandardFont
	call LoadFontsExtra
	xor a
	ld [wCorkPerson], a
	ld [wCorkTop], a
	call HC_CorkCountAll
.list
	call HC_CorkDrawList
.loop
	call HC_CorkJoy
	bit B_PAD_B, a
	jr nz, .quit
	bit B_PAD_A, a
	jr nz, .open
	bit B_PAD_UP, a
	jr nz, .up
	bit B_PAD_DOWN, a
	jr nz, .down
	jr .loop
.up
	ld a, [wCorkPerson]
	and a
	jr z, .loop
	dec a
	ld [wCorkPerson], a
	ld hl, wCorkTop
	cp [hl]
	jr nc, .list
	ld [hl], a
	jr .list
.down
	call HC_CorkListLength
	ld a, [wCorkPerson]
	inc a
	cp b
	jr nc, .loop
	ld [wCorkPerson], a
	sub CORK_ROWS - 1
	jr c, .list
	ld hl, wCorkTop
	cp [hl]
	jr c, .list
	ld [hl], a
	jr .list
.open
	ld a, [wCorkPerson]
	cp HC_CORK_PEOPLE
	jr z, .whole
	call HC_CorkMask
	and a
	jr z, .loop ; nobody you have heard of
	call HC_CorkShowPerson
	jr .list
.whole
	ld hl, HC_CorkFullText
	call PrintText
	jr .list
.quit
	call ClearSprites
	jp CloseSubmenu

HC_CorkJoy:
; waits for a button and returns it in a: A and B once, the arrows with a repeat
.loop
	call DelayFrame
	call JoyTextDelay
	ldh a, [hJoyPressed]
	and PAD_A | PAD_B
	ret nz
	ldh a, [hJoyLast]
	and PAD_CTRL_PAD
	ret nz
	jr .loop

HC_CorkListLength:
; b = rows on the list: the people, and one more once every pin is in
	ld b, HC_CORK_PEOPLE
	ld a, [wCorkTotal]
	cp CORK_ALL
	ret nz
	inc b
	ret

HC_CorkPinEntry:
; a = pin number over the whole board -> hl = its entry
	ld hl, HC_CorkPins
	ld bc, CORK_PIN_SIZE
	jp AddNTimes

HC_CorkIsPinned:
; hl = a pin entry -> nz when its flag is set; hl is kept
	push hl
	ld a, [hli]
	ld d, [hl]
	ld e, a
	ld b, CHECK_FLAG
	call EventFlagAction
	ld a, c
	and a
	pop hl
	ret

HC_CorkFirstPin:
; a = person -> a = the number of that person's first pin
	ld c, a
	add a
	add c
	add a ; * HC_CORK_PINS
	ret
	assert HC_CORK_PINS == 6

HC_CorkMask:
; a = person -> wCorkMask (one bit a pin), a = how many of the six are in
	call HC_CorkFirstPin
	call HC_CorkPinEntry
	xor a
	ld [wCorkMask], a
	ld [wCorkCount], a
	ld a, 1
	ld [wCorkBit], a
.pin
	call HC_CorkIsPinned
	jr z, .next
	ld a, [wCorkBit]
	ld b, a
	ld a, [wCorkMask]
	or b
	ld [wCorkMask], a
	ld a, [wCorkCount]
	inc a
	ld [wCorkCount], a
.next
	ld bc, CORK_PIN_SIZE
	add hl, bc
	ld a, [wCorkBit]
	add a
	ld [wCorkBit], a
	cp 1 << HC_CORK_PINS
	jr c, .pin
	ld a, [wCorkCount]
	ret

HC_CorkCountAll:
	ld hl, HC_CorkPins
	ld a, CORK_ALL
	ld [wCorkBit], a
	xor a
	ld [wCorkTotal], a
.pin
	call HC_CorkIsPinned
	jr z, .next
	ld a, [wCorkTotal]
	inc a
	ld [wCorkTotal], a
.next
	ld bc, CORK_PIN_SIZE
	add hl, bc
	ld a, [wCorkBit]
	dec a
	ld [wCorkBit], a
	jr nz, .pin
	ret

HC_CorkPersonEntry:
; a = person -> hl = name pointer, trainer class
	ld hl, HC_CorkPeople
	ld bc, 3
	jp AddNTimes

HC_CorkBlankScreen:
	xor a
	ldh [hBGMapMode], a
	call ClearSprites
	hlcoord 0, 0
	ld bc, SCREEN_AREA
	ld a, ' '
	call ByteFill
	hlcoord 0, 0, wAttrmap
	ld bc, SCREEN_AREA
	ld a, PAL_BG_TEXT
	jp ByteFill

HC_CorkShowScreen:
	ld a, TRUE
	ldh [hCGBPalUpdate], a
	jp WaitBGMap2

HC_CorkPortraitPic:
; a = trainer class: load its picture and its colors
	ld [wTrainerClass], a
	ld de, vTiles2
	farcall GetTrainerPic
	xor a
	ldh [hBGMapMode], a
	ld hl, TrainerPalettes
	ld bc, 4
	ld a, [wTrainerClass]
	call AddNTimes
	ld de, wCorkPal + 2
	ld bc, 4
	ld a, BANK(TrainerPalettes)
	call FarCopyBytes
	ld hl, wCorkPal
	ld a, LOW(PALRGB_WHITE)
	ld [hli], a
	ld [hl], HIGH(PALRGB_WHITE)
	ld hl, wCorkPal + 6
	xor a
	ld [hli], a
	ld [hl], a
	ret

HC_CorkPalettes:
; the plain text colors everywhere, the portrait's own in palette 1, the overworld's people colors for the sprites
	ld hl, HC_CorkBGPals
	ld de, wBGPals1
	ld bc, 8 palettes
	ld a, BANK(wBGPals1)
	call FarCopyWRAM
	ld hl, wCorkPal
	ld de, wBGPals1 palette 1
	ld bc, 1 palettes
	ld a, BANK(wBGPals1)
	call FarCopyWRAM
	ld hl, HC_CorkObjPals + 8 palettes ; the daytime row
	ld de, wOBPals1
	ld bc, 8 palettes
	ld a, BANK(wOBPals1)
	call FarCopyWRAM
	jp SetDefaultBGPAndOBP

HC_CorkPlacePic:
; hl = the top left cell of a 7x7 portrait
	push hl
	xor a
	ldh [hGraphicStartTile], a
	lb bc, 7, 7
	predef PlaceGraphic
	pop hl
	ld de, wAttrmap - wTilemap
	add hl, de
	ld b, 7
.row
	ld c, 7
	push hl
.cell
	ld a, 1
	ld [hli], a
	dec c
	jr nz, .cell
	pop hl
	ld de, SCREEN_WIDTH
	add hl, de
	dec b
	jr nz, .row
	ret

HC_CorkDrawList:
	ld a, [wCorkPerson]
	cp HC_CORK_PEOPLE
	jr z, .no_pic
	call HC_CorkMask
	and a
	jr z, .no_pic
	ld a, [wCorkPerson]
	call HC_CorkPersonEntry
	inc hl
	inc hl
	ld a, [hl]
	call HC_CorkPortraitPic
.no_pic
	call HC_CorkBlankScreen
	hlcoord 0, 0
	lb bc, 1, 18
	call Textbox
	hlcoord 1, 1
	ld de, HC_CorkTitle
	call PlaceString
	hlcoord 14, 1
	ld de, wCorkTotal
	lb bc, 1, 2
	call PrintNum
	hlcoord 16, 1
	ld de, HC_CorkOfAll
	call PlaceString
	hlcoord 7, 3
	lb bc, 12, 11
	call Textbox

	ld a, [wCorkTop]
	ld b, CORK_ROWS
	hlcoord 9, 4
.name
	push bc
	push af
	push hl
	call HC_CorkNameOf
	pop hl
	push hl
	call PlaceString
	pop hl
	ld de, SCREEN_WIDTH * 2
	add hl, de
	pop af
	inc a
	pop bc
	dec b
	jr nz, .name

	; the cursor
	ld a, [wCorkTop]
	ld b, a
	ld a, [wCorkPerson]
	sub b
	hlcoord 8, 4
	ld bc, SCREEN_WIDTH * 2
	call AddNTimes
	ld [hl], '▶'
	; more above, more below
	ld a, [wCorkTop]
	and a
	jr z, .top
	hlcoord 13, 3
	ld [hl], '▲'
.top
	call HC_CorkListLength
	ld a, [wCorkTop]
	add CORK_ROWS
	cp b
	jr nc, .bottom
	hlcoord 13, 16
	ld [hl], '▼'
.bottom
	hlcoord 1, 17
	ld de, HC_CorkLeave
	call PlaceString

	; the portrait and how much is known about him
	ld a, [wCorkPerson]
	cp HC_CORK_PEOPLE
	jr z, .unknown
	call HC_CorkMask
	and a
	jr z, .unknown
	hlcoord 0, 3
	call HC_CorkPlacePic
	hlcoord 1, 11
	ld de, HC_CorkPinned
	call PlaceString
	hlcoord 2, 13
	call HC_CorkPrintCount
	jr .colors
.unknown
	hlcoord 3, 6
	ld [hl], '?'
.colors
	call HC_CorkPalettes
	jp HC_CorkShowScreen

HC_CorkPrintCount:
; hl = where to print "n/6"
	ld a, [wCorkCount]
	add '0'
	ld [hli], a
	ld de, HC_CorkOfSix
	jp PlaceString

HC_CorkNameOf:
; a = row of the list -> de = what it says
	cp HC_CORK_PEOPLE
	jr z, .whole
	push af
	call HC_CorkMask
	pop bc
	and a
	ld de, HC_CorkUnknown
	ret z
	ld a, b
	call HC_CorkPersonEntry
	ld e, [hl]
	inc hl
	ld d, [hl]
	ret
.whole
	ld de, HC_CorkWhole
	ld a, [wCorkTotal]
	cp CORK_ALL
	ret z
	ld de, HC_CorkNothing
	ret

HC_CorkShowPerson:
	xor a
	ld [wCorkSlot], a
	call HC_CorkDrawPerson
.loop
	call HC_CorkDrawPin
	call HC_CorkJoy
	bit B_PAD_B, a
	jp nz, ClearSprites
	bit B_PAD_A, a
	jr nz, .read
	ld hl, wCorkSlot
	bit B_PAD_LEFT, a
	jr nz, .left
	bit B_PAD_RIGHT, a
	jr nz, .right
	bit B_PAD_UP, a
	jr nz, .up
	ld a, [hl] ; down
	cp 3
	jr nc, .loop
	add 3
	ld [hl], a
	jr .loop
.up
	ld a, [hl]
	sub 3
	jr c, .loop
	ld [hl], a
	jr .loop
.left
	ld a, [hl]
	and a
	jr z, .loop
	dec [hl]
	jr .loop
.right
	ld a, [hl]
	cp HC_CORK_PINS - 1
	jr z, .loop
	inc [hl]
	jr .loop
.read
	call HC_CorkSlotEntry
	call HC_CorkIsPinned
	jr z, .loop
	ld de, 8
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	call PrintText
	jr .loop

HC_CorkSlotEntry:
; -> hl = the entry of the pin under the cursor
	ld a, [wCorkPerson]
	call HC_CorkFirstPin
	ld hl, wCorkSlot
	add [hl]
	jp HC_CorkPinEntry

HC_CorkSlotCell:
; a = slot -> d = column, e = row of its top left cell on the screen
	ld e, 7
	cp 3
	jr c, .row
	sub 3
	ld e, 10
.row
	ld d, a
	add a
	add d
	add a ; * 6
	add 3
	ld d, a
	ret

HC_CorkCellAddr:
; d = column, e = row -> hl = that cell of the tilemap
	hlcoord 0, 0
	ld a, e
	ld bc, SCREEN_WIDTH
	call AddNTimes
	ld c, d
	ld b, 0
	add hl, bc
	ret

HC_CorkDrawPerson:
	call HC_CorkBlankScreen
	ld a, [wCorkPerson]
	call HC_CorkMask
	hlcoord 0, 0
	call HC_CorkPlacePic
	ld a, [wCorkPerson]
	call HC_CorkPersonEntry
	ld e, [hl]
	inc hl
	ld d, [hl]
	hlcoord 8, 1
	call PlaceString
	hlcoord 8, 3
	call HC_CorkPrintCount
	hlcoord 12, 3
	ld de, HC_CorkPinned
	call PlaceString

	xor a
.slot
	ld [wCorkSlot], a
	call HC_CorkSlotEntry
	call HC_CorkIsPinned
	jr z, .empty
	call HC_CorkDrawSprite
	jr .next
.empty
	ld a, [wCorkSlot]
	call HC_CorkSlotCell
	call HC_CorkCellAddr
	ld [hl], '?'
.next
	ld a, [wCorkSlot]
	inc a
	cp HC_CORK_PINS
	jr c, .slot
	xor a
	ld [wCorkSlot], a
	hlcoord 0, 12
	lb bc, 4, 18
	call Textbox
	call HC_CorkPalettes
	jp HC_CorkShowScreen

HC_CorkDrawSprite:
; hl = the entry of a pinned slot (wCorkSlot): the four tiles of the sprite facing down, and four objects showing them
	inc hl
	inc hl
	ld e, [hl] ; sprite
	inc hl
	ld a, [hl] ; palette
	ld [wCorkAttr], a
	farcall HC_GetSpriteByE ; de = graphics, b = bank
	ld c, 4
	ld a, [wCorkSlot]
	swap a
	add a
	add a ; * 64: four tiles of 16 bytes
	ld l, a
	ld h, HIGH(vTiles0)
	ld a, [wCorkSlot]
	cp 4
	jr c, .low
	inc h
.low
	call Request2bpp

	ld a, [wCorkSlot]
	call HC_CorkSlotCell
	ld a, e
	add a
	add a
	add a
	add 16
	ld e, a ; y
	ld a, d
	add a
	add a
	add a
	add 8
	ld d, a ; x
	ld a, [wCorkSlot]
	add a
	add a
	add a
	add a ; 16 bytes of objects a slot
	ld c, a
	ld b, 0
	ld hl, wShadowOAM
	add hl, bc
	ld a, [wCorkSlot]
	add a
	add a
	ld c, a ; first tile
	ld a, [wCorkAttr]
	ld b, a ; attributes
	call .object
	ld a, d
	add 8
	ld d, a
	inc c
	call .object
	ld a, d
	sub 8
	ld d, a
	ld a, e
	add 8
	ld e, a
	inc c
	call .object
	ld a, d
	add 8
	ld d, a
	inc c
.object
	ld a, e
	ld [hli], a
	ld a, d
	ld [hli], a
	ld a, c
	ld [hli], a
	ld a, b
	ld [hli], a
	ret

HC_CorkDrawPin:
; the cursor beside the chosen slot, and that pin's title and place in the box below
	xor a
	ldh [hBGMapMode], a
	ld a, 0
.clear
	push af
	call HC_CorkSlotCell
	dec d
	call HC_CorkCellAddr
	ld [hl], ' '
	pop af
	inc a
	cp HC_CORK_PINS
	jr c, .clear
	ld a, [wCorkSlot]
	call HC_CorkSlotCell
	dec d
	call HC_CorkCellAddr
	ld [hl], '▶'
	hlcoord 0, 12
	lb bc, 4, 18
	call Textbox
	call HC_CorkSlotEntry
	call HC_CorkIsPinned
	jr z, .empty
	ld de, 4
	add hl, de
	push hl
	ld e, [hl]
	inc hl
	ld d, [hl]
	hlcoord 1, 14
	call PlaceString
	pop hl
	inc hl
	inc hl
	ld e, [hl]
	inc hl
	ld d, [hl]
	hlcoord 1, 16
	call PlaceString
	jp WaitBGMap
.empty
	hlcoord 1, 14
	ld de, HC_CorkNotYet
	call PlaceString
	hlcoord 1, 16
	ld de, HC_CorkListen
	call PlaceString
	jp WaitBGMap

HC_CorkTitle:   db "CORKBOARD@"
HC_CorkOfAll:   db "/72@"
HC_CorkOfSix:   db "/6@"
HC_CorkPinned:  db "PINNED@"
HC_CorkLeave:   db "B: LEAVE@"
HC_CorkUnknown: db "??????@"
HC_CorkWhole:   db "ALL OF IT@"
HC_CorkNothing: db "@"
HC_CorkNotYet:  db "NOT PINNED YET@"
HC_CorkListen:  db "Keep listening.@"
	assert CORK_ALL == 72
	assert HC_CorkPinsEnd - HC_CorkPins == CORK_ALL * CORK_PIN_SIZE

HC_CorkBGPals:
rept 8
	RGB 31,31,31, 21,21,21, 13,13,13, 00,00,00
endr

HC_CorkObjPals:
INCLUDE "gfx/overworld/npc_sprites.pal"
