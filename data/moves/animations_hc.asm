; Hardcore Crystal: bespoke animations for the 39 moves that used to borrow the animation of an older move.
; Every script here is built from the vanilla effect sheets (gfx/battle_anims) and the recoloured objects added in
; data/battle_anims/objects.asm (a fang in fire, lightning or ice colours, a claw in dragon blue, a green X cut).
; Coordinates follow the rest of this folder: the target sits near 136,56, the user near 48,88.  tools/hardcore/test_move_anims.py plays them.

; ---------------------------------------------------------------- blades and claws

BattleAnim_HC_DragonClaw:
	anim_2gfx BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $2, $0
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT_BLUE, 152, 36, $0
	anim_wait 5
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT_BLUE, 140, 44, $0
	anim_wait 5
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT_BLUE, 128, 52, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_BLUE, 136, 52, $0
	anim_wait 24
	anim_ret

BattleAnim_HC_ShadowClaw:
	anim_2gfx BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_BLACK_HUES, $0, $8, $0
	anim_wait 10
	anim_sound 0, 1, SFX_SCRATCH
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_LEFT, 148, 40, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_LEFT, 140, 48, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_LEFT, 132, 56, $0
	anim_wait 10
	anim_sound 0, 1, SFX_SCRATCH
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_RIGHT, 124, 40, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_RIGHT, 132, 48, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_RIGHT, 140, 56, $0
	anim_wait 6
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 136, 48, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_NightSlash:
	anim_2gfx BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_BLACK_HUES, $0, $8, $0
	anim_wait 12
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_RIGHT, 120, 40, $0
	anim_wait 6
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT, 152, 40, $0
	anim_wait 6
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $20, $3, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $2
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX, 136, 56, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_PsychoCut:
	anim_3gfx BATTLE_ANIM_GFX_PSYCHIC, BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_ALTERNATE_HUES, $0, $2, $0
	anim_sound 6, 2, SFX_PSYCHIC
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $2
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $2
	anim_wait 18
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_UP_RIGHT_RED, 120, 68, $0
	anim_wait 5
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_UP_RIGHT_RED, 136, 60, $0
	anim_wait 5
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_UP_RIGHT_RED, 152, 52, $0
	anim_wait 8
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_RED, 136, 56, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_XScissor:
	anim_2gfx BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_HIT
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CROSS_CHOP1_GREEN, 152, 40, $0
	anim_obj BATTLE_ANIM_OBJ_CROSS_CHOP2_GREEN, 120, 72, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $2, $0
	anim_sound 0, 1, SFX_VICEGRIP
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_GREEN, 136, 56, $0
	anim_wait 24
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CROSS_CHOP1_GREEN, 152, 40, $0
	anim_obj BATTLE_ANIM_OBJ_CROSS_CHOP2_GREEN, 120, 72, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $6, $4
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_GREEN, 136, 56, $0
	anim_wait 32
	anim_ret

; ---------------------------------------------------------------- fangs

BattleAnim_HC_FireFang:
	anim_3gfx BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_FIRE, BATTLE_ANIM_GFX_HIT
	anim_obj BATTLE_ANIM_OBJ_BITE_RED, 136, 56, $98
	anim_obj BATTLE_ANIM_OBJ_BITE_RED, 136, 56, $18
	anim_wait 8
	anim_sound 0, 1, SFX_BITE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_RED, 136, 56, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $2
	anim_wait 6
	anim_sound 0, 1, SFX_EMBER
	anim_obj BATTLE_ANIM_OBJ_FIRE_BLAST, 136, 48, $1
	anim_obj BATTLE_ANIM_OBJ_FIRE_BLAST, 136, 48, $4
	anim_obj BATTLE_ANIM_OBJ_FIRE_BLAST, 136, 48, $5
	anim_wait 8
	anim_call BattleAnimSub_Fire
	anim_wait 16
	anim_ret

BattleAnim_HC_ThunderFang:
	anim_3gfx BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_LIGHTNING, BATTLE_ANIM_GFX_HIT
	anim_obj BATTLE_ANIM_OBJ_BITE_YELLOW, 136, 56, $98
	anim_obj BATTLE_ANIM_OBJ_BITE_YELLOW, 136, 56, $18
	anim_wait 8
	anim_sound 0, 1, SFX_BITE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_YELLOW, 136, 56, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $4
	anim_wait 6
	anim_sound 0, 1, SFX_THUNDERSHOCK
	anim_obj BATTLE_ANIM_OBJ_SPARKS_CIRCLE_BIG, 136, 56, $0
	anim_wait 48
	anim_ret

