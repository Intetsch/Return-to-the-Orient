# Sprachzeilen für die Story

Auswahl zu [storyboard.md](storyboard.md). Al-Zahirs Bank ist noch nicht gebaut, und nichts davon ist im Spiel getestet.

- Regel: Zu jeder neuen Szene gleich die Sprachzeilen der beteiligten Figuren mit aussuchen.
- Die Aufnahme muss nur zu Anlass und Stimmung passen, der Untertitel behält den Questtext (wie bei den Bewohnerquests).
- Die Nummer ist der Dateiname in Anno 1404. Die Texte unten sind die Originale aus den 1404-Textdateien, nicht die automatische `transkripte.csv` (sie verhört sich bei Namen).

## Al-Zahir: im Mod vorbereitet

Diese 13 Zeilen sind in den Quests eingehängt. Es fehlt nur die Bank. Heißen Bank und Events in Wwise genau wie hier, stimmen die IDs schon (FNV-1 des kleingeschriebenen Namens). Sonst die `WwiseID` in `audio/voices/audio/assets_audio_alzahir_story.xml` und `audio/voices/soundbanks/assets_soundbank_alzahir_story.xml` anpassen.

- Bank: `Natoncy_Orient_AlZahir_Story`, ID 726260641, Asset 1404005355. Dateien: `data/sound/generatedsoundbanks/windows/<Sprache>/726260641.bnk`
- Russisch: Es gibt keine Aufnahmen, die Längen sind die der englischen.

| Wofür | MP3 | Event | WwiseID | Audio | AudioText |
|---|---|---|---|---|---|
| Szene 1, Start | 8101804.mp3 | Play_alzahir_story_8101804 | 2778475324 | 1404005356 | 1404005370 |
| Szene 1, Ende | 8102002.mp3 | Play_alzahir_story_8102002 | 4048456307 | 1404005357 | 1404005371 |
| Szene 2, Start | 8150286.mp3 | Play_alzahir_story_8150286 | 3710312882 | 1404005358 | 1404005372 |
| Szene 2, Ende | 8100000.mp3 | Play_alzahir_story_8100000 | 337637499 | 1404005359 | 1404005373 |
| Szene 7a, Start | 8101553.mp3 | Play_alzahir_story_8101553 | 781497309 | 1404005360 | 1404005374 |
| Szene 10, Start | 8106100.mp3 | Play_alzahir_story_8106100 | 668268276 | 1404005361 | 1404005375 |
| Szene 12, Start | 8151185.mp3 | Play_alzahir_story_8151185 | 3266226509 | 1404005362 | 1404005376 |
| Szene 14, Start | 8101552.mp3 | Play_alzahir_story_8101552 | 781497308 | 1404005363 | 1404005377 |
| Szene 15, Start | 8101700.mp3 | Play_alzahir_story_8101700 | 2677662415 | 1404005364 | 1404005378 |
| Epilog „Register öffnen“, Start | 204115.mp3 | Play_alzahir_story_204115 | 3375278125 | 1404005365 | 1404005379 |
| Epilog „Register versiegeln“, Start | 8101951.mp3 | Play_alzahir_story_8101951 | 2929620987 | 1404005366 | 1404005380 |
| Epilog „Der Großwesir öffnet es selbst“, Start | 8102554.mp3 | Play_alzahir_story_8102554 | 1616246007 | 1404005367 | 1404005381 |
| Tipp Noria | 206538.mp3 | Play_alzahir_story_206538 | 4064623648 | 1404005368 | 1404005382 |

Ersetzt gegenüber der Auswahl unten: 8102672 (Dialoge haben im Spiel keine Stimme). Dazugekommen: 8101553, 8101552 und 8101951.

## Al-Zahir IX.

Quellen unter `data/loca/`: `ger/speech/al zahir`, `eng/speech/alzahir n` und `alzahir`, `fra/speech/alzahir` und `alzahir n`.

### Szenen

