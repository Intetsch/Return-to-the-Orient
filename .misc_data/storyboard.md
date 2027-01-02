# Das versiegelte Register: Storyboard

## Kern der Geschichte

Wadi Al Zahir war vor 400 Jahren schon einmal eine Stadt, und der Hof hat sie aus den Büchern getilgt. Der Spieler baut sie unwissentlich neu auf, stößt auf das fehlende Register und entscheidet am Ende, ob es geöffnet wird.

**Was damals geschah:** Großwesir Al Zahir legte fest, wie viele Norias das Tal verträgt, und schrieb die Brunnen den Nomaden zu. Der Hof verlangte trotzdem immer mehr Ernte. Die Brunnen versiegten, die Stadt starb. Der Hof gab den Fremden die Schuld, schloss die Grenzen und versiegelte das Register.

**Warum es heute zählt:** Das Register beweist nicht nur die alte Lüge. Es belegt auch, dass das Wasser den Nomaden gehört. Der Sultan hat dem Spieler aber das Exklusivrecht auf genau dieses Land gegeben. Die Wahrheit kostet ihn also selbst etwas.

### Figuren

| Figur | Will | Rolle |
| --- | --- | --- |
| Al-Zahir IX. | den Namen seines Ahnen reinwaschen | Gouverneur mit Titel, aber ohne Macht; führt durch das Intro |
| Karim | die Karawanserei durch die neue Zeit retten | hütet die fehlende Seite, gibt nichts ohne Gegenleistung |
| Tariq Bey | dass die Akten stimmen | ehrlicher Gesandter, entdeckt die Lücke im Archiv |
| Madame Kahina | offene Handelswege | Verbündete von außen, erklärt dem Spieler das Sultanat |
| Der Großwesir | die Reformen des Sultans vor einem Skandal schützen | Gegenspieler aus Überzeugung, nicht aus Bosheit |
| Hamza | als Nomade ernst genommen werden | altert über die Akte: Junge, Schüler, Sprecher seines Clans |

## Storyboard

Sechzehn Szenen laufen neben der bestehenden Questline. „Ab“ nennt die vorhandene Quest (Q01–Q15), nach der eine Szene startet.

```mermaid
flowchart TD
  subgraph A1["Prolog und Akt 1: Spuren im Sand (Q01 bis Q04)"]
    S1["1. Die Karte"] --> S2["2. Der trockene Schacht"] --> S3["3. Kaffee bei Karim"] --> S4["4. Die Alten schweigen"]
  end
  subgraph A2["Akt 2: Die fehlende Seite (Q05 bis Q09)"]
    S5{"5. Der Landvermesser<br/>Merker A: Nomaden im Grundbuch"} --> S6["6. Ein Jahr zu wenig"] --> S7{"7. Fels, der keiner ist<br/>Merker B: Funde bleiben im Land"} --> S8["8. Der erste Dampfer"]
  end
  subgraph A3["Akt 3: Die Stadt unter der Stadt (Q10 bis Q14)"]
    S9["9. Quarantäne"] --> S10["10. Der Grundriss"] --> S11["11. Die Seite"] --> S12["12. Der Brunnen versiegt"]
  end
  subgraph A4["Akt 4: Die Audienz (Q15)"]
    S13["13. Das Telegramm"] --> S14["14. Der Palast auf Kredit"] --> S15{"15. Die Audienz"}
  end
  S4 --> S5
  S8 --> S9
  S12 --> S13
  S15 -->|immer| E1["Register öffnen"]
  S15 -->|immer| E2["Register versiegeln"]
  S15 -->|nur mit A und B| E3["Der Großwesir öffnet es selbst"]
```

### Prolog: Der geschabte Name

| Szene | Ab | Bild | Aufgabe | Was man erfährt |
| --- | --- | --- | --- | --- |
| 1. Die Karte | Q01 | Al-Zahir IX. rollt die Karte des Sultans aus. An einer Stelle ist das Papier dünn geschabt. | Mit dem Gouverneur sprechen | Hier stand schon einmal ein Name. |

