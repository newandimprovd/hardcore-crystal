; Hardcore Crystal story: kill milestones, the rival's fall, the New Bark Town portal, endings.
; Everything here lives in one ROMX section ("Hardcore Story"); TrainerDeathScript reaches it with farsjump.

HC_CheckStory:
; After a kill: wScriptVar = 0 nothing happens, 1 = the kill counter has reached HC_TSUNAMI_KILLS and the tidal wave news has not run yet,
; otherwise the kind of the story boss that was just beaten (2 = the rival, 3 = the final boss), looked up by trainer class and id in HC_StoryBosses.
; The news is tied to the flag and not to the exact count, so it still runs on the next kill when the 400th was a boss.
	ld hl, HC_StoryBosses
.loop
	ld a, [hli]
	cp -1
	jr z, .milestone
	ld b, a
	ld a, [hli]
	ld c, a
	ld a, [hli]
	ld d, a
	ld a, [wTempTrainerClass]
	cp b
	jr nz, .loop
	ld a, [wTempTrainerID]
	cp c
	jr nz, .loop
	ld a, d
	ld [wScriptVar], a
	ret

.milestone
	ld de, EVENT_HC_TIDAL_WAVE
	ld b, CHECK_FLAG
	call EventFlagAction
	ld a, c
	and a
	jr nz, .none ; the news has run
	ld hl, wHCKillCount
	ld a, [hli]
	ld c, a
	ld a, [hl]
	cp HIGH(HC_TSUNAMI_KILLS)
	jr c, .none
	jr nz, .news
	ld a, c
	cp LOW(HC_TSUNAMI_KILLS)
	jr c, .none
.news
	ld a, 1
	ld [wScriptVar], a
	ret

.none
	xor a
	ld [wScriptVar], a
	ret

HC_WorldTier::
; For map scripts (callasm): how far the killings have gone, the second thing townsfolk and signs say depends on it.
; wScriptVar = 0 before the killer is talked about (fewer than HC_WORLD_MID_KILLS kills), 1 once the killings are known, 2 after the tidal wave news.
DEF HC_WORLD_MID_KILLS EQU 50
	ld de, EVENT_HC_TIDAL_WAVE
	ld b, CHECK_FLAG
	call EventFlagAction
	ld a, c
	and a
	ld a, 2
	jr nz, .done
	ld hl, wHCKillCount
	ld a, [hli]
	ld c, a
	ld a, [hl]
	and a
	ld a, 1
	jr nz, .done
	ld a, c
	cp HC_WORLD_MID_KILLS
	ld a, 1
	jr nc, .done
	xor a
.done
	ld [wScriptVar], a
	ret

HC_StoryDispatch::
	ifequal 1, HC_MilestoneNews
	ifequal 2, HC_RivalFalls
	ifequal 3, HC_FinnFalls
	end

HC_MilestoneNews:
	setevent EVENT_HC_TIDAL_WAVE
	pause 20
	opentext
	writetext HC_TidalText1
	waitbutton
	writetext HC_TidalText2
	waitbutton
	writetext HC_TidalText3
	waitbutton
	writetext HC_TidalText4
	waitbutton
	writetext HC_TidalText5
	waitbutton
	closetext
	end

HC_RivalFalls:
	setevent EVENT_HC_RIVAL_FELL
	pause 20
	opentext
	writetext HC_RivalText1
	waitbutton
	checkevent EVENT_GOT_TOTODILE_FROM_ELM
	iftrue .Meganium ; the player took TOTODILE, so the rival had CHIKORITA
	checkevent EVENT_GOT_CHIKORITA_FROM_ELM
	iftrue .Typhlosion ; the player took CHIKORITA, so the rival had CYNDAQUIL
	getmonname STRING_BUFFER_3, FERALIGATR ; the player took CYNDAQUIL, so the rival had TOTODILE
	writetext HC_RivalGotText
	playsound SFX_CAUGHT_MON
	waitsfx
	waitbutton
	givepoke FERALIGATR, 75
	sjump .Back

.Meganium:
	getmonname STRING_BUFFER_3, MEGANIUM
	writetext HC_RivalGotText
	playsound SFX_CAUGHT_MON
	waitsfx
	waitbutton
	givepoke MEGANIUM, 75
	sjump .Back

.Typhlosion:
	getmonname STRING_BUFFER_3, TYPHLOSION
	writetext HC_RivalGotText
	playsound SFX_CAUGHT_MON
	waitsfx
	waitbutton
	givepoke TYPHLOSION, 75
.Back:
	setevent EVENT_HC_STOLEN_BACK
	writetext HC_RivalText3
	waitbutton
	writetext HC_RivalText4
	waitbutton
	writetext HC_RivalText5
	waitbutton
	writetext HC_RivalText6
	waitbutton
	writetext HC_RivalText7
	waitbutton
	writetext HC_RivalText8
	waitbutton
	closetext
	setevent EVENT_HC_CRATER
	setevent EVENT_HC_ELM_AT_RIM
	end

