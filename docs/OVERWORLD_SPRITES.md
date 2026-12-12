# Overworld sprites of trainers and NPCs

Every trainer and townsperson in the generated areas is one of 83 figures (Chris and Kris have their own sheets). Each is a 16 by 16 picture in three views, front, back and left (the engine mirrors left for right). Colours are 1 skin or light, 2 cloth, 3 dark; the real colours come from the palette slot of the object, so the same figure looks different in every area.

## How they are drawn

75 figures come from the chibi kit (`tools/hardcore/art/chibi.py`, recipes in `chibi_cast.py`): a head about 12 pixels wide on a small body, hair in its own colour, one pixel eyes, visible hands, and details such as glasses, beards, badges, horns and staffs laid over the base. The kit is original work. It was shaped by looking at how the best Game Boy Color RPG sprites use their 16 by 16 pixels, and no picture from another game is copied or stored in the repo. The bots, the shade and Finnegan keep the older generated drawing (`npcs.py`).

Fourteen figures have a look-alike variant (`elder_m2`, `beggar2`, `imp2` and so on). `areas/model.py` swaps a figure for its variant on a map only when every object using it is an ordinary townsperson or trainer, and all of them take the same variant, chosen by a hash of the map name. That keeps the number of different figures on a map, which is limited by video memory, exactly as it was, and it does not touch the random sequence of the generator.

## How to hand over a picture

Put the pictures in `tools/hardcore/art/ow_imports/` named after the slug: `<slug>.png` (front), `<slug>_back.png`, `<slug>_left.png`, or one `<slug>_sheet.png` with three or four equal panels side by side in the order front, back, left, right (the right one is ignored). Any size, transparent or plain white background. The importer shrinks the figure to fit 14 by 16, feet on the bottom line, classifies each pixel as dark (outline, hair, shoes), skin or light, or cloth, and makes every edge pixel dark. Flat colours with a clear dark outline, a skin tone that is clearly peach and one clothing colour convert best. A view you do not send keeps the drawing described above. `python3 tools/hardcore/art/owimport.py preview SLUG` shows before and after. Run `python3 tools/hardcore/gen_sprites.py` and then `python3 tools/hardcore/gen_areas.py` afterwards.