BattleAnim_HC_IceFang:
	anim_3gfx BATTLE_ANIM_GFX_CUT, BATTLE_ANIM_GFX_ICE, BATTLE_ANIM_GFX_HIT
	anim_obj BATTLE_ANIM_OBJ_BITE_BLUE, 136, 56, $98
	anim_obj BATTLE_ANIM_OBJ_BITE_BLUE, 136, 56, $18
	anim_wait 8
	anim_sound 0, 1, SFX_BITE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_BLUE, 136, 56, $0
	anim_wait 6
	anim_sound 0, 1, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE, 128, 42, $0
	anim_wait 5
	anim_sound 0, 1, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE, 144, 70, $0
	anim_wait 5
	anim_sound 0, 1, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE, 120, 56, $0
	anim_wait 5
	anim_sound 0, 1, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE, 152, 56, $0
	anim_wait 40
	anim_ret

; ---------------------------------------------------------------- tackles and headbutts

BattleAnim_HC_WildCharge:
	anim_3gfx BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_LIGHTNING, BATTLE_ANIM_GFX_EXPLOSION
	anim_call BattleAnim_TargetObj_1Row
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $6
	anim_bgeffect BATTLE_BG_EFFECT_TACKLE, $0, BG_EFFECT_USER, $0
	anim_wait 3
	anim_sound 0, 1, SFX_TACKLE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_YELLOW, 128, 56, $0
	anim_obj BATTLE_ANIM_OBJ_SPARKS_CIRCLE, 128, 56, $0
	anim_wait 14
	anim_bgeffect BATTLE_BG_EFFECT_TACKLE, $0, BG_EFFECT_USER, $0
	anim_wait 3
	anim_sound 0, 1, SFX_THUNDERSHOCK
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $4
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_YELLOW, 144, 48, $0
	anim_obj BATTLE_ANIM_OBJ_SPARKS_CIRCLE_BIG, 144, 48, $0
	anim_wait 6
	anim_call BattleAnim_ShowMon_0
	anim_wait 24
	anim_ret

BattleAnim_HC_IronHead:
	anim_3gfx BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_CHARGE, BATTLE_ANIM_GFX_SHINE
	anim_sound 0, 0, SFX_SHINE
	anim_bgeffect BATTLE_BG_EFFECT_FADE_MON_TO_BLACK, $0, BG_EFFECT_USER, $40
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_HARDEN, 48, 84, $0
	anim_wait 28
	anim_incbgeffect BATTLE_BG_EFFECT_FADE_MON_TO_BLACK
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $14, $2, $0
	anim_wait 12
	anim_call BattleAnim_TargetObj_1Row
	anim_bgeffect BATTLE_BG_EFFECT_TACKLE, $0, BG_EFFECT_USER, $0
	anim_wait 4
	anim_sound 0, 1, SFX_HEADBUTT
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $2
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX, 136, 56, $0
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 128, 44, $0
	anim_wait 8
	anim_call BattleAnim_ShowMon_0
	anim_wait 16
	anim_ret

BattleAnim_HC_ZenHeadbutt:
	anim_3gfx BATTLE_ANIM_GFX_PSYCHIC, BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_SHINE
	anim_bgeffect BATTLE_BG_EFFECT_ALTERNATE_HUES, $0, $2, $0
	anim_sound 6, 2, SFX_PSYCHIC
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $2
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $2
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $2
	anim_wait 24
	anim_call BattleAnim_TargetObj_1Row
	anim_bgeffect BATTLE_BG_EFFECT_TACKLE, $0, BG_EFFECT_USER, $0
	anim_wait 4
	anim_sound 0, 1, SFX_HEADBUTT
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_BLUE, 136, 56, $0
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 144, 40, $0
	anim_wait 8
	anim_call BattleAnim_ShowMon_0
	anim_wait 16
	anim_ret

BattleAnim_HC_FlareBlitz:
	anim_2gfx BATTLE_ANIM_GFX_FIRE, BATTLE_ANIM_GFX_HIT
