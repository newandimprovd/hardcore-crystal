	object_const_def
	const CHERRYGROVEPOKECENTER1F_NURSE
	const CHERRYGROVEPOKECENTER1F_FISHER
	const CHERRYGROVEPOKECENTER1F_GENTLEMAN
	const CHERRYGROVEPOKECENTER1F_TEACHER
	const CHERRYGROVEPOKECENTER1F_TUTOR

CherrygrovePokecenter1F_MapScripts:
	def_scene_scripts

	def_callbacks

CherrygrovePokecenter1FNurseScript:
	jumpstd PokecenterNurseScript

CherrygrovePokecenter1FFisherScript:
	jumptextfaceplayer CherrygrovePokecenter1FFisherText

CherrygrovePokecenter1FGentlemanScript:
	jumptextfaceplayer CherrygrovePokecenter1FGentlemanText

CherrygrovePokecenter1FTeacherScript:
	jumptextfaceplayer CherrygrovePokecenter1FTeacherText

CherrygrovePokecenter1FTutorScript:
	faceplayer
	opentext
	writetext CherrygrovePokecenter1FTutorText
	waitbutton
	jumpstd MoveReminderScript

CherrygrovePokecenter1FTutorText:
	text "I remember every"
	line "move your buddy"
	para "ever knew. Even"
	line "the bad ones."
	done

CherrygrovePokecenter1FFisherText:
	text "Free healing."
	line "First thing in"
	para "this whole damn"
	line "world that didn't"
	para "send me a bill."
	line "I'm suspicious as"
	para "hell."
	done

CherrygrovePokecenter1FGentlemanText:
	text "I asked the nurse"
	line "who pays for all"
	para "this. She looked"
	line "at me until I quit"
	para "asking."
	done

CherrygrovePokecenter1FTeacherText:
	text "Healing is free"
	line "here. Enjoy it."

	para "Out there it costs"
	line "money. Everything"
	cont "does, eventually."
	done

CherrygrovePokecenter1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  7, CHERRYGROVE_CITY, 2
	warp_event  4,  7, CHERRYGROVE_CITY, 2

	def_coord_events

	def_bg_events

	def_object_events
	object_event  3,  1, SPRITE_NURSE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CherrygrovePokecenter1FNurseScript, -1
	object_event  2,  3, SPRITE_FISHER, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, CherrygrovePokecenter1FFisherScript, -1
	object_event  8,  6, SPRITE_GENTLEMAN, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CherrygrovePokecenter1FGentlemanScript, -1
	object_event  1,  6, SPRITE_TEACHER, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, CherrygrovePokecenter1FTeacherScript, -1
	object_event  7,  2, SPRITE_HC_ELDER_M, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, CherrygrovePokecenter1FTutorScript, -1
