// Summon deck: read by sheet.js (Summons page) and roll20/buttons.py (Roll20 macros). Edit here.
// Numbers include Augment Summoning (+4 Str, +4 Con) and the celestial template; `alt` needs GM approval.
window.SUMMONS = [
 {
  "id": "eagle",
  "name": "Eagle",
  "level": 1,
  "use": "Cheap flankers that fly. Best in numbers from a higher spell.",
  "size": "Small",
  "ac": "14, touch 13, flat-footed 12",
  "hp": 7,
  "saves": "Fort +5, Ref +4, Will +2",
  "speed": "10 ft, fly 80 ft (average)",
  "senses": "darkvision 60 ft",
  "attacks": [
   {
    "name": "Talon",
    "count": 2,
    "atk": 3,
    "dmg": "1d4+2"
   },
   {
    "name": "Bite",
    "count": 1,
    "atk": 3,
    "dmg": "1d4+2"
   }
  ],
  "cmb": "+1",
  "cmd": "13",
  "special": [],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/animals/birds/eagle/summoned-creature-eagle/",
  "celestial": {
   "hd": 1,
   "sr": 5
  }
 },
 {
  "id": "wolf",
  "name": "Wolf",
  "level": 2,
  "use": "Fast flanker that trips: every bite that hits gets a free trip attempt.",
  "size": "Medium",
  "ac": "14, touch 12, flat-footed 12",
  "hp": 17,
  "saves": "Fort +7, Ref +5, Will +1",
  "speed": "50 ft",
  "senses": "darkvision 60 ft, low-light vision, scent",
  "attacks": [
   {
    "name": "Bite",
    "count": 1,
    "atk": 4,
    "dmg": "1d6+4",
    "note": "trip, CMB +4"
   }
  ],
  "cmb": "+4",
  "cmd": "16 (20 vs trip)",
  "special": [],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/animals/canines/wolf/summoned-creature-wolf/",
  "celestial": {
   "hd": 2,
   "sr": 6
  }
 },
 {
  "id": "earth-small",
  "name": "Small earth elemental",
  "level": 2,
  "use": "Hits hard for its level. Comes up through the floor behind a caster or a locked door.",
  "size": "Small",
  "ac": "17, touch 10, flat-footed 17",
  "hp": 17,
  "saves": "Fort +6, Ref -1, Will +3",
  "speed": "20 ft, burrow 20 ft",
  "senses": "darkvision 60 ft, tremorsense 60 ft",
  "attacks": [
   {
    "name": "Slam",
    "count": 1,
    "atk": 8,
    "dmg": "1d6+7",
    "note": "+1 to hit and damage if both touch the ground"
   }
  ],
  "cmb": "+6",
  "cmd": "15",
  "special": [
   "Earth glide: moves through earth and stone, not metal, and leaves no hole.",
   "Immune to bleed, paralysis, poison, sleep, stunning, critical hits, flanking and sneak attack.",
   "Against a flying or swimming enemy: -4 to hit and damage."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/outsiders/elemental/elemental-earth/small-earth-elemental/"
 },
 {
  "id": "lantern-archon",
  "name": "Lantern archon",
  "level": 3,
  "use": "The all-rounder. Touch attacks that ignore all damage reduction, and it's hard to hurt.",
  "size": "Small",
  "ac": "15, touch 11, flat-footed 15 (+2 vs evil)",
  "hp": 17,
  "saves": "Fort +6, Ref +3, Will +0 (+2 vs evil, +4 vs poison)",
  "speed": "fly 60 ft (perfect)",
  "senses": "darkvision 60 ft, low-light vision",
  "attacks": [
   {
    "name": "Light ray",
    "count": 2,
    "atk": 3,
    "dmg": "1d6",
    "note": "ranged touch, 30 ft, ignores all DR"
   }
  ],
  "cmb": "-2",
  "cmd": "8",
  "special": [
   "DR 10/evil; immune to electricity and petrification.",
   "Aura of menace, 20 ft: Will DC 13 or -2 on attacks, AC and saves for 24 hours, or until they hit the archon.",
   "Aid at will on an ally: +1 on attacks and saves against fear, 1d8+3 temporary HP.",
   "Can't teleport while summoned."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/outsiders/archon/lantern-archon/summoned-creature-lantern-archon/"
 },
 {
  "id": "leopard",
  "name": "Leopard",
  "level": 3,
  "use": "Most damage at this level: charges and still makes every attack.",
  "size": "Medium",
  "ac": "15, touch 14, flat-footed 11",
  "hp": 25,
  "saves": "Fort +7, Ref +7, Will +2",
  "speed": "30 ft, climb 20 ft",
  "senses": "darkvision 60 ft, low-light vision, scent",
  "attacks": [
   {
    "name": "Bite",
    "count": 1,
    "atk": 7,
    "dmg": "1d6+5",
    "note": "grab, CMB +11"
   },
   {
    "name": "Claw",
    "count": 2,
    "atk": 7,
    "dmg": "1d3+5"
   },
   {
    "name": "Rake",
    "count": 2,
    "atk": 7,
    "dmg": "1d3+5",
    "note": "only on a pounce or in a grapple"
   }
  ],
  "cmb": "+7 (+11 grapple)",
  "cmd": "21 (25 vs trip)",
  "special": [
   "Pounce: full attack, with rakes, at the end of a charge (+2 to hit, -2 AC)."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/animals/felines/cat-great/leopard/",
  "celestial": {
   "hd": 3,
   "sr": 7
  }
 },
 {
  "id": "dire-bat",
  "name": "Dire bat",
  "level": 3,
  "use": "Finds invisible and hidden enemies, and reaches flying ones.",
  "size": "Large",
  "ac": "14, touch 11, flat-footed 12",
  "hp": 30,
  "saves": "Fort +7, Ref +6, Will +3",
  "speed": "20 ft, fly 40 ft (good)",
  "senses": "blindsense 40 ft, darkvision 60 ft",
  "attacks": [
   {
    "name": "Bite",
    "count": 1,
    "atk": 7,
    "dmg": "1d8+7"
   }
  ],
  "cmb": "+9",
  "cmd": "21",
  "special": [
   "Blindsense 40 ft: knows where unseen creatures are. They still have total concealment."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/animals/bat/bat-dire/summoned-creature-dire-bat/",
  "celestial": {
   "hd": 4,
   "sr": 7
  }
 },
 {
  "id": "choker",
  "name": "Choker",
  "level": 3,
  "use": "Shuts down spellcasters: a grappled victim can't speak or cast spells with verbal components.",
  "size": "Small",
  "ac": "17, touch 13, flat-footed 15",
  "hp": 22,
  "saves": "Fort +4, Ref +3, Will +4",
  "speed": "20 ft, climb 10 ft",
  "senses": "darkvision 60 ft",
  "attacks": [
   {
    "name": "Tentacle",
    "count": 2,
    "atk": 8,
    "dmg": "1d4+5",
    "note": "grab up to Large, CMB +10"
   }
  ],
  "cmb": "+6 (+10 grapple)",
  "cmd": "18",
  "special": [
   "Constrict 1d4+5. Reach 10 ft.",
   "Quickness: one extra move action each round, so it can move and still make both attacks."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/aberrations/choker/",
  "alt": true
 },
 {
  "id": "hound-archon",
  "name": "Hound archon",
  "level": 4,
  "use": "The front line. Tough, smart, and it protects everyone beside it from evil.",
  "size": "Medium",
  "ac": "19, touch 10, flat-footed 19 (+2 vs evil)",
  "hp": 51,
  "saves": "Fort +8, Ref +5, Will +5 (+2 vs evil, +4 vs poison)",
  "speed": "40 ft",
  "senses": "darkvision 60 ft, low-light vision, scent",
  "attacks": [
   {
    "name": "Greatsword",
    "count": 1,
    "atk": 11,
    "dmg": "2d6+6"
   },
   {
    "name": "Greatsword, second",
    "count": 1,
    "atk": 6,
    "dmg": "2d6+6"
   },
   {
    "name": "Bite",
    "count": 1,
    "atk": 5,
    "dmg": "1d8+2"
   }
  ],
  "cmb": "+10",
  "cmd": "20",
  "special": [
   "DR 10/evil, SR 15; immune to electricity and petrification.",
   "Aura of menace, 20 ft: Will DC 16 or -2 on attacks, AC and saves for 24 hours, or until they hit the archon.",
   "Magic circle against evil: allies within 10 ft get +2 deflection AC and +2 resistance on saves against evil. Your cloak's +2 doesn't stack with that.",
   "Aid at will on an ally. Scent and constant detect evil.",
   "Can't teleport while summoned."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/outsiders/archon/hound-archon/"
 },
 {
  "id": "lion",
  "name": "Lion",
  "level": 4,
  "use": "The official damage pick: charges and makes five attacks.",
  "size": "Large",
  "ac": "15, touch 12, flat-footed 12",
  "hp": 42,
  "saves": "Fort +8, Ref +7, Will +2",
  "speed": "40 ft",
  "senses": "darkvision 60 ft, low-light vision, scent",
  "attacks": [
   {
    "name": "Bite",
    "count": 1,
    "atk": 9,
    "dmg": "1d8+7",
    "note": "grab, CMB +15"
   },
   {
    "name": "Claw",
    "count": 2,
    "atk": 9,
    "dmg": "1d4+7"
   },
   {
    "name": "Rake",
    "count": 2,
    "atk": 9,
    "dmg": "1d4+7",
    "note": "only on a pounce or in a grapple"
   }
  ],
  "cmb": "+11 (+15 grapple)",
  "cmd": "24 (28 vs trip)",
  "special": [
   "Pounce: full attack, with rakes, at the end of a charge (+2 to hit, -2 AC)."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/animals/felines/cat-great/lion/",
  "celestial": {
   "hd": 5,
   "sr": 9
  }
 },
 {
  "id": "tiger",
  "name": "Tiger",
  "level": 4,
  "use": "A better lion: more HP, +3 to hit with claws, bigger dice. Use it if the GM allows it.",
  "size": "Large",
  "ac": "14, touch 11, flat-footed 12",
  "hp": 57,
  "saves": "Fort +10, Ref +7, Will +3",
  "speed": "40 ft",
  "senses": "darkvision 60 ft, low-light vision, scent",
  "attacks": [
   {
    "name": "Claw",
    "count": 2,
    "atk": 12,
    "dmg": "1d8+8",
    "note": "grab, CMB +17"
   },
   {
    "name": "Bite",
    "count": 1,
    "atk": 11,
    "dmg": "2d6+8",
    "note": "grab, CMB +17"
   },
   {
    "name": "Rake",
    "count": 2,
    "atk": 12,
    "dmg": "1d8+8",
    "note": "only on a pounce or in a grapple"
   }
  ],
  "cmb": "+13 (+17 grapple)",
  "cmd": "25 (29 vs trip)",
  "special": [
   "Pounce: full attack, with rakes, at the end of a charge (+2 to hit, -2 AC)."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/animals/felines/cat-great/tiger/",
  "celestial": {
   "hd": 6,
   "sr": 10
  },
  "alt": true
 },
 {
  "id": "earth-medium",
  "name": "Medium earth elemental",
  "level": 4,
  "use": "Best to-hit on a single blow, ignores crits and flanking, attacks from inside walls and floors.",
  "size": "Medium",
  "ac": "18, touch 9, flat-footed 18",
  "hp": 42,
  "saves": "Fort +9, Ref +0, Will +4",
  "speed": "20 ft, burrow 20 ft",
  "senses": "darkvision 60 ft, tremorsense 60 ft",
  "attacks": [
   {
    "name": "Slam",
    "count": 1,
    "atk": 11,
    "dmg": "1d8+10",
    "note": "+1 to hit and damage if both touch the ground"
   }
  ],
  "cmb": "+11",
  "cmd": "20",
  "special": [
   "Earth glide: moves through earth and stone, not metal, and leaves no hole.",
   "Immune to bleed, paralysis, poison, sleep, stunning, critical hits, flanking and sneak attack.",
   "Against a flying or swimming enemy: -4 to hit and damage."
  ],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/outsiders/elemental/elemental-earth/medium-earth-elemental/"
 },
 {
  "id": "rhinoceros",
  "name": "Rhinoceros",
  "level": 4,
  "use": "One huge hit. Use it against damage reduction, with room to charge.",
  "size": "Large",
  "ac": "16, touch 9, flat-footed 16",
  "hp": 52,
  "saves": "Fort +12, Ref +4, Will +2",
  "speed": "40 ft",
  "senses": "darkvision 60 ft, scent",
  "attacks": [
   {
    "name": "Gore",
    "count": 1,
    "atk": 10,
    "dmg": "2d6+12"
   },
   {
    "name": "Gore on a charge",
    "count": 1,
    "atk": 12,
    "dmg": "4d6+16",
    "note": "instead of the gore; +2 for the charge is included, -2 AC"
   }
  ],
  "cmb": "+12",
  "cmd": "22 (26 vs trip)",
  "special": [],
  "url": "https://www.d20pfsrd.com/bestiary/monster-listings/animals/rhinoceros/",
  "celestial": {
   "hd": 5,
   "sr": 10
  }
 }
];