.loop
	anim_sound 0, 0, SFX_EMBER
	anim_obj BATTLE_ANIM_OBJ_FLAME_WHEEL, 48, 96, $0
	anim_wait 5
	anim_loop 6, .loop
	anim_call BattleAnim_TargetObj_1Row
	anim_bgeffect BATTLE_BG_EFFECT_TACKLE, $0, BG_EFFECT_USER, $0
	anim_wait 4
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $4
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $20, $3, $0
	anim_sound 0, 1, SFX_EMBER
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_RED, 136, 52, $0
	anim_obj BATTLE_ANIM_OBJ_FIRE_BLAST, 136, 48, $1
	anim_obj BATTLE_ANIM_OBJ_FIRE_BLAST, 136, 48, $4
	anim_obj BATTLE_ANIM_OBJ_FIRE_BLAST, 136, 48, $5
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_SHOW_MON, $0, BG_EFFECT_TARGET, $0
	anim_wait 4
	anim_incobj 9
	anim_call BattleAnimSub_Fire
	anim_wait 16
	anim_ret

BattleAnim_HC_PlayRough:
	anim_2gfx BATTLE_ANIM_GFX_OBJECTS, BATTLE_ANIM_GFX_HIT
	anim_sound 0, 1, SFX_SWEET_KISS
	anim_obj BATTLE_ANIM_OBJ_HEART, 120, 40, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_HEART, 128, 40, $0
	anim_wait 24
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $3, $0
	anim_sound 0, 1, SFX_TACKLE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_RED, 128, 56, $0
	anim_wait 5
	anim_sound 0, 1, SFX_DOUBLE_KICK
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_RED, 144, 48, $0
	anim_wait 5
	anim_sound 0, 1, SFX_TACKLE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_RED, 136, 64, $0
	anim_wait 5
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_RED, 136, 52, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_BraveBird:
	anim_3gfx BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_SHINE
	anim_call BattleAnim_TargetObj_1Row
	anim_bgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT, $0, BG_EFFECT_USER, $40
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $2, $0
.loop
	anim_sound 0, 0, SFX_WING_ATTACK
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 44, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 36, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 52, 108, $8
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 60, 108, $6
	anim_wait 2
	anim_loop 2, .loop
	anim_incbgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT
	anim_bgeffect BATTLE_BG_EFFECT_TACKLE, $0, BG_EFFECT_USER, $0
	anim_wait 4
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $4, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_sound 0, 1, SFX_MEGA_KICK
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX, 136, 56, $0
	anim_wait 6
	anim_sound 0, 1, SFX_TACKLE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 128, 48, $0
	anim_wait 6
	anim_sound 0, 1, SFX_TACKLE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 144, 64, $0
	anim_wait 6
	anim_call BattleAnim_ShowMon_0
	anim_bgeffect BATTLE_BG_EFFECT_WOBBLE_MON, $0, BG_EFFECT_USER, $0
	anim_wait 28
	anim_incbgeffect BATTLE_BG_EFFECT_WOBBLE_MON
	anim_wait 8
	anim_ret

BattleAnim_HC_AquaTail:
	anim_2gfx BATTLE_ANIM_GFX_WATER, BATTLE_ANIM_GFX_HIT
	anim_call BattleAnim_TargetObj_2Row
	anim_bgeffect BATTLE_BG_EFFECT_BODY_SLAM, $0, BG_EFFECT_USER, $0
	anim_wait 16
	anim_call BattleAnim_ShowMon_0
	anim_sound 0, 1, SFX_SURF
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_BLUE, 136, 56, $0
	anim_wait 3
	anim_sound 0, 1, SFX_LICK
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_BLUE, 136, 48, $0
	anim_wait 3
	anim_sound 0, 1, SFX_LICK
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_BLUE, 136, 40, $0
	anim_bgeffect BATTLE_BG_EFFECT_START_WATER, $0, BG_EFFECT_TARGET, $0
	anim_wait 4
	anim_bgeffect BATTLE_BG_EFFECT_WATER, $1c, $0, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_WATER, $8, $0, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_WATER, $30, $0, $0
	anim_wait 24
	anim_bgeffect BATTLE_BG_EFFECT_END_WATER, $0, $0, $0
	anim_wait 8
	anim_ret

