# Story quests, resident quests and pilgrimage rewards

The Orient main quest line, the 37 resident quests with their voice and text conventions, and the goods pools of the Grand Mosque pilgrimages.
Files below `data/config/export/main/asset/assets_includes/`: `story/`, `quests/`, `reward_pools/monument/`, `monument_events/`.

## Main story line (1404000797)

`story/quests/assets__orient_qNN_*.xml`; file numbers follow the chain order. Untested in game.

Conventions:
- Quests **alternate**: a population quest reaches exactly the trigger threshold that unlocks the next special building, then a build quest builds it. Two buildings that unlock at the same threshold share one build quest.
- **Monuments get only a foundations quest**, never one per stage.
- **A story objective must not depend on an optional DLC or on Old World progress.** Q07 once also asked for the Biscuits stall 1404000373, which needs High Life + 15 level 2 Investor skyscrapers, and stalled the story for everybody else.
- If an unlock threshold in `triggers/assets_intermediate_orient_*.xml` changes, update the matching population quest.

| Q | GUID | Objective |
|---|---|---|
| 01 | 1404000800 | expedition |
| 02 | 1404000801 | 50 Nomads |
| 03 | 1404000802 | noria 1404000212 + 10 filled canal tiles |
| 04 | 1404000803 | 1 Envoy |
| 05 | 1404000804 | Consulate 1404000204 + Bedouin Camp 1404008100 |
| 06 | 1404000805 | 300 Envoys |
| 07 | 1404000806 | Pocket Watches stall 1404000356 |
| 08 | 1404009200 | 600 Envoys |
| 09 | 1404009201 | lighthouse foundations 1404004800 |
| 10 | 1404000807 | 2250 Envoys |
| 11 | 1404000808 | Grand Mosque foundations 1404000323 |
| 12 | 1404009210 | 6000 Envoys |
| 13 | 1404009211 | Research Outpost 1404001115 |
| 14 | 1404009212 | 300 Scholars (118745, counted in the Orient session; this unlocks the palace through trigger 3.1) |
| 15 | 1404009213 | Sultan's Palace 1404004211 |

- Questbook text GUID = quest GUID + 20 (1404009220/9221, 9230-9233). Hints: 1404009240-9244 (camp, lighthouse, outpost, scholars, palace). Envoy population quests reuse hint 1404000839.
- Whether a save with Q07 already running picks up the shorter objective list is untested.

Accepted as is, not bugs:
- Q14 needs a first Scholar from an Old World Research Institute, because the Scholar residence 1404001113 unlocks only with trigger 3.0 (1 Scholar anywhere + 3250 Envoys). Q13 never stalls: the Research Outpost also unlocks at 2.8 (6000 Envoys, no Scholar).
- Q09 and Q11 count only the foundation-stage GUID.
- Unique types per island: the Bedouin Camp is `UniqueType Hacienda` and the Research Outpost is now `CoalHarbor`, both with scope Area. Earlier both were Hacienda and excluded each other on one island; that was accepted too.

## Side story "The Sealed Register" (1404005271)

Runs next to the main line in its own pool 1404005270. Plot: `.misc_data/storyboard.md`. Built so far: prologue and act 1. Untested in game. English and German only.

| Scene | GUID | Starts after | Objective |
|---|---|---|---|
| 1 | 1404005272 | Q01 | talk to Al-Zahir IX (decision) |
| 2 | 1404005273 | Q03 + scene 1 | select three stones 1404005280-5282, spawned around a noria |
| 3a | 1404005274 | scene 2 | 10 t dates to Madame Kahina's Harbour |
| 3b | 1404005275 | scene 3a | talk to Karim (decision) |
| 4 | 1404005276 | Q04 + scene 3b | select three Nomad groups 1404005283-5285, spawned near Nomad houses |

- Tips are `TutorialQuest` speech bubbles in their own pool 1404005277: 1404005278 at the first noria, 1404005279 at Kahina's harbour while scene 3a is active.
- **Do not let the player click houses for spoken lines.** While the menu of a house is open and its resident has the same profile as the notification, the portrait in the menu speaks the line and the text of the notification never shows. Seen in game in scene 4, cause inferred. Spawned quest objects avoid it.
- **Check that a requested good is unlocked at that stage.** Hookahs need 1500 Envoys, so scene 3 asks for dates.
- **Quest givers:** Al-Zahir (profile 137928) for scenes 1, 2 and the noria tip, Karim (1404008202) for 3a and 3b, the Nomads (1404000018) for scene 4, Madame Kahina (78) for the delivery tip and Q01-Q15. The goods of 3a still go to Kahina's harbour. Not tested in game.
- **Al-Zahir's profile replaces vanilla 137928 (Yaosca) in place** (`profiles/assets_al_zahir_orient.xml`, participant `GGJ_Yaosca`). Her profile is created in every game, so a second one with the same participant would collide, and removing it would break the references of scenario 1. That scenario is not properly playable with the mod. His voice assets are ready, but the bank is not built yet: see `.misc_data/story_voicelines.md`.
- Vanilla starter messages practically always carry a voiced subtitle, so unvoiced scenes suppress them. Scene 4 uses existing Nomad voices, Karim and the Envoys use their existing banks too.