| slug | uses on the maps | drawn from |
|---|---|---|
| cop | 32 | chibi: cap head, suit body, badge, belt |
| cop_chief | 1 | chibi: cap head, suit body, badge, belt, tired |
| priest | 26 | chibi: short head, robe body, collar, buttons, hem |
| bishop | 0 | chibi: mitre head, robe body, staff, cross, hem |
| monsignor | 1 | chibi: mitre head, robe body, chain, cross, hem |
| suit | 40 | chibi: short head, coat body, tie, monocle |
| suit_f | 15 | chibi: bun head, dress body, glasses |
| hoodie | 14 | chibi: hood head, suit body, bag, tired |
| nun | 29 | chibi: hood head, robe body, cross, collar |
| punk | 16 | chibi: mohawk head, suit body, spikes, angry |
| beggar | 28 | chibi: hood head, suit body, tired, bag |
| choir | 24 | chibi: short head, robe body, sash, collar |
| thug | 14 | chibi: bandana head, suit body, chain, angry |
| hippie_m | 33 | chibi: long head, bare body, beard, crown |
| hippie_f | 19 | chibi: long head, dress body, crown |
| elder_m | 32 | chibi: bald head, robe body, beard, staff |
| elder_f | 40 | chibi: long head, dress body, glasses, blush |
| shaman | 35 | chibi: long head, bare body, antlers, staff, sash |
| forager | 23 | chibi: afro head, bare body, bag |
| fisher | 25 | chibi: sunhat head, suit body |
| hiker | 20 | chibi: cap head, suit body, bag |
| kid_f | 16 | chibi: long head, dress body, blush |
| kid_m | 28 | chibi: short head, suit body, blush |
| birder | 19 | chibi: visor head, suit body, glasses, bag |
| matriarch | 1 | chibi: long head, robe body, crown, staff |
| bather_m | 19 | chibi: short head, bare body |
| bather_f | 15 | chibi: long head, bare body, blush |
| bot | 29 | generated (older style) |
| bot_cop | 29 | generated (older style) |
| bot_exec | 10 | generated (older style) |
| bot_drone | 36 | generated (older style) |
| bot_mayor | 1 | generated (older style) |
| bot_warden | 20 | generated (older style) |
| serf | 31 | chibi: bald head, suit body, number, tired |
| serf_f | 26 | chibi: bunlong head, dress body, number, tired |
| doc | 27 | chibi: short head, coat body, glasses, buttons |
| doc_mad | 24 | chibi: afro head, coat body, glasses, angry |
| guard | 27 | chibi: helmet head, suit body, belt, angry |
| matchmaker | 26 | chibi: bun head, dress body, glasses, chain |
| tourist_m | 22 | chibi: visor head, suit body, sunglasses, stripes |
| tourist_f | 21 | chibi: sunhat head, dress body, sunglasses |
| swimmer_m | 23 | chibi: helmet head, bare body, glasses |
| swimmer_f | 22 | chibi: helmet head, bare body, blush |
| lifeguard | 23 | chibi: cap head, bare body, sash |
| sailor | 29 | chibi: cap head, suit body, stripes, beard |
| waiter | 24 | chibi: short head, suit body, tie |
| clinician | 27 | chibi: bun head, coat body, glasses, buttons |
| forgotten | 17 | chibi: short head, robe body |
| resort_boss | 12 | chibi: tophat head, coat body, sunglasses, tie |
| beach_bum | 25 | chibi: afro head, bare body, sunglasses, grin |
| sunbather | 32 | chibi: long head, bare body, sunglasses |
| imp | 15 | chibi: bald head, bare body, horns, wings, tail, grin |
| brute | 31 | chibi: bald head, bare body, horns, spikes, tail, angry |
| shade | 28 | generated (older style) |
| damned | 21 | chibi: bald head, bare body, ribs, chain, tired |
| warden | 20 | chibi: helmet head, suit body, horns, belt, angry |
| jester | 25 | chibi: cap head, suit body, antlers, stripes, grin |
| judge | 28 | chibi: short head, robe body, collar, staff, angry |
| witch | 33 | chibi: cap head, dress body, glasses |
| firebreather | 15 | chibi: mohawk head, bare body, grin |
| demon_lord | 1 | chibi: bald head, robe body, horns, chain, tail, angry |
| finnegan | 1 | generated (older style) |
| joyce | 1 | chibi: tophat head, coat body, glasses, tie, tired |
| mr_pokemon | 0 | chibi: short head, coat body, glasses, tie, grin |
| steiner | 4 | chibi: afro head, coat body, glasses, tie |
| bruno | 1 | chibi: hood head, robe body, hem, sash, angry |
| cioran | 2 | chibi: afro head, coat body, tie, tired |
| sabbah | 2 | chibi: hood head, robe body, staff, angry |
| crowley | 2 | chibi: bald head, coat body, sunglasses, collar, grin |
| elder_m2 | 34 | chibi: short head, robe body, glasses, beard, staff |
| beggar2 | 37 | chibi: sunhat head, suit body, tired, bag |
| elder_f2 | 13 | chibi: bun head, dress body, glasses |
| serf2 | 21 | chibi: short head, suit body, number, tired |
| damned2 | 30 | chibi: short head, bare body, ribs, tired |
| nun2 | 21 | chibi: hood head, robe body, cross, collar |
| imp2 | 33 | chibi: bald head, bare body, horns, wings, tail, grin |
| cop2 | 16 | chibi: bald head, suit body, sunglasses, badge, belt |
| suit2 | 7 | chibi: bald head, coat body, sunglasses, tie |
| doc2 | 15 | chibi: cap head, coat body, glasses, buttons |
| sailor2 | 11 | chibi: cap head, suit body, stripes |
| kid_m2 | 11 | chibi: cap head, suit body, blush |
| lifeguard2 | 14 | chibi: visor head, bare body, sash |
| choir2 | 8 | chibi: bandana head, robe body, sash, collar |
