SECTION "Scratch", SRAM

sScratch:: ds $60 tiles


SECTION "SRAM Bank 0", SRAM

sPartyMail::
; sPartyMon1Mail - sPartyMon6Mail
for n, 1, PARTY_LENGTH + 1
sPartyMon{d:n}Mail:: mailmsg sPartyMon{d:n}Mail
endr

sPartyMailBackup::
; sPartyMon1MailBackup - sPartyMon6MailBackup
for n, 1, PARTY_LENGTH + 1
sPartyMon{d:n}MailBackup:: mailmsg sPartyMon{d:n}MailBackup
endr

sMailboxCount:: db
sMailboxes::
; sMailbox1 - sMailbox10
for n, 1, MAILBOX_CAPACITY + 1
sMailbox{d:n}:: mailmsg sMailbox{d:n}
endr

sMailboxCountBackup:: db
sMailboxesBackup::
; sMailbox1Backup - sMailbox10Backup
for n, 1, MAILBOX_CAPACITY + 1
sMailbox{d:n}Backup:: mailmsg sMailbox{d:n}Backup
endr

sMysteryGiftData::
sMysteryGiftItem:: db
sMysteryGiftUnlocked:: db
sBackupMysteryGiftItem:: db
sMysteryGiftTimer:: dw
	ds 1
sMysteryGiftTrainerHouseFlag:: db
sMysteryGiftPartnerName:: ds NAME_LENGTH
sMysteryGiftTrainer:: ds wMysteryGiftTrainerEnd - wMysteryGiftTrainer
sBackupMysteryGiftItemEnd::

	ds $30

sRTCStatusFlags:: db
	ds 7
sLuckyNumberDay:: db
sLuckyIDNumber::  dw


SECTION "Backup Save", SRAM

sBackupOptions:: ds wOptionsEnd - wOptions

sBackupCheckValue1:: db ; loaded with SAVE_CHECK_VALUE_1, used to check save corruption

sBackupGameData::
sBackupPlayerData::  ds wPlayerDataEnd - wPlayerData
sBackupCurMapData::  ds wCurMapDataEnd - wCurMapData
sBackupPokemonData:: ds wPokemonDataEnd - wPokemonData
sBackupGameDataEnd::

	ds $18a

sBackupChecksum:: dw

sBackupCheckValue2:: db ; loaded with SAVE_CHECK_VALUE_2, used to check save corruption

sStackTop:: dw

if DEF(_DEBUG)
sRTCHaltCheckValue:: dw
sSkipBattle:: db
sDebugTimeCyclesSinceLastCall:: db
sOpenedInvalidSRAM:: db
sIsBugMon:: db
endc


SECTION "Save", SRAM

sOptions:: ds wOptionsEnd - wOptions

sCheckValue1:: db ; loaded with SAVE_CHECK_VALUE_1, used to check save corruption

sGameData::
sPlayerData::  ds wPlayerDataEnd - wPlayerData
sCurMapData::  ds wCurMapDataEnd - wCurMapData
sPokemonData:: ds wPokemonDataEnd - wPokemonData
sGameDataEnd::

	ds $18a

sChecksum:: dw

sCheckValue2:: db ; loaded with SAVE_CHECK_VALUE_2, used to check save corruption


SECTION "Box Metadata", SRAM

; The boxes as they are being played with, then as the save file has them.
; See engine/pc/storage.asm.
MACRO box_metadata
\1Entries:: ds MONS_PER_BOX
\1Banks::   flag_array MONS_PER_BOX
\1Name::    ds BOX_NAME_LENGTH
\1Theme::   db
ENDM

; sBoxMeta1 - sBoxMeta14
for n, 1, NUM_BOXES + 1
sBoxMeta{d:n}:: box_metadata sBoxMeta{d:n}
endr
; sSavedBoxMeta1 - sSavedBoxMeta14
for n, 1, NUM_BOXES + 1
sSavedBoxMeta{d:n}:: box_metadata sSavedBoxMeta{d:n}
endr

	assert sBoxMeta2 - sBoxMeta1 == BOXMETA_LENGTH
	assert sSavedBoxMeta1 - sBoxMeta1 == NUM_BOXES * BOXMETA_LENGTH


SECTION "Link Battle Data", SRAM

sLinkBattleStats::
sLinkBattleWins::   dw
sLinkBattleLosses:: dw
sLinkBattleDraws::  dw

sLinkBattleRecord::
; sLinkBattleRecord1 - sLinkBattleRecord5
for n, 1, NUM_LINK_BATTLE_RECORDS + 1
sLinkBattleRecord{d:n}:: link_battle_record sLinkBattleRecord{d:n}
endr
sLinkBattleStatsEnd::


SECTION "SRAM Hall of Fame", SRAM

sHallOfFame::
; sHallOfFame1 - sHallOfFame30
for n, 1, NUM_HOF_TEAMS + 1
sHallOfFame{d:n}:: hall_of_fame sHallOfFame{d:n}
endr
sHallOfFameEnd::


SECTION "SRAM Crystal Data", SRAM

sGSBallFlag:: db

sCrystalData:: ds wCrystalDataEnd - wCrystalData

sGSBallFlagBackup:: db


SECTION "SRAM Battle Tower", SRAM

; Battle Tower data must be in SRAM because you can save and leave between battles
sBattleTowerChallengeState::
; 0: normal
; 2: battle tower
	db

sBTChoiceOfLevelGroup:: db
; Battle Tower trainers are saved here, so nobody appears more than once
sBTTrainers:: ds BATTLETOWER_STREAK_LENGTH

sBTMonOfTrainers::
; team of previous trainer
; sBTMonPrevTrainer1 - sBTMonPrevTrainer3
for n, 1, BATTLETOWER_PARTY_LENGTH + 1
sBTMonPrevTrainer{d:n}:: db
endr
; team of preprevious trainer
; sBTMonPrevPrevTrainer1 - sBTMonPrevPrevTrainer3
for n, 1, BATTLETOWER_PARTY_LENGTH + 1
sBTMonPrevPrevTrainer{d:n}:: db
endr


; Boxed Pokemon live in two databases, one per SRAM bank.  An entry is a
; box_struct, the species list byte (which marks eggs), the nickname and the OT.
SECTION "Box Entries 1", SRAM

sDBMons1:: ds MONDB_ENTRIES * DBMON_LENGTH

SECTION "Box Entries 2", SRAM

sDBMons2:: ds MONDB_ENTRIES * DBMON_LENGTH


SECTION "SRAM Mobile 1", SRAM

sCrystalDataJP::
; location of sCrystalData in the japanese version, relocated in international releases
	ds $7

sEZChatMessages::
sEZChatBattleMessages::




s4_a60b:: db
s4_a60c:: dw

sCrystalFlags:: ds 2

	ds $1f0


	ds $7fd



SECTION "SRAM Mobile 2", SRAM

sGSBallFlagJP:: db ; unused

sTrainerRankings::
sTrainerRankingsEnd::

sGSBallFlagBackupJP:: db ; unused


	ds $6fa


sOfferMon::        party_struct sOfferMon
sOfferMonMail::    mailmsg_jp sOfferMonMail

s5_a89a:: dw


	ds $3


	ds $2


	ds $1



	ds $1


	ds $4


s5_aa8c:: db

	ds $1


	ds $100


	ds $1e

s5_b1d3::

	ds $120


	ds $1

s5_b2fa:: db

	ds $b49


	ds $1b8



SECTION "SRAM Mobile 4", SRAM

sMobileStadiumFlag:: db

	ds $7fe


ENDSECTION