## Headline and background in the quest tracker

File: `story/assets_orient_quest_category.xml`. Headline and background confirmed in game.

- **The headline follows the category slot:** `Quest/QuestCategory` is mapped to a slot in 500060 (tracker) and 500919 (quest book). It shows "Wadi Al Zahir", because region 1404000006 has a TextOverride.
- **The background follows the quest type itself, not the slot.** The images `data/ui/2kimages/main/assets/bg_questtracker_*` and `btn_quest_card_*` are named in the UI layouts `data/ui/studio/generated/14743bbb-...` and `43dd2578-...`. Mapping an unused type such as `DLC12Quest` to a slot with a picture gives the headline but no picture (seen in game).
- In both layouts one switch node picks the image: guid `16e14cdd-0d1a-4421-bf06-c7b7e8ed1265`, then 8 cases, each a 4-byte hash of a UI quest type. The exe has its own UI list (`Passage`, `LandOfLions`, `GGJ`, `SeasonsOfSilver`, `DLC12Quest`, ...), and `DLC12Quest` has no image in the layout. Adding a case and an image for it would avoid touching the scenario. Not tried.
- **Do not add a type name of our own.** Tried with `OrientQuest` added to `datasets.xml` and used in one quest: the game crashed. The log has no error that names the cause, but the type names are also fixed in the exe.
- **Orient quests: set `QuestCategory` to `GGJQuest`.** The mod replaces its two images, cut from `bg_monument_grand_mosque.png`.
- **The tracker lays a fixed colour per quest type over the image.** `Headline_gradient_1side` in layout `14743bbb-...` covers it with 45 % on the left 40 % of the width, fading to about 8 % at the right edge. The panel under a transparent image is about (239, 215, 182). The colours are in the third table of `16e14cdd-...` as RGB bytes: GGJ `69 a6 2b` (green), LandOfLions `fd a1 5d` (orange). Measured in game: `shown = 0.55 * image + 0.45 * colour`. All colours: `.misc_data/tools/ui_layout_tables`.
- **So `bg_questtracker_ggj` is corrected in advance and looks pink-red in the file.** Do not "repair" it. Per pixel: `image = (wanted - o * colour) / (1 - o)`, with `o` the strength at that spot. Red can reach at most 187 on the left. A brighter result needs another colour in the layout file (not tried). The method is confirmed in game. Keep one hue over the whole width: green plants in the art looked like a mistake next to the corrected left side.
- `btn_quest_card_ggj` is not corrected: in layout `43dd2578-...` the gradient comes before the card, so it should lie under it. Not confirmed in game.
- **Two more images belong to a quest, both plain paths in the quest asset:** `QuestBookBackground` (1920x1080, quest book page) and `DecisionBG` (1340x764, decision dialog, transparent outline). The side story uses `bg_quest_orient.png` and `bg_decision_quest_orient.png`: vanilla paper in the middle, own art at the edges. Untested in game. Q01-Q15 use `bg_quest_orient.png` too. Most resident decisions still use the Enbesa lion.
- `GGJQuest` belongs to the scenario Eden Burning. 91 of its 94 quests never show in the tracker. The three visible ones (137955, 137977, 139804) move to `HappyEventQuest`, which no vanilla quest uses. They only lose their background.
- `TutorialQuest` and `RandomQuest` show under "The World (Optional)". Q01-Q15 and the random quests still do.

## Decisions that remember an answer

Used by "The Sealed Register": scenes 5 and 7b set a flag, the third answer of scene 15 needs both. **The pattern is confirmed in game** with a separate test, which has been removed. The scenes themselves are untested.

- The flag is a `FeatureUnlock` (`story/quests/assets__orient_story_flags.xml`). The answer sets it with `ActionUnlockAsset`, a later answer checks it with `UnlockRequirements`. Vanilla models: 137123, 137107, 137125. Two requirements on one answer also exist in vanilla.
- **The flag needs `AutoRegisterTrigger` 0.** The template default is 1 with an always-true trigger, so without it the flag would unlock itself.