BattleAnim_HC_AquaJet:
	anim_2gfx BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_HIDE_MON, $0, BG_EFFECT_USER, $0
	anim_sound 0, 0, SFX_WATER_GUN
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 24, 88, $2
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 32, 88, $1
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 40, 88, $0
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 48, 88, $80
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 56, 88, $81
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 64, 88, $82
	anim_wait 12
	anim_sound 0, 1, SFX_SURF
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_BLUE, 136, 56, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_BLUE, 128, 44, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_BLUE, 144, 66, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_SHOW_MON, $0, BG_EFFECT_USER, $0
	anim_wait 16
	anim_ret

; ---------------------------------------------------------------- punches, chops, smashing

BattleAnim_HC_DrainPunch:
	anim_3gfx BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_CHARGE, BATTLE_ANIM_GFX_EXPLOSION
	anim_sound 0, 1, SFX_COMET_PUNCH
	anim_obj BATTLE_ANIM_OBJ_PUNCH_SHAKE, 136, 56, $43
	anim_wait 16
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_GREEN, 136, 56, $0
	anim_wait 12
	anim_obj BATTLE_ANIM_OBJ_ABSORB_CENTER, 44, 88, $0
.loop
	anim_sound 6, 3, SFX_WATER_GUN
	anim_obj BATTLE_ANIM_OBJ_ABSORB, 128, 48, $2
	anim_wait 5
	anim_sound 6, 3, SFX_WATER_GUN
	anim_obj BATTLE_ANIM_OBJ_ABSORB, 136, 64, $3
	anim_wait 5
	anim_sound 6, 3, SFX_WATER_GUN
	anim_obj BATTLE_ANIM_OBJ_ABSORB, 136, 32, $4
	anim_wait 5
	anim_loop 3, .loop
	anim_wait 24
	anim_ret

BattleAnim_HC_BulletPunch:
	anim_3gfx BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_SHINE
	anim_bgeffect BATTLE_BG_EFFECT_HIDE_MON, $0, BG_EFFECT_USER, $0
	anim_sound 0, 0, SFX_MENU
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 24, 88, $2
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 40, 88, $0
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 56, 88, $81
	anim_wait 10
	anim_sound 0, 1, SFX_COMET_PUNCH
	anim_obj BATTLE_ANIM_OBJ_PUNCH, 128, 48, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 128, 48, $0
	anim_wait 4
	anim_sound 0, 1, SFX_COMET_PUNCH
	anim_obj BATTLE_ANIM_OBJ_PUNCH, 144, 60, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 144, 60, $0
	anim_wait 4
	anim_sound 0, 1, SFX_COMET_PUNCH
	anim_obj BATTLE_ANIM_OBJ_PUNCH, 136, 54, $0
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 136, 54, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_SHOW_MON, $0, BG_EFFECT_USER, $0
	anim_wait 16
	anim_ret

BattleAnim_HC_BrickBreak:
	anim_2gfx BATTLE_ANIM_GFX_ROCKS, BATTLE_ANIM_GFX_HIT
	anim_sound 0, 1, SFX_KARATE_CHOP
	anim_obj BATTLE_ANIM_OBJ_PALM, 136, 40, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_Y, $10, $1, $20
	anim_sound 0, 1, SFX_KARATE_CHOP
	anim_obj BATTLE_ANIM_OBJ_PALM, 136, 56, $0
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX, 136, 56, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $28
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $5c
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $10
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $e8
	anim_sound 0, 1, SFX_SPARK
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $9c
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $d0
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $1c
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $50
	anim_wait 36
	anim_ret

BattleAnim_HC_FocusBlast:
	anim_3gfx BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_EXPLOSION
	anim_call BattleAnim_TargetObj_1Row
	anim_bgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT, $0, BG_EFFECT_USER, $40
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $2, $0
.loop
	anim_sound 0, 0, SFX_SWORDS_DANCE
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 44, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 36, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 52, 108, $8
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_FOCUS, 60, 108, $6
	anim_wait 2
	anim_loop 3, .loop
	anim_incbgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT
	anim_call BattleAnim_ShowMon_1
	anim_sound 0, 1, SFX_COMET_PUNCH
	anim_obj BATTLE_ANIM_OBJ_PUNCH_SHAKE, 136, 56, $43
	anim_wait 16
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $3, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $8, $12
	anim_call BattleAnimSub_Explosion2
	anim_wait 24
	anim_ret