HC_RivalGotText:
	text "<PLAYER> took back"
	line "@"
	text_ram wStringBuffer3
	text "."
	done

HC_FinnFalls:
; The final boss is dead: the player wakes on the rim of the New Bark Town crater where PROF. ELM waits.
	setevent EVENT_HC_FINN_FELL
	pause 20
	opentext
	writetext HC_FinnText1
	waitbutton
	writetext HC_FinnText2
	waitbutton
	writetext HC_FinnText3
	waitbutton
	writetext HC_FinnText4
	waitbutton
	closetext
	special FadeOutToWhite
	playsound SFX_WARP_TO
	waitsfx
	warp NEW_BARK_TOWN, 10, 10
	end

; New Bark Town after the rival fell -----------------------------------------------------------

HC_PortalScript::
	checkevent EVENT_HC_CRATER
	iffalse .Closed
	opentext
	writetext HC_PortalText1
	waitbutton
	writetext HC_PortalAsk
	yesorno
	iffalse .No
	writetext HC_PortalGo
	waitbutton
	closetext
	special FadeOutToWhite
	playsound SFX_WARP_TO
	waitsfx
	warp DIS_GATE, 4, 6
	end

.No:
	writetext HC_PortalNo
	waitbutton
	closetext
	end

.Closed:
	end

HC_ElmRimScript::
	faceplayer
	opentext
	checkevent EVENT_HC_ENDED
	iftrue .Ended
	checkevent EVENT_HC_FINN_FELL
	iftrue .AfterFinn
	writetext HC_ElmText1
	waitbutton
	writetext HC_ElmText2
	waitbutton
	writetext HC_ElmText3
	waitbutton
	writetext HC_ElmText4
	waitbutton
	closetext
	end

.Ended:
	writetext HC_ElmDone
	waitbutton
	closetext
	end

.AfterFinn:
	writetext HC_ElmEnd1
	waitbutton
	; the stolen POKéMON was the rival's starter: its fully evolved form has to be in the party
	checkevent EVENT_GOT_TOTODILE_FROM_ELM
	iftrue .WantElderwood ; the player took TOTODILE, the rival had CHIKORITA
	checkevent EVENT_GOT_CHIKORITA_FROM_ELM
	iftrue .WantCaldera ; the player took CHIKORITA, the rival had CYNDAQUIL
	setval DEATHROLL ; the player took CYNDAQUIL, the rival had TOTODILE
	sjump .Check

.WantElderwood:
	setval ELDERWOOD
	sjump .Check

.WantCaldera:
	setval CALDERA
.Check:
	special FindPartyMonThatSpecies
	iftrue .TheEnd
	writetext HC_ElmEndNot
	waitbutton
	closetext
	end

.TheEnd:
	writetext HC_ElmEnd2
	waitbutton
	writetext HC_ElmEnd3
	waitbutton
	writetext HC_ElmEnd4
	waitbutton
	writetext HC_ElmEnd5
	waitbutton
	; the true ending: Bruno reborn as Nick and the grave in the Abyss read (PURGATORIO), and the Trumpet if it is carried
	checkevent EVENT_PURG_NICK
	iffalse .NormalEnd
	checkevent EVENT_ABYSS_GRAVE_READ
	iffalse .NormalEnd
	setevent EVENT_HC_TRUE_END
	writetext HC_TrueEndText
	waitbutton
	checkitem TRUMPET
	iffalse .NormalEnd
	writetext HC_TrumpetText
	waitbutton
.NormalEnd:
	closetext
	setevent EVENT_HC_ENDED
	halloffame ; saves, hall of fame, credits; Continue then spawns in the mansion bedroom (intro_menu.asm)
	end

HC_LullCharmScript::
; The LULL CHARM key item flips the charm: EVENT_HC_LULL_OFF set = off (HC_ApplyLullCharm in engine/overworld/wildmons.asm ignores the charm).
	checkevent EVENT_HC_LULL_OFF
	iftrue .SwitchOn
	setevent EVENT_HC_LULL_OFF
	opentext
	writetext HC_LullOffText
	waitbutton
	closetext
	end

.SwitchOn:
	clearevent EVENT_HC_LULL_OFF
	opentext
	writetext HC_LullOnText
	waitbutton
	closetext
	end

HC_LullOffText:
	text "LULL CHARM: OFF."
	line "The grass can"
	cont "see you again."
	done

HC_LullOnText:
	text "LULL CHARM: ON."
	line "The grass loses"
	cont "interest."
	done

INCLUDE "data/hardcore/story_bosses.asm"
INCLUDE "data/hardcore/story_text.asm"
