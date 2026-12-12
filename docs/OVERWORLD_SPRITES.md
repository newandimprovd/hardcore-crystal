# Overworld sprites of trainers and NPCs

Every trainer and townsperson in the generated areas uses one of these figures (Chris and Kris have their own sheets). Each is a 16 by 16 picture in three views, front, back and left (the engine mirrors left for right). Colours are 1 skin or light, 2 cloth, 3 dark; the real colours come from the palette slot of the object, so the same figure looks different in every area.

## How to hand over a picture

Put the pictures in `tools/hardcore/art/ow_imports/` named after the slug: `<slug>.png` (front), `<slug>_back.png`, `<slug>_left.png`, or one `<slug>_sheet.png` with three or four equal panels side by side in the order front, back, left, right (the right one is ignored). Any size, transparent or plain white background. The importer shrinks the figure to fit 14 by 16, feet on the bottom line, classifies each pixel as dark (outline, hair, shoes), skin or light, or cloth, and makes every edge pixel dark. Flat colours with a clear dark outline, a skin tone that is clearly peach and one clothing colour convert best. A view you do not send keeps the generated drawing. `python3 tools/hardcore/art/owimport.py preview SLUG` shows before and after.

| slug | uses on the maps | what it should look like |
|---|---|---|
| cop | 49 | hat cap; with badge, belt |
| cop_chief | 1 | hat cap; with badge, belt |
| priest | 27 | hat zuc; torso robe; legs robe; with collar, buttons, hem |
| bishop | 0 | bald; hat mitre; torso robe; legs robe; with staff, cross, hem |
| monsignor | 1 | bald; hat mitre; torso robe; legs robe; with chain, cross, hem |
| suit | 48 | hat bowler; torso coat; with tie, monocle |
| suit_f | 16 | hair bun; torso dress; legs robe; with glasses |
| hoodie | 15 | hat hood; with bag |
| nun | 51 | hat wimple; torso habit; legs robe; with cross, hem |
| punk | 17 | hair mohawk; with spikes |
| beggar | 66 | hat hood; with bag |
| choir | 33 | torso robe; legs robe; with sash |
| thug | 15 | hat bandana; with chain |
| hippie_m | 34 | hair long; hat crown; torso bare; legs shorts; with beard |
| hippie_f | 20 | hair long; hat crown; torso dress; legs robe |
| elder_m | 69 | bald; torso robe; legs robe; with whisker_hair, staff |
| elder_f | 54 | hair bun; torso dress; legs robe; with glasses |
| shaman | 36 | hair long; hat antlers; torso bare; legs shorts; with staff, sash |
| forager | 24 | hair bushy; torso bare; legs shorts; with bag |
| fisher | 26 | hat sunhat; with rod |
| hiker | 21 | hat cap; with bag |
| kid_f | 17 | hair pigtails; torso dress; legs robe |
| kid_m | 40 | hat bandana; legs shorts |
| birder | 20 | hat visor; with glasses, bag |
| matriarch | 1 | hair long; hat crownk; torso dress; legs robe; with staff |
| bather_m | 20 | torso bare; legs shorts |
| bather_f | 16 | hair long; torso swim; legs shorts |
| bot | 30 | bald; hat helmet; torso armor; legs treads; with visor, antenna |
| bot_cop | 30 | bald; hat cap; torso armor; legs treads; with visor, badge |
| bot_exec | 11 | bald; hat tophat; torso coat; legs treads; with visor, tie |
| bot_drone | 37 | bald; hat antenna; legs hover; with visor |
| bot_mayor | 1 | bald; hat tophat; torso coat; legs treads; with visor, tie, chain |
| bot_warden | 21 | bald; hat helmet+horns; torso armor; legs treads; with visor, spikes |
| serf | 53 | bald; with number |
| serf_f | 27 | hair bun; torso dress; legs robe; with number |
| doc | 43 | torso coat; with glasses |
| doc_mad | 25 | hair bushy; torso coat; with goggles |
| guard | 28 | hat helmet; torso armor; with belt |
| matchmaker | 27 | hair bun; torso dress; legs robe; with glasses, chain |
| tourist_m | 23 | hat visor; legs shorts; with sunglasses, aloha |
| tourist_f | 22 | hair long; hat sunhat; torso dress; legs robe; with sunglasses |
| swimmer_m | 24 | hat swimcap; torso swim; legs shorts; with goggles |
| swimmer_f | 23 | hat swimcap; torso swim; legs shorts |
| lifeguard | 38 | hat visor; torso swim; legs shorts; with sash |
| sailor | 41 | hat cap; with pocket_stripes, beard |
| waiter | 25 | with tray, tie |
| clinician | 28 | hair bun; torso coat; with mask, glasses |
| forgotten | 19 | torso robe; legs robe |
| resort_boss | 13 | hat tophat; torso coat; with sunglasses, tie, aloha |
| beach_bum | 26 | hair afro; torso bare; legs shorts; with sunglasses |
| sunbather | 33 | hair long; torso swim; legs shorts; with sunglasses |
| imp | 49 | bald; hat horns; torso bare; with tail, wings, fangs |
| brute | 32 | bald; hat horns; torso bare; legs shorts; with spikes, tail |
| shade | 30 | bald; hat hood; torso robe; legs hover; with hem |
| damned | 53 | bald; torso bare; legs shorts; with ribs, chain |
| warden | 21 | hat helmet+horns; torso armor; with belt |
| jester | 26 | hat jester; with pocket_stripes |
| judge | 30 | hair bushy; torso robe; legs robe; with collar, staff |
| witch | 34 | hair long; hat witch; torso dress; legs robe; with glasses |
| firebreather | 16 | hair mohawk; torso bare; legs shorts; with fangs |
| demon_lord | 1 | bald; hat horns; torso robe; legs robe; with fangs, chain, tail |
| finnegan | 1 | bald; torso robe; legs robe; with whisker_hair |
| joyce | 2 | hat tophat; torso coat; with glasses, tie |
| mr_pokemon | 0 | torso coat; with glasses, tie |
| steiner | 8 | hair bushy; torso coat; with glasses, tie |
| bruno | 2 | bald; hat hood; torso robe; legs robe; with hem, sash |
| cioran | 3 | hair bushy; torso coat; with tie |
| sabbah | 3 | hat hood; torso robe; legs robe; with whisker_hair, staff |
| crowley | 4 | bald; torso coat; with sunglasses, collar |