BattleAnim_HC_StoneEdge:
	anim_2gfx BATTLE_ANIM_GFX_ROCKS, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_Y, $20, $1, $20
	anim_sound 0, 1, SFX_STRENGTH
	anim_obj BATTLE_ANIM_OBJ_BIG_ROCK, 120, 68, $30
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_SMALL_ROCK, 136, 68, $30
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_BIG_ROCK, 144, 64, $40
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_SMALL_ROCK, 128, 64, $40
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_SMALL_ROCK, 152, 68, $30
	anim_wait 24
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX, 136, 56, $0
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $28
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $5c
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $e8
	anim_wait 32
	anim_ret

BattleAnim_HC_WoodHammer:
	anim_2gfx BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_ROCKS
	anim_call BattleAnim_TargetObj_2Row
	anim_bgeffect BATTLE_BG_EFFECT_BODY_SLAM, $0, BG_EFFECT_USER, $0
	anim_wait 16
	anim_call BattleAnim_ShowMon_0
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_Y, $18, $1, $20
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_GREEN, 136, 24, $0
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_GREEN, 136, 32, $0
	anim_wait 3
	anim_sound 0, 1, SFX_STRENGTH
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_GREEN, 136, 40, $0
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_GREEN, 136, 52, $0
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $28
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $5c
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $e8
	anim_wait 6
	anim_sound 0, 1, SFX_SPARK
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $9c
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $d0
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 64, $1c
	anim_wait 32
	anim_ret

; ---------------------------------------------------------------- beams, balls and waves

BattleAnim_HC_AuraSphere:
	anim_3gfx BATTLE_ANIM_GFX_EGG, BATTLE_ANIM_GFX_SMOKE, BATTLE_ANIM_GFX_SPEED
	anim_sound 6, 2, SFX_SLUDGE_BOMB
	anim_obj BATTLE_ANIM_OBJ_SHADOW_BALL, 64, 92, $2
	anim_wait 10
	anim_sound 6, 2, SFX_SLUDGE_BOMB
	anim_obj BATTLE_ANIM_OBJ_SHADOW_BALL, 64, 92, $2
	anim_wait 24
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $4
	anim_obj BATTLE_ANIM_OBJ_BALL_POOF, 132, 56, $10
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_BALL_POOF, 136, 64, $10
	anim_wait 24
	anim_ret

BattleAnim_HC_EnergyBall:
	anim_3gfx BATTLE_ANIM_GFX_CHARGE, BATTLE_ANIM_GFX_EGG, BATTLE_ANIM_GFX_SMOKE
	anim_obj BATTLE_ANIM_OBJ_ABSORB_CENTER, 44, 88, $0
	anim_sound 6, 3, SFX_GIGA_DRAIN
	anim_obj BATTLE_ANIM_OBJ_SOLAR_BEAM_CHARGE, 44, 88, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_SOLAR_BEAM_CHARGE, 44, 88, $8
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_SOLAR_BEAM_CHARGE, 44, 88, $10
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_SOLAR_BEAM_CHARGE, 44, 88, $18
	anim_wait 28
	anim_sound 6, 2, SFX_SLUDGE_BOMB
	anim_obj BATTLE_ANIM_OBJ_SHADOW_BALL_GREEN, 64, 84, $2
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_SHADOW_BALL_GREEN, 64, 92, $2
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_SHADOW_BALL_GREEN, 64, 100, $2
	anim_wait 32
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $2
	anim_obj BATTLE_ANIM_OBJ_BALL_POOF, 132, 56, $10
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_BALL_POOF, 136, 64, $10
	anim_wait 24
	anim_ret

BattleAnim_HC_DragonPulse:
	anim_3gfx BATTLE_ANIM_GFX_PSYCHIC, BATTLE_ANIM_GFX_EGG, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $2, $0
.loop
	anim_sound 6, 2, SFX_PSYBEAM
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $4
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_SHADOW_BALL, 64, 92, $2
	anim_wait 6
	anim_loop 4, .loop
	anim_wait 24
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $20, $3, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_BLUE, 136, 56, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_BLUE, 124, 44, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_BLUE, 148, 66, $0
	anim_wait 36
	anim_ret

