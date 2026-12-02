CriticalHitChances:
	; HC-ENGINE: Gen 8 critical hit rates. The table is a threshold out of 256 for each critical hit stage.
	db 11  ; stage 0: 1/24 (4.3%)
	db 32  ; stage 1: 1/8
	db 128 ; stage 2: 1/2
	db 255 ; stage 3 and up: always (BattleCommand_Critical does not roll)
	db 255 ; stage 4
	db 255 ; stage 5
	db 255 ; stage 6