| Wofür | Nummer | Deutsch | Englisch |
|---|---|---|---|
| 1 Start | 8101804 | Ich habe eine wichtige Sache zu erledigen. Könntet Ihr mir dabei zur Hand gehen? | I have important business to carry out. Could you lend me a hand? |
| 1 Dialog | 8102672 | Setzt Euch und erzählt, was Euch zu mir führt! | Sit down and tell me what brings you here! |
| 1 Ende | 8102002 | Ich bin froh, dass ich Euch diese wichtige Angelegenheit anvertraut habe! | I am glad I entrusted this important matter to you! |
| 2 Start | 8150286 | Mein Volk nutzt Schöpfräder, um die Wüsten fruchtbar zu machen! | My People use these Norias to make the Desert fertile! |
| 2 Ende | 8100000 | Erstaunlich! | Astounding! |
| 10 Der Grundriss | 8106100 | Großartig, wie rasch der Bau der Moschee vorangeht! | The Mosque construction work is progressing at a splendid rate! |
| 12 Der Brunnen versiegt | 8151185 | Die Nomaden ziehen weiter... Offenbar mangelt es ihnen an irgendetwas! | The Nomads are moving out… they were obviously lacking something! |
| 15 Die Audienz, Auftritt des Sultans | 8101700 | Seine Erhabenheit, der Sultan, ist gerade eingetroffen! | His Eminence, the Sultan, has just arrived! |
| 15 Register öffnen | 204115 | Die Geschehnisse waren schrecklich, ich weiß, doch niemand von uns darf die Augen vor der Wahrheit verschließen. | Dreadful events, I know, but we mustn't turn a blind eye to the truth. |
| 16 Epilog | 8102554 | Wenn jemand Gutes von dir denkt, bemühe dich, dass er recht behält. | If someone believes you to be a good person, do not prove them wrong. |

### Hauptquests Q01-Q15, falls er sie übernimmt

| Wofür | Nummer | Deutsch | Englisch |
|---|---|---|---|
| Q02 Nomaden, Start | 8150279 | Mein Volk besteht größtenteils aus Nomaden. Doch ein paar einfache Hütten könnten sie zum Bleiben überreden. | My People mainly consist of Nomads, but a few simple Huts might persuade them to stay. |
| Q02 Ende | 8150281 | Seht nur! Die Nomaden beginnen, sesshaft zu werden! | Just look at that! The Nomads are beginning to settle down! |
| Q03 Noria, Start | 206539 | Mit einer Noria könnt Ihr das Land fruchtbar machen! | A Noria will make your Land fertile! |
| Q03 Ende | 8150288 | Seht Ihr!? Auch die Wüste kann erblühen! | You see?! Life is possible even in the Desert! |
| Q04 Gesandte, Ende | 8150367 | Seht nur! Eure Siedlung beherbergt nun auch Gesandte des Sultans! | Look that that! Your Settlement now houses Envoys of the Sultan! |
| Q05, Q07 Start | 8101803 | Euer Beistand in dieser Angelegenheit wäre mir willkommen! | Your assistance in this matter would be most welcome! |
| Q06, Q08 Ende | 8100805 | Eure Stadt wird immer beeindruckender. | Your Town is growing more and more impressive. |
| Q09 Leuchtturm, während des Baus | 8101553 | Langsam nimmt dieses Bauwerk Formen an... | This edifice is starting to take shape... |
| Q10, Q12 Start | 8151190 | Ich gebe es unumwunden zu: Die Gesandten werden mit der Zeit doch recht anspruchsvoll... | I have to admit: the Envoys are beginning to become extremely demanding… |
| Q11 Große Moschee, Start | 8106050 | Welch großartige Baupläne für eine Moschee! Und bestimmt drängt es Euch, den Grundstein zu legen?! | You can demonstrate your open-mindedness to my Faith by building a Mosque! And I'm sure you are in a hurry to lay the foundation?! |
| Q11 Ende | 8106151 | Ihr habt die Moschee vollendet! Der Sultan muss unbedingt von Eurer Großtat erfahren. | You have completed the Mosque! The Sultan must hear of the great feat you have performed. |
| Q13 Ende | 8106683 | Ihr habt viel über den Orient gelernt! | You have learnt a lot about the Orient! |
| Q14 Ende | 8100802 | Ich gratuliere Euch zu dieser prächtigen Stadt! | I congratulate you on this magnificent Town! |
| Q15 Palast, während des Baus | 8101552 | Seht nur! Der Bau macht Fortschritte! | Look! The building work is progressing! |

