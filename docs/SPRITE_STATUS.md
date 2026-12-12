# Sprite status of the new species

97 new species: 95 imported from author sprites, 0 generated placeholders, 2 hand coded, 0 still reusing a vanilla sprite.

## How to hand over a sprite

Put the finished front sprite at `tools/hardcore/sprites/imports/<species>.png` (lower case name, for example `typhoneus.png`) and, if you have
it, the back sprite at `imports/<species>_back.png`.  Pixel art at any size is fine (an integer upscale such as 3x is undone), with a transparent
or empty background.  The importer picks two colours from the image, keeps white and black, and shrinks it to the 56x56 front (48x48 back) picture
of the Game Boy Color.  Without a back sprite the front is mirrored as a stand-in.  Palette colours can be overridden in `sprites/recipes.py`.

| # | species | stage | types | picture | base sprite |
|---|---|---|---|---|---|
| 27 | ELDERWOOD | 4 | GHOST/GRASS | IMPORTED front, mirrored back placeholder | MEGANIUM |
| 28 | CALDERA | 4 | DARK/FIRE | IMPORTED front, mirrored back placeholder | TYPHLOSION |
| 45 | DEATHROLL | 4 | DARK/WATER | IMPORTED front, mirrored back placeholder | FERALIGATR |
| 50 | OVERGROWN | 4 | DARK/GRASS | IMPORTED front, mirrored back placeholder | VENUSAUR |
| 51 | EMBERWYRM | 4 | DRAGON/FIRE | IMPORTED front, mirrored back placeholder | CHARIZARD |
| 83 | IRONCLAD | 4 | STEEL/WATER | IMPORTED front, mirrored back placeholder | BLASTOISE |
| 84 | SENTINEL | 3 | NORMAL | IMPORTED front, mirrored back placeholder | FURRET |
| 85 | PANOPTICON | 4 | DARK/NORMAL | IMPORTED front, mirrored back placeholder | FURRET |
| 100 | PROFESSOWL | 3 | FLYING/PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | NOCTOWL |
| 101 | EMERITUS | 4 | FLYING/PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | NOCTOWL |
| 102 | PLAGUERAT | 3 | DARK/NORMAL | IMPORTED front, mirrored back placeholder | RATICATE |
| 103 | RATKING | 4 | DARK | IMPORTED front, mirrored back placeholder | RATICATE |
| 106 | RAVENOUS | 4 | DARK/FLYING | IMPORTED front and back | PIDGEOT |
| 107 | CINDERWING | 4 | BUG/FIRE | IMPORTED front and back | BUTTERFREE |
| 108 | BEEHEMOTH | 4 | BUG/POISON | IMPORTED front and back | BEEDRILL |
| 114 | DANDELION | 4 | FAIRY/GRASS | IMPORTED front and back | JUMPLUFF |
| 115 | DREADBEAK | 3 | DARK/FLYING | IMPORTED front, mirrored back placeholder | FEAROW |
| 118 | DOOMTALON | 4 | DARK/FLYING | IMPORTED front, mirrored back placeholder | FEAROW |
| 119 | KINGCOBRA | 3 | DARK/POISON | IMPORTED front, mirrored back placeholder | ARBOK |
| 122 | BASILISK | 4 | DRAGON/POISON | IMPORTED front, mirrored back placeholder | ARBOK |
| 125 | MEGAWATT | 4 | ELECTRIC | IMPORTED front and back | RAICHU |
| 126 | MOONQUEEN | 4 | FAIRY/PSYCHIC_TYPE | IMPORTED front and back | CLEFABLE |
| 127 | SOPORIFIC | 4 | FAIRY/NORMAL | IMPORTED front and back | WIGGLYTUFF |
| 128 | MATRIARCH | 4 | FAIRY/GROUND | IMPORTED front and back | NIDOQUEEN |
| 131 | TYRANT | 4 | DARK/GROUND | IMPORTED front and back | NIDOKING |
| 132 | NOSFERATU | 4 | DARK/FLYING | IMPORTED front, mirrored back placeholder | CROBAT |
| 133 | BELLADONNA | 4 | GRASS/POISON | IMPORTED front and back | BELLOSSOM |
| 134 | MAWBLOOM | 4 | DARK/GRASS | IMPORTED front and back | VICTREEBEL |
| 135 | CORDYCEPS | 3 | BUG/GHOST | IMPORTED front, mirrored back placeholder | PARASECT |
| 136 | SPOREKING | 4 | BUG/GHOST | IMPORTED front, mirrored back placeholder | PARASECT |
| 138 | CANDLEMOTH | 3 | BUG/FIRE | IMPORTED front, mirrored back placeholder | VENOMOTH |
| 139 | PYREMOTH | 4 | BUG/FIRE | IMPORTED front, mirrored back placeholder | VENOMOTH |
| 140 | SILKFANG | 3 | BUG/DARK | IMPORTED front, mirrored back placeholder | ARIADOS |
| 141 | WEBWEAVER | 4 | BUG/DARK | IMPORTED front, mirrored back placeholder | ARIADOS |
| 142 | ALLEYCAT | 3 | DARK | IMPORTED front, mirrored back placeholder | PERSIAN |
| 143 | KINGPIN | 4 | DARK/NORMAL | IMPORTED front, mirrored back placeholder | PERSIAN |
| 144 | MIGRAINE | 3 | PSYCHIC_TYPE/WATER | IMPORTED front, mirrored back placeholder | GOLDUCK |
| 145 | ANEURYSM | 4 | PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | GOLDUCK |
| 146 | BERSERKER | 3 | FIGHTING | IMPORTED front, mirrored back placeholder | PRIMEAPE |
| 150 | ANGERILLA | 4 | DARK/FIGHTING | IMPORTED front, mirrored back placeholder | PRIMEAPE |
| 151 | TITANFIST | 4 | FIGHTING/STEEL | IMPORTED front and back | MACHAMP |
| 165 | OMNISCIENT | 4 | PSYCHIC_TYPE | IMPORTED front and back | ALAKAZAM |
| 166 | MONOLITH | 4 | GROUND/ROCK | IMPORTED front and back | GOLEM |
| 170 | ADAMANTIX | 3 | GROUND/STEEL | IMPORTED front, mirrored back placeholder | STEELIX |
| 171 | SKYSCRAPER | 4 | DRAGON/STEEL | IMPORTED front, mirrored back placeholder | STEELIX |
| 175 | HELLHOUND | 3 | DARK/FIRE | IMPORTED front, mirrored back placeholder | ARCANINE |
| 176 | GATEHOUND | 4 | DARK/FIRE | IMPORTED front, mirrored back placeholder | ARCANINE |
| 177 | KITSUNE | 3 | FAIRY/FIRE | IMPORTED front, mirrored back placeholder | NINETALES |
| 178 | FOXFIRE | 4 | FAIRY/FIRE | IMPORTED front, mirrored back placeholder | NINETALES |
| 185 | UNICORN | 3 | FAIRY/FIRE | IMPORTED front, mirrored back placeholder | RAPIDASH |
| 186 | DREADSTEED | 4 | FAIRY/FIRE | IMPORTED front, mirrored back placeholder | RAPIDASH |
| 190 | HELLBOUND | 3 | DARK/FIRE | IMPORTED front, mirrored back placeholder | HOUNDOOM |
| 191 | PERDITION | 4 | DARK/FIRE | IMPORTED front, mirrored back placeholder | HOUNDOOM |
| 192 | BLACKSHEEP | 4 | DARK/ELECTRIC | IMPORTED front and back | AMPHAROS |
| 193 | MAGNETRON | 3 | ELECTRIC/STEEL | IMPORTED front, mirrored back placeholder | MAGNETON |
| 194 | SOLENOID | 4 | ELECTRIC/STEEL | IMPORTED front, mirrored back placeholder | MAGNETON |
| 195 | MAINFRAME | 3 | NORMAL/STEEL | IMPORTED front, mirrored back placeholder | PORYGON2 |
| 196 | ALGORITHM | 4 | PSYCHIC_TYPE/STEEL | IMPORTED front, mirrored back placeholder | PORYGON2 |
| 197 | APPARITION | 4 | DARK/GHOST | IMPORTED front and back | GENGAR |
| 198 | BONEKEEPER | 3 | GHOST/GROUND | IMPORTED front, mirrored back placeholder | MAROWAK |
| 199 | OSSUARY | 4 | GHOST/GROUND | IMPORTED front, mirrored back placeholder | MAROWAK |
| 200 | SLUDGELORD | 3 | DARK/POISON | IMPORTED front, mirrored back placeholder | MUK |
| 201 | SUPERFUND | 4 | POISON | IMPORTED front, mirrored back placeholder | MUK |
| 202 | MIASMA | 3 | GHOST/POISON | IMPORTED front, mirrored back placeholder | WEEZING |
| 203 | PANDEMIC | 4 | DARK/POISON | IMPORTED front, mirrored back placeholder | WEEZING |
| 204 | WARHORN | 3 | GROUND/ROCK | IMPORTED front, mirrored back placeholder | RHYDON |
| 205 | BEHEMOTH | 4 | GROUND/STEEL | IMPORTED front, mirrored back placeholder | RHYDON |
| 206 | CLEAVER | 3 | BUG/STEEL | IMPORTED front, mirrored back placeholder | SCIZOR |
| 207 | HEADSMAN | 4 | BUG/STEEL | IMPORTED front, mirrored back placeholder | SCIZOR |
| 209 | CTHUSPAWN | 3 | DARK/POISON | own art (hand coded) | TENTACRUEL |
| 210 | CTHULUDON | 4 | DARK/POISON | own art (hand coded) | TENTACRUEL |
| 211 | POLIWRAITH | 4 | GHOST/WATER | IMPORTED front and back | POLIWRATH |
| 213 | AMNESIAC | 3 | PSYCHIC_TYPE/WATER | IMPORTED front, mirrored back placeholder | SLOWBRO |
| 214 | OBLIVION | 4 | DARK/PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | SLOWBRO |
| 215 | TUSKDRIFT | 3 | ICE/WATER | IMPORTED front, mirrored back placeholder | DEWGONG |
| 216 | FROSTSIREN | 4 | FAIRY/ICE | IMPORTED front, mirrored back placeholder | DEWGONG |
| 217 | CRYOCLAM | 3 | ICE/WATER | IMPORTED front, mirrored back placeholder | CLOYSTER |
| 218 | ABYSSHELL | 4 | DARK/ICE | IMPORTED front, mirrored back placeholder | CLOYSTER |
| 219 | CARAPACE | 3 | ROCK/WATER | IMPORTED front, mirrored back placeholder | KINGLER |
| 222 | CARCINIZE | 4 | STEEL/WATER | IMPORTED front, mirrored back placeholder | KINGLER |
| 223 | NEBULON | 3 | PSYCHIC_TYPE/WATER | IMPORTED front, mirrored back placeholder | STARMIE |
| 224 | SUPERNOVA | 4 | FIRE/PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | STARMIE |
| 225 | MAELDRA | 4 | DRAGON/WATER | IMPORTED front and back | KINGDRA |
| 226 | RAGECARP | 3 | DRAGON/WATER | IMPORTED front, mirrored back placeholder | GYARADOS |
| 227 | WORLDEATER | 4 | DRAGON/WATER | IMPORTED front, mirrored back placeholder | GYARADOS |
| 231 | TIDEBELLY | 3 | FAIRY/WATER | IMPORTED front, mirrored back placeholder | AZUMARILL |
| 232 | BEACHBALL | 4 | FAIRY/WATER | IMPORTED front, mirrored back placeholder | AZUMARILL |
| 234 | NARCOLEPT | 3 | PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | HYPNO |
| 235 | SANDMAN | 4 | DARK/PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | HYPNO |
| 236 | PLACEBO | 3 | FAIRY | IMPORTED front, mirrored back placeholder | BLISSEY |
| 237 | HOSPICE | 4 | FAIRY/GHOST | IMPORTED front, mirrored back placeholder | BLISSEY |
| 239 | MAMMOTH | 3 | GROUND/ICE | IMPORTED front, mirrored back placeholder | PILOSWINE |
| 240 | ICEAGE | 4 | GROUND/ICE | IMPORTED front, mirrored back placeholder | PILOSWINE |
| 241 | FROSTBITE | 3 | ICE/PSYCHIC_TYPE | IMPORTED front, mirrored back placeholder | JYNX |
| 243 | RIMEQUEEN | 4 | FAIRY/ICE | IMPORTED front, mirrored back placeholder | JYNX |
| 244 | WYRMKING | 4 | DRAGON/FLYING | IMPORTED front, mirrored back placeholder | DRAGONITE |
| 245 | TYPHONEUS | 4 | DARK/ROCK | IMPORTED front, mirrored back placeholder | TYRANITAR |