## The Sealed Register, acts 2 to 4

Untested in game.

- **Epilogues stay out of the quest line.** They have no precondition, so the pool would start them at once. Only `ActionStartQuest` at the answers of scene 15 starts them.
- **Monuments change their GUID with every stage** (lighthouse 1404004800 to 1404007002, Grand Mosque 1404000323 to 1404000327). Scene 7a therefore spawns its stone at the player's harbour (`SpawnContext` `PlayerKontor`), and scene 10 has one spawn action per stage.
- **Scene 12 counts relative to the quest start:** `AtMost` -1 with `RelativeToQuestStart` 1 means one noria fewer than before, so it fits any settlement size. Vanilla model: 110729.
- Q09, Q11 and Q15 already count as done when the building is placed. Scene 14 therefore asks for three palace quarters, not for the palace.
- **A `DecisionObjective` needs its own `QuestTrackerIcon`,** otherwise the tracker shows a grey square. Vanilla mostly uses `icon_proposals_negotiate.png`. Most other objective types find their icon themselves.
- Decision dialogs have no voice: in vanilla `DecisionFluffText` always points to a silent `Text`. Voices sit in `StarterMessage`, `SuccessMessage` or `ObjectiveSuccessMessage`.
- The endings give permanent buffs with `ActionBuff` without a timeout (`assets__orient_story_s16_buffs.xml`).
- The Grand Vizier has no profile. Scene 13 uses the Envoys as giver, and his portrait is 1404005354, an own asset in the main mod (`profiles/assets_grand_vizier_portrait.xml`).

## Resident quests (`quests/envoys`, `quests/nomads`)

37 quests, first copied from Enbesa's elder and shepherd quests, then rewritten. Console commands and chain prerequisites: `.misc_data/Quest console commands.md`. All texts for review: `.misc_data/Quest stories (EN-DE).md` (generated).

### Writing conventions

- **New stories, not renamed ones.** A first pass that only swapped shepherd for nomad was rejected. Envoys live in the Sultanate's politics and diplomacy, Nomads in desert life.
- Match the mod's own writing: stories open with a bold lead-in phrase and use the Sultan, the Grand Vizier, the "Diwan" (this spelling), the Consulate's paperwork and reports to the capital, and Madame Kahina's harbour as the place where East meets West.
- **Workflow:** write English and German first. The other 11 languages follow after approval. All 13 are done for the current quests.

### Story arcs

- *Honoured Guests*: Nureddin Efendi, former master of ceremonies, prepares the visit of Murad Bey (Diwan member from the coast): seat-of-honour protocol, a bull-butting contest, and his niece Leyla, matched to the Bey's son Orhan but in love with the caravan guide Karim.
- *Young Masters*: Selim Efendi, tutor of the envoys' children, confiscates Western toys and takes the children to weavers and herds. Rustam forges a seal asking the Grand Vizier for a pony.
- *Diwan Intrigues*: Kemal Bey, exiled after spilling coffee on the Grand Vizier: the speech, voting with white and black pebbles, following Tariq Bey (who only buys apricots), decrees against the hookah.
- *A Pasha's Legacy*: demoted Faruq Pasha founds a pious endowment (waqf): mosaic name tiles, beggars at the gate, a witnessed soup kitchen, an Eid pavilion, penance with the Nomads, a marzipan fast.
- *Standalone Envoy quests*: a fable of young envoy Yunus and a desert emir, the scribes' chandeliers, the inspector from the capital, a riot, tea diplomacy, a consulate physician, Kahina's reception, sons studying in the West.
- *Nomads*: the rabi' desert spring, a tax farmer (Hajja Zubaida), Hamza's falcon hunt and lion, Amira who runs off as a camel boy with a caravan, the feast in the Sultan's name, the little brothers, the old ones of the clan, a palm-climbing harness, Bahja the bell goat,
  goats heading for the Consulate's papers, the zoo, a qasida about wells running dry from the norias.

### Voice lines

Enbesa quests have a recorded line per quest; nomads and envoys do not. So every quest `AudioText` points its `AudioAsset` at one of the mod's 1404 voice `Audio` assets, chosen by message type and mood. The subtitle keeps the quest text.