### Allgemein und Tipps

| Wofür | Nummer | Deutsch | Englisch |
|---|---|---|---|
| Tipp Noria | 206538 | Nutzt die Kraft der Norias, um Eure Felder zu bewässern... | Use the Noria's power to irrigate your Fields... |
| Begrüßung | 8102652 | Willkommen zurück! | Welcome back! |
| Begrüßung | 8102691 | Euer Besuch wärmt das Herz eines alten Mannes! | Your visit gladdens an old man's heart! |
| Erinnerung | 8101850 | Habt Ihr Neuigkeiten für mich? | Do you have any news for me? |
| Abgabe | 8101901 | Konntet Ihr diese Angelegenheit regeln? | Did you manage to deal with this matter? |
| Dank | 8102001 | Danke - Shukran! Ihr habt dem Sultanat einen großen Dienst erwiesen. | Thank you - shukran! You have done the Sultanate a great service! |
| Abbruch | 8101951 | Ich war wohl zu voreilig... | It seems I may have been rather hasty... |
| Spruch | 8102551 | Gib, ohne dich zu erinnern, nimm, ohne zu vergessen. | Blessed are those who can give without remembering and take without forgetting. |

Zusammen 32 Zeilen. Eine Wwise-Bank mit freier Lizenz fasst 50 Zeilen in vier Sprachen.

Nicht verwenden:
- 8106001 und 8100952: Er stellt sich dort als Großwesir vor. Bei uns ist er Gouverneur, und der Großwesir ist eine andere Figur.
- Zeilen zur 1404-Kampagne (Lucius, Marie d'Artois, Northburg, Hassan ben Sahid).

Seine Zeilen sprechen vom Sultan in der dritten Person und passen deshalb zum Gouverneur, nicht zum Sultan selbst.

## Karim

Die Bank ist fertig (ID 1403272298). Eingehängt: 3a Start und Ende, 3b Start, 8 Start (7026771) und Ende, 11a Start. Nicht eingehängt: 7050030, 203781 und 7026770.

| Wofür | Nummer | AudioText | Zeile |
|---|---|---|---|
| 3a Start | 7026722 | 1404008352 | By Allah, I would be extremely grateful for your help! |
| 3a Lieferung | 7050030 | 1404008349 | Dates! Delicious dates! Who wants to try, and who wants some more? How about you? No? Very well… |
| 3a Ende | 7026731 | 1404008342 | Shukran – a million thanks! |
| 3b Start | 7026660 | 1404008333 | Please come in, Sahib! Come in! |
| 3b Dialog | 203781 | 1404008360 | You scratch my back… you know…? |
| 8 Start | 7026770 | 1404008347 | My camels are particularly noble beasts! More precious than an entire harem of temptresses! |
| 8 Karawanserei | 7026771 | 1404008348 | I built up this caravanserai with my own hands! It's my whole life! |
| 8 Ende | 7026732 | 1404008343 | I am forever in your debt! |
| 11 Start | 7026720 | 1404008350 | Could I rely on you for this matter? |

## Nomaden, Tariq Bey, Hamza

- Nomaden (Szene 4) und Hamza: vorhandene Bank der Nomaden. Szene 4 nutzt sie schon.
- Hamza spricht in den Szenen 5 und 12.
- Tariq Bey (Szenen 6, 9 und 10): vorhandene Bank der Gesandten.
- Großwesir und Sultan: noch offen. Für den Sultan gibt es 32 deutsche Aufnahmen in `ger/speech/sultan`, noch ohne Abschrift.

## Zum Bauen

1. Projekt und Skripte von `Anno1800_wwise_Project_6karim/_build` kopieren, `sel.py` mit den Nummern oben füllen.
2. Wwise 2019.2 wird gebraucht, die Bank lässt sich also nur auf einem Rechner mit Wwise bauen.
3. Russisch: Für Karim gibt es eigene russische Aufnahmen. Für Al-Zahir vor dem Bau prüfen, ob sie vorliegen, sonst die englischen nehmen.
4. Die neue Bank auch in `RequiredSoundBanks` in `assets_region.xml` eintragen, sonst bleibt sie im Orient stumm.