> Al-Zahir IX.: „Man hat mir einen Titel vererbt, Statthalter. Wofür, steht nirgends.“

### Akt 1: Spuren im Sand

| Szene | Ab | Bild | Aufgabe | Was man erfährt |
| --- | --- | --- | --- | --- |
| 2. Der trockene Schacht | Q03 | Beim Bau der Noria stoßen Arbeiter auf gemauerte Steine. | Drei Inschriftensteine finden | Hier stand vor Jahrhunderten schon eine Noria. |
| 3. Kaffee bei Karim | Szene 2 | Rauch, Teppiche, Kamele im Hof der Festung. | 10 t Datteln zu Madame Kahinas Hafen liefern (Wasserpfeifen gibt es erst ab 1500 Gesandten) | Die Inschrift ist eine Zahl: so viele Norias, nicht mehr. |
| 4. Die Alten schweigen | Q04 | Ein Zelt voller Leute verstummt, als der Name der Stadt fällt. | Drei Nomadengruppen bei den Zelten ansprechen | Die Nomaden nennen sie „die Stadt, die alles austrank“. |

> Karim: „Eine Hand wäscht die andere, nicht wahr …?“ (vorhandene Sprachzeile)

### Akt 2: Die fehlende Seite

| Szene | Ab | Bild | Aufgabe | Was man erfährt |
| --- | --- | --- | --- | --- |
| 5. Der Landvermesser | Q05 | Beamte schlagen Pflöcke in eine Weide. Hamzas Familie sieht zu. | **Entscheidung:** Wer steht im Grundbuch, die Nomaden oder der Spieler? | Viele Nomaden wollen gar nicht hinein, aus Angst vor Steuern und Wehrdienst. |
| 6. Ein Jahr zu wenig | Q06 | Tariq Bey sitzt nachts zwischen Aktenbergen. | Verstreute Archivbände einsammeln | Ein Jahrgang fehlt. Das Siegel darauf stammt vom Amt des Großwesirs. |
| 7. Fels, der keiner ist | Q09 | Unter dem Leuchtturm liegt behauener Stein. | Fundament fotografieren, dann **Entscheidung:** Funde behalten oder an ein Museum der Alten Welt geben | Die Stadt hatte einen großen Hafen. |
| 8. Der erste Dampfer | Szene 7 | Ein Dampfer lädt in einer Stunde, wofür Karims Karawane einen Monat braucht. | Karims Karawanserei mit Waren versorgen | Karims Familie hütet seit Generationen eine Seite aus dem Register. |

> Tariq Bey: „Ich bin kein mutiger Mann. Ich kann nur nicht falsch addieren.“

### Akt 3: Die Stadt unter der Stadt

| Szene | Ab | Bild | Aufgabe | Was man erfährt |
| --- | --- | --- | --- | --- |
| 9. Quarantäne | Q10 | Gelbe Flaggen im Hafen, Pilger warten vor der Stadt. | Krankheit eindämmen, Krankenhaus in Reichweite | Die Seuche kommt aus einem fast leeren Brunnen, nicht von den Fremden. |
| 10. Der Grundriss | Q11 | Die neuen Mauern der Großen Moschee passen genau auf alte. | Fundament auswählen | Die „einzige andere“ Moschee dieser Art stand hier. |
| 11. Die Seite | Q13 | Karim legt ein gefaltetes Pergament auf den Tisch und lässt es lange nicht los. | Seite zum Forschungsaußenposten bringen | Die ganze Wahrheit über Al Zahir, das Wasser und die Lüge des Hofes. |
| 12. Der Brunnen versiegt | Q14 | Eine Noria dreht sich, aber es kommt kein Wasser. | Zahl der Norias zehn Minuten unter einer Grenze halten | Der Spieler steht genau dort, wo der alte Hof stand. |

> Hamza, inzwischen Schüler in der Hauptstadt: „Sie haben mir das Lesen beigebracht. Jetzt lese ich, wem der Brunnen gehört.“

### Akt 4: Die Audienz