BattleAnim_HC_DarkPulse:
	anim_3gfx BATTLE_ANIM_GFX_PSYCHIC, BATTLE_ANIM_GFX_EGG, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_BLACK_HUES, $0, $8, $0
	anim_wait 10
.loop
	anim_sound 6, 2, SFX_PSYBEAM
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $3
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_SHADOW_BALL, 64, 92, $2
	anim_wait 6
	anim_loop 4, .loop
	anim_wait 24
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $20, $3, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX, 136, 56, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 124, 44, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 148, 66, $0
	anim_wait 36
	anim_ret

BattleAnim_HC_FlashCannon:
	anim_3gfx BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_BEAM, BATTLE_ANIM_GFX_HIT
	anim_sound 0, 0, SFX_SHINE
.charge
	anim_obj BATTLE_ANIM_OBJ_SHINY, 48, 96, $0
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_SHINY, 48, 96, $10
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_SHINY, 48, 96, $20
	anim_wait 3
	anim_loop 3, .charge
	anim_bgeffect BATTLE_BG_EFFECT_WHITE_HUES, $0, $8, $0
	anim_wait 16
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $20, $3, $0
	anim_call BattleAnimSub_Beam
	anim_wait 12
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $6, $8
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $0
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $10
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $20
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $30
	anim_wait 40
	anim_ret

BattleAnim_HC_PowerGem:
	anim_3gfx BATTLE_ANIM_GFX_CHARGE, BATTLE_ANIM_GFX_OBJECTS, BATTLE_ANIM_GFX_HIT
	anim_sound 0, 0, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_HIDDEN_POWER, 44, 88, $0
	anim_obj BATTLE_ANIM_OBJ_HIDDEN_POWER, 44, 88, $10
	anim_obj BATTLE_ANIM_OBJ_HIDDEN_POWER, 44, 88, $20
	anim_obj BATTLE_ANIM_OBJ_HIDDEN_POWER, 44, 88, $30
	anim_wait 40
	anim_sound 6, 2, SFX_METRONOME
	anim_obj BATTLE_ANIM_OBJ_SWIFT, 64, 88, $4
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_SWIFT, 64, 72, $4
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_SWIFT, 64, 104, $4
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_SWIFT, 64, 80, $4
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_SWIFT, 64, 96, $4
	anim_wait 20
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $4
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_RED, 136, 56, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_Moonblast:
	anim_3gfx BATTLE_ANIM_GFX_SHINE, BATTLE_ANIM_GFX_EXPLOSION, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_BLACK_HUES, $0, $8, $0
	anim_sound 0, 0, SFX_MOONLIGHT
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 24, 64, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 56, 104, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 40, 84, $0
	anim_wait 24
	anim_sound 0, 1, SFX_MOONLIGHT
	anim_obj BATTLE_ANIM_OBJ_MOONLIGHT, 88, 8, $0
	anim_obj BATTLE_ANIM_OBJ_MOONLIGHT, 104, 24, $0
	anim_obj BATTLE_ANIM_OBJ_MOONLIGHT, 120, 40, $0
	anim_obj BATTLE_ANIM_OBJ_MOONLIGHT, 136, 56, $0
	anim_wait 40
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $3, $0
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $8, $10
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_RED, 136, 52, $0
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 120, 40, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 152, 72, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 152, 40, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 120, 72, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_DazzleGleam:
	anim_3gfx BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_SHINE, BATTLE_ANIM_GFX_HIT
	anim_sound 0, 1, SFX_FLASH
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $6, $20
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $0
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $8
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $10
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $18
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $20
	anim_wait 3
	anim_obj BATTLE_ANIM_OBJ_FLASH, 136, 56, $28
	anim_wait 3
	anim_sound 0, 1, SFX_TWINKLE
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 120, 40, $0
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 152, 72, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 152, 40, $0
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 120, 72, $0
	anim_wait 4
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_YELLOW, 136, 56, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_FairyWind:
	anim_3gfx BATTLE_ANIM_GFX_WIND, BATTLE_ANIM_GFX_FLOWER, BATTLE_ANIM_GFX_SHINE