| Type | Nomads (odd GUIDs 1404000385-461) | Envoys (even GUIDs 1404000464-560) |
|---|---|---|
| start | 385-391 | 464-470 |
| reminder | 393, 395 | 472, 474 |
| resolve | 397, 399 | 476, 478 |
| abort | 401, 403 | 480, 482 |
| success | 405, 407 | 484, 486 |
| fail | 409, 411 | 488, 490 |
| angry | 413-431 | 492-510 |
| neutral | 433-441 | 512-520 |
| happy | 443-461 | 522-540 |
| demands | - | 542-560 |

(last three digits of 1404000xxx)

### Orient stand-ins for Enbesa objects

- Monastery: Mosque 1404000148. Town Hall 1404000202. Marketplace: Bazaar 1404000147. Palace: Consulate 1404000204. Hospital 1404001151. Trade Union 1404000203. Residences 1404000016 / 1404000017. Goat Farm: Camel Farm 1404000303. Shepherds: Nomads 1404000010.
- Madame Kahina's Harbour 1404000974 is the only NPC prebuilt object on the Orient map, so both transport quests go there.
- The Orient pool islands are copies of Enbesa's, so the Campaign_01/02 spawn areas exist.
- Every vanilla follow-up `ActionStartQuest` was cut and the chains re-linked. New helper GUIDs: 1404001664-1676.
- **Quest givers:** starter objects 1404002074 (Nomad) and 1404002075 (Envoy) in `quests/assets_starter_objects.xml`, with TextOverride to the profile names 1404000018 / 1404000019. With the vanilla givers 118754 / 118755, Enbesan crowds spawned and their
  asset names showed up in the objectives ("Sail to Shepherd", "Farmer Starter Object").
- **Quest crowds:** `data/graphics/units/orient/quest/<name>/` are copies of vanilla's `dlc06/graphics/quest/quest_unit_groups`; only the GuidVariationList GUIDs in the `.fc` were swapped to 1404002045-2054. The Envoy group is led by a man (the stories say "he").
  `starting_group_envoy_female` is only for Hajja Zubaida (1404001546). Untested in game.
- Left as vanilla: goat, bull, lion, sheep, props, the word "herder" where Nomads speak of themselves, the reward pools 130369 / 130378 / 130517 (Enbesan specialists and items) and the DRYMUR murmur sounds.

### Translation conventions

- Keep "Wadi Al Zahir" in Latin script in every language, also in Chinese, Japanese, Korean and Russian.
- Use the product names from each texts file's `ProductionChain` entries: Spanish "cachimbas" (not narguile), Polish "marcypan", Japanese 水ギセル, Korean 마지팬. Madame Kahina is 마담 카히나 in Korean and 卡希纳女士 in Chinese.
- The Diwan is 迪万议会 / 迪萬議會 in Chinese / Taiwanese. The older item texts use 地府, which means "underworld"; do not copy that.
- Brazilian "Scholars" = Estudiosos.

## Pilgrimage reward pools

The Grand Mosque's foundation unlocks at 2250 Envoys, but the mosque completes at 6000. Pilgrimages (events 1404000329-331, category 1404000328) are therefore late game, so skyscraper and 6000-Envoy goods are fine as rewards.

Convention: follow the World's Fair pools (17030-17050). Small = tier 1-2 basics. Medium = tier 3 goods plus one overlap from below. Large = top luxuries plus one overlap. Decorations = fabrics (felt, cotton, fur). No alcohol, because it is a pilgrimage (so no arak).

Current pools (`reward_pools/monument/`):

| | Small | Medium | Large |
|---|---|---|---|
| Food | dates, roasted chickpeas (1404000754) | hummus, marzipan (0757) | lokum, candied dates, marzipan (0760) |
| Drinks | pomegranate juice, goat milk (0753) | spiced tea, pomegranate juice (0756) | hibiscus tea 114390, spiced tea (0759) |
| Goods | camels, rugs (0755) | kaftans, hookahs (0758) | illuminated script 117698, turbans, hookahs (0761) |
| Decoration | - | rugs, silk fabric (1404004893) | chandeliers, silk fabric (1404001217) |

- 1404004893 replaced vanilla's decoration pool 17034.
- The original plan had rose water instead of hibiscus tea and oudh perfume instead of illuminated script in the large pools.
- **Known mismatch:** the text 1404001212 (large goods) still names "precious oudh perfume", which is not in the pool.
- Fluff texts 1404001196, 1198, 1204, 1208, 1210 and 1212 name the goods in all 13 texts files. Rewrite them when a pool changes. The generic ones (1200, 1202, 1206, 1214, 1216) name no goods. Pool name texts exist only for 1404001217 and 1404004893.