| Szene | Ab | Bild | Aufgabe | Was man erfährt |
| --- | --- | --- | --- | --- |
| 13. Das Telegramm | Szene 12 | Der Großwesir reist an, allein und ohne Gefolge. | Ihn anhören | Er kennt das Register. Er fürchtet, dass der Skandal alle Reformen mitreißt. |
| 14. Der Palast auf Kredit | Q15 | Gerüste, Gold und daneben ausländische Bankiers mit Papieren. | Palast fertigstellen | Bezahlt wird er mit geliehenem Geld. |
| 15. Die Audienz | Szene 14 | Der Sultan, der Großwesir, Karim, Tariq und Hamza in einem Saal. | **Entscheidung:** Register öffnen, versiegeln oder den Großwesir dazu bringen, es selbst zu öffnen | Die Entscheidungen aus den Szenen 5 und 7 bestimmen, ob die dritte Antwort frei ist. |
| 16. Epilog | Szene 15 | Siehe unten | Keine | Folge der Wahl |

> Großwesir: „Sie halten mich für einen Lügner. Ich halte seit dreißig Jahren ein Reich zusammen, das jede Wahrheit einzeln bezahlt.“

### Die drei Enden

|  | Register öffnen | Register versiegeln | Der Großwesir öffnet es selbst |
| --- | --- | --- | --- |
| Verfügbar | Immer | Immer | Nur wenn die Nomaden im Grundbuch stehen (Szene 5) und die Funde im Land geblieben sind (Szene 7) |
| Wasser | Die Brunnen gehen an die Nomaden | Der Spieler behält das Exklusivrecht | Nomaden und Stadt teilen das Wasser nach Al Zahirs alter Zahl |
| Dauerhafter Bonus | Zufriedenere Nomaden, ergiebigere Felder an den Norias | Mehr Sultanssiegel und Einfluss | Beide Boni, jeweils abgeschwächt |
| Preis | Weniger Gunst am Hof | Karim verkauft teurer | Der Preis wurde schon in den Szenen 5 und 7 bezahlt |
| Letztes Bild | Der Name wird in die Karte zurückgeschrieben, das Leuchtfeuer brennt für Karawane und Dampfer | Die Seite verbrennt, ein alter Nomade gießt sein Wasser in den Sand | Der Großwesir bricht sein eigenes Siegel, Hamza liest die Seite laut vor |

Das dritte Ende ist verdient, nicht zufällig: Mit dem Grundbuch und den Funden kann der Spieler zeigen, dass die Wahrheit die Reformen stützt, statt sie zu stürzen. Fehlt eine Voraussetzung, ist die Antwort sichtbar, aber gesperrt.

> Spieler: „Öffnen Sie es selbst. Dann ist es kein Skandal, sondern Ihre größte Reform.“

> Hinweis bei gesperrter Antwort: „Dem Großwesir fehlt der Beweis, dass die neue Ordnung den Menschen hier nützt.“

## Historische Entwicklungen

Am wichtigsten für die Story ist das Grundbuch: Im 19. Jahrhundert entschied im Osmanischen Reich zunehmend ein Eintrag, wem Land gehört. Euer Sultanat bleibt erfunden, die Vorbilder sind echt.