.loop
	anim_sound 0, 1, SFX_RAZOR_WIND
	anim_obj BATTLE_ANIM_OBJ_GUST, 136, 72, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_FLOWER, 64, 80, $2
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 128, 48, $0
	anim_obj BATTLE_ANIM_OBJ_FLOWER, 64, 96, $2
	anim_wait 5
	anim_loop 4, .loop
	anim_wait 32
	anim_ret

BattleAnim_HC_Hurricane:
	anim_3gfx BATTLE_ANIM_GFX_WIND, BATTLE_ANIM_GFX_WHIP, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $60, $2, $0
.loop
	anim_sound 0, 1, SFX_RAZOR_WIND
	anim_obj BATTLE_ANIM_OBJ_GUST, 136, 72, $0
	anim_obj BATTLE_ANIM_OBJ_GUST, 112, 60, $0
	anim_obj BATTLE_ANIM_OBJ_RAZOR_WIND1, 120, 40, $83
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GUST, 152, 56, $0
	anim_obj BATTLE_ANIM_OBJ_GUST, 128, 44, $0
	anim_wait 4
	anim_sound 0, 1, SFX_WHIRLWIND
	anim_obj BATTLE_ANIM_OBJ_GUST, 144, 84, $0
	anim_obj BATTLE_ANIM_OBJ_GUST, 120, 76, $0
	anim_obj BATTLE_ANIM_OBJ_RAZOR_WIND1, 120, 64, $83
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_GUST, 136, 52, $0
	anim_obj BATTLE_ANIM_OBJ_GUST, 156, 72, $0
	anim_wait 4
	anim_loop 5, .loop
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX, 136, 56, $0
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 144, 64, $18
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 128, 32, $18
	anim_wait 24
	anim_ret

BattleAnim_HC_BugBuzz:
	anim_2gfx BATTLE_ANIM_GFX_NOISE, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_VIBRATE_MON, $0, BG_EFFECT_TARGET, $0
.loop
	anim_sound 6, 2, SFX_SUPERSONIC
	anim_call BattleAnimSub_Sound
	anim_wait 8
	anim_loop 5, .loop
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_GREEN, 136, 56, $0
	anim_wait 8
	anim_ret

; ---------------------------------------------------------------- earth, ice, poison and shadow

BattleAnim_HC_EarthPower:
	anim_3gfx BATTLE_ANIM_GFX_ROCKS, BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_EXPLOSION
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $8, $30
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_Y, $30, $2, $20
	anim_sound 0, 1, SFX_STRENGTH
	anim_wait 16
.loop
	anim_sound 0, 1, SFX_SPARK
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 120, 76, $28
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 152, 76, $5c
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 76, $10
	anim_obj BATTLE_ANIM_OBJ_ROCK_SMASH, 136, 76, $e8
	anim_wait 5
	anim_loop 3, .loop
	anim_sound 0, 1, SFX_EGG_BOMB
	anim_obj BATTLE_ANIM_OBJ_EXPLOSION1, 136, 60, $0
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_YELLOW, 136, 52, $0
	anim_wait 36
	anim_ret

BattleAnim_HC_IceShard:
	anim_2gfx BATTLE_ANIM_GFX_ICE, BATTLE_ANIM_GFX_HIT
	anim_sound 6, 2, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE_BEAM, 64, 92, $4
	anim_wait 5
	anim_sound 6, 2, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE_BEAM, 64, 84, $4
	anim_wait 5
	anim_sound 6, 2, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE_BEAM, 64, 100, $4
	anim_wait 16
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_HIT_SMALL_YFIX, 136, 56, $0
	anim_obj BATTLE_ANIM_OBJ_ICE, 128, 42, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_HIT_SMALL_YFIX, 144, 64, $0
	anim_obj BATTLE_ANIM_OBJ_ICE, 144, 70, $0
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_HIT_SMALL_YFIX, 128, 64, $0
	anim_obj BATTLE_ANIM_OBJ_ICE, 120, 56, $0
	anim_wait 32
	anim_ret

