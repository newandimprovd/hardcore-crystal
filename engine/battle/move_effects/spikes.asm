BattleCommand_Spikes:
	ld hl, wEnemyScreens
	ldh a, [hBattleTurn]
	and a
	jr z, .got_screens
	ld hl, wPlayerScreens
.got_screens

; HC-ENGINE: up to three layers like Showdown; fails at three.

	bit SCREENS_SPIKES, [hl]
	jr z, .layer_1
	bit SCREENS_SPIKES_2, [hl]
	jr z, .layer_2
	bit SCREENS_SPIKES_3, [hl]
	jr nz, .failed
	set SCREENS_SPIKES_3, [hl]
	jr .laid
.layer_2
	set SCREENS_SPIKES_2, [hl]
	jr .laid
.layer_1
	set SCREENS_SPIKES, [hl]
.laid

	call AnimateCurrentMove

	ld hl, SpikesText
	jp StdBattleTextbox

.failed
	jp FailMove