| Entwicklung | Was geschah | In der Story |
| --- | --- | --- |
| Grundbuch, ab 1847/1858 | Das [Landgesetz von 1858](https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/land-code-1858) verlangte Eintrag und Urkunde. Vielerorts ließen Mächtige das Land anderer auf sich schreiben, auch weil Bauern Wehrdienst und Steuern fürchteten. | Das Register, Szene 5 |
| Steuerpacht | Wer am meisten bot, durfte Steuern eintreiben. Die Reformen von 1839 schafften das ab, [1842 kam es zurück](https://sayistay.gov.tr/files/4157_120m5.pdf). | Eure Quest „Die Steuerpächterin“; Motiv des Großwesirs |
| Staatsschulden, 1850er bis 1881 | Erste Auslandsanleihen Mitte der 1850er, Zahlungsausfall 1875. Ab 1881 zog eine [Schuldenverwaltung der Gläubiger](https://en.wikipedia.org/wiki/Ottoman_public_debt) eigene Einnahmen ein. | Szene 14, Palast auf Kredit |
| Suezkanal und Dampfer, 1869 | Der [Kanal](https://www.cambridge.org/core/journals/international-journal-of-middle-east-studies/article/abs/hitching-a-ride-cholera-the-canal-and-quarantine/33BFE7F67077BED0B4C2C74360679A45) verkürzte Reisezeiten und Wege. | Szene 8, Karims Existenzangst |
| Cholera und Quarantäne, 1865/1866 | Cholera verbreitete sich bei der Pilgerfahrt 1865. Eine [Konferenz in Istanbul](https://ehne.fr/en/node/14164/printable/print) führte 1866 zu Quarantänestationen für Pilger. | Szene 9 |
| Streit um Altertümer, 1874/1884 | Das [Gesetz von 1884](https://ernie.uva.nl/viewer.p/21/56/object/131-253604) verbot die Ausfuhr von Funden ohne Erlaubnis des Sultans. | Szene 7, Funde behalten oder abgeben |
| Stammesschule, 1892–1907 | In der [Aşiret Mektebi](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0020743800062796) in Istanbul wurden Söhne führender Stammesfamilien zu Staatsdienern erzogen. | Hamzas Weg vom Hirtenjungen zum Sprecher |
| Studenten in Europa, ab 1826 | Ägypten schickte [44 Studenten nach Paris](https://psi427.cankaya.edu.tr/uploads/files/Silvera%2C%20First%20Egyptian%20Students%20in%20France%20under%20Muhammad%20Ali%20%281980%29.pdf). | Eure Quest „Söhne in der Fremde“ |
| Hedschasbahn, 1900–1908 | [1.465 km von Damaskus nach Medina](https://books.openedition.org/ifpo/5005), vom Sultan 1900 angeordnet. | Nur als Ausblick im Epilog: Vermesser am Horizont |

Die versiegten Norias sind dagegen eure eigene Spielmechanik, kein bestimmtes historisches Ereignis.

Stand der Recherche: Landgesetz, Schulden und Cholera habe ich auf den verlinkten Seiten nachgelesen, die übrigen Zeilen beruhen auf Suchauszügen dieser Quellen. Vor einer Veröffentlichung als Fakten (etwa in Ladebildschirmen) gegenprüfen.

## Was ich weglassen oder vorsichtig behandeln würde

- **Echte Personen und Staaten:** Kein Abdülhamid, kein Istanbul. Das Sultanat bleibt erfunden und darf Vorbilder mischen.
- **Cholera:** Die Geschichte dreht das alte Vorurteil um. Schuld ist der leergepumpte Brunnen, nicht die Pilger.
- **Religion:** Moschee, Pilger und Imam bleiben würdevoll und werden nie zur Pointe oder zum Hindernis des Fortschritts.
- **Reform gegen Tradition:** Beide Seiten bekommen gute Gründe. Der Westen ist nicht der Retter, er bringt auch Schulden und Museumsjäger.
- **Sklavenhandel und Aufstände:** Beides gehört zur Epoche, passt aber nicht in kurze Questtexte. Weglassen statt verharmlosen.

## Offene Entscheidungen

- [x] Vorteil der anderen Antwort: Szene 5 gibt 50.000, Szene 7 gibt 100.000 Münzen. Werte noch nicht im Spiel abgestimmt.
- [x] Merker für die Szenen 5 und 7 (1404005322 und 1404005323) gebaut.
- [x] Preis für das zweite Ende: unzufriedenere Nomaden statt teurerem Karim. Statt Einfluss zahlen die Gesandten mehr Steuern.
- [ ] Karims Insel: Prüfen, ob sie in alten Spielständen erscheint. Ohne sie bleibt Szene 8 stecken.
- [ ] Leylas Karawanenführer umbenennen, damit es nur einen Karim gibt.
- [x] Großwesir: eigenes Porträt (1404005354, Lord Northburg im Orient-Gewand aus 1404). Er ist nicht Al Zahir, sondern hat nur dessen Amt geerbt.
- [ ] Großwesir: Eine Stimme fehlt.

### Beim Bauen geändert

- Szene 7 und 11 sind je zwei Quests (7a Foto, 7b Entscheidung, 11a Karim, 11b Forschungsaußenposten).
- Szene 7a: Der Stein steht am Hafen, weil der Leuchtturm mit jeder Baustufe seine GUID wechselt.
- Szene 12: Eine Noria weniger als bei Beginn, zehn Minuten lang. Eine feste Grenze würde nicht zu jeder Siedlungsgröße passen.
- Szene 14: Drei Palast-Unterkünfte bauen, denn den Palast selbst verlangt schon Q15.
- Al-Zahirs Gruß aus dem Intro („viel voneinander lernen“) kehrt in Szene 1 und in allen drei Epilogen wieder.

## Technische Umsetzung

Alle Szenen sind gebaut. Im Spiel getestet ist bisher nur der Merker. Die Vorlagen stehen in der Vanilla-`assets.xml` (`/mnt/E/RDA/Anno1800RDAs/data/config/export/main/asset/assets.xml`, fast 300 MB: nur per grep oder Python durchsuchen).

| Vorlage | GUID | Wofür |
| --- | --- | --- |
| „Player commissioned Jenny“ | 137123 | Merker (`FeatureUnlock`), wird nur durch eine Aktion freigeschaltet |
| Skyline Tower, Quest 15 | 137107 | Entscheidung setzt den Merker (`ActionUnlockAsset`) |
| Skyline Tower, Quest 16 | 137125 | Spätere Entscheidung fragt den Merker ab (`RequiredUnlock`) |
| Angereb, letzte Verhandlung | 124560 | Finale mit drei Ausgängen, einer davon gesperrt |

**Regeln**

- Eigene Questline neben Q01–Q15. Deren GUIDs und Reihenfolge bleiben unverändert.
- Szenen starten per `ConditionQuestState` (`Reached`) nach der Quest in der Spalte „Ab“.
- Jede Frage braucht mindestens eine Antwort ohne Sperre, sonst steckt der Spieler fest.
- Jeder Ausgang des Finales startet seine Folgequest per `ActionStartQuest`.
- Tipps als `TutorialQuest`, wie in New Horizons.
- Bewohnerquests kommen zufällig und dürfen keine Voraussetzung sein.
- Vor jeder neuen GUID prüfen, dass sie im Repo frei ist.

**Merker setzen** (Aktion an der Antwort in Szene 5 oder 7)

```xml
<Item>
  <Action>
    <Template>ActionUnlockAsset</Template>
    <Values>
      <Action />
      <ActionUnlockAsset>
        <UnlockAssets>
          <Item><Asset>GUID_MERKER</Asset></Item>
        </UnlockAssets>
      </ActionUnlockAsset>
    </Values>
  </Action>
</Item>
```

**Merker abfragen** (dritte Antwort in Szene 15)

```xml
<ConditionDecisionOption>
  <DecisionOptionText>GUID_ANTWORT</DecisionOptionText>
  <UnlockRequirements>
    <Item><RequiredUnlock>GUID_MERKER_A</RequiredUnlock></Item>
    <Item><RequiredUnlock>GUID_MERKER_B</RequiredUnlock></Item>
  </UnlockRequirements>
  <UnlockInfotipDescription>GUID_HINWEIS</UnlockInfotipDescription>
</ConditionDecisionOption>
```

**Reihenfolge beim Bauen**

1. Techniktest: eine Entscheidung, ein Merker, eine zweite Entscheidung mit gesperrter Antwort. Auch Speichern und Laden dazwischen testen.
2. Prolog und Akt 1 plus Tipps.
3. Akt 2 bis 4 zusammen.

Quest per Konsole starten: `ts.Quests.StartQuestForCurrentPlayerNet(GUID)`