BattleAnim_HC_GunkShot:
	anim_3gfx BATTLE_ANIM_GFX_EGG, BATTLE_ANIM_GFX_POISON, BATTLE_ANIM_GFX_HIT
	anim_bgeffect BATTLE_BG_EFFECT_BLACK_HUES, $0, $8, $0
	anim_sound 6, 2, SFX_SLUDGE_BOMB
	anim_obj BATTLE_ANIM_OBJ_SLUDGE_BOMB, 64, 92, $10
	anim_wait 8
	anim_sound 6, 2, SFX_SLUDGE_BOMB
	anim_obj BATTLE_ANIM_OBJ_SLUDGE_BOMB, 64, 84, $10
	anim_wait 8
	anim_sound 6, 2, SFX_SLUDGE_BOMB
	anim_obj BATTLE_ANIM_OBJ_SLUDGE_BOMB, 64, 100, $10
	anim_wait 24
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $20, $2, $0
	anim_sound 0, 1, SFX_TOXIC
	anim_obj BATTLE_ANIM_OBJ_SLUDGE, 132, 72, $0
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_GREEN, 136, 52, $0
	anim_wait 8
	anim_sound 0, 1, SFX_TOXIC
	anim_obj BATTLE_ANIM_OBJ_SLUDGE, 116, 72, $0
	anim_wait 8
	anim_sound 0, 1, SFX_TOXIC
	anim_obj BATTLE_ANIM_OBJ_SLUDGE, 148, 72, $0
	anim_wait 40
	anim_ret

BattleAnim_HC_PoisonJab:
	anim_3gfx BATTLE_ANIM_GFX_HORN, BATTLE_ANIM_GFX_POISON, BATTLE_ANIM_GFX_HIT
	anim_obj BATTLE_ANIM_OBJ_NEEDLE, 52, 88, $18
	anim_wait 14
	anim_sound 0, 1, SFX_POISON_STING
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_GREEN, 128, 52, $0
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_NEEDLE, 52, 88, $28
	anim_wait 14
	anim_sound 0, 1, SFX_POISON_STING
	anim_obj BATTLE_ANIM_OBJ_HIT_BIG_YFIX_GREEN, 144, 60, $0
	anim_sound 0, 1, SFX_TOXIC
	anim_obj BATTLE_ANIM_OBJ_SLUDGE, 132, 72, $0
	anim_wait 10
	anim_obj BATTLE_ANIM_OBJ_SLUDGE, 148, 72, $0
	anim_wait 36
	anim_ret

BattleAnim_HC_ShadowSneak:
	anim_3gfx BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_HAZE, BATTLE_ANIM_GFX_SPEED
	anim_bgeffect BATTLE_BG_EFFECT_BLACK_HUES, $0, $8, $0
	anim_bgeffect BATTLE_BG_EFFECT_HIDE_MON, $0, BG_EFFECT_USER, $0
	anim_sound 0, 0, SFX_NIGHTMARE
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 24, 88, $2
	anim_obj BATTLE_ANIM_OBJ_SPEED_LINE, 40, 88, $0
	anim_wait 20
	anim_sound 0, 1, SFX_SCRATCH
	anim_obj BATTLE_ANIM_OBJ_SMOG, 136, 16, $0
	anim_obj BATTLE_ANIM_OBJ_PUNCH, 136, 56, $0
	anim_wait 6
	anim_sound 0, 1, SFX_TACKLE
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 136, 56, $0
	anim_wait 8
	anim_bgeffect BATTLE_BG_EFFECT_SHOW_MON, $0, BG_EFFECT_USER, $0
	anim_wait 24
	anim_ret

BattleAnim_HC_DrainKiss:
	anim_3gfx BATTLE_ANIM_GFX_OBJECTS, BATTLE_ANIM_GFX_CHARGE, BATTLE_ANIM_GFX_HIT
	anim_sound 0, 1, SFX_SWEET_KISS
	anim_obj BATTLE_ANIM_OBJ_HEART, 136, 56, $0
	anim_wait 8
	anim_sound 0, 1, SFX_SWEET_KISS_2
	anim_obj BATTLE_ANIM_OBJ_HEART, 128, 40, $0
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_HEART, 144, 64, $0
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX_RED, 136, 52, $0
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_ABSORB_CENTER, 44, 88, $0
.loop
	anim_sound 6, 3, SFX_GIGA_DRAIN
	anim_obj BATTLE_ANIM_OBJ_ABSORB, 128, 48, $2
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_ABSORB, 136, 64, $3
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_ABSORB, 136, 32, $4
	anim_wait 5
	anim_loop 3, .loop
	anim_wait 24
	anim_ret
