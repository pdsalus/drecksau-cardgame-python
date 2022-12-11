# Drecksau
<br>

> ZHAW PM1: Projekt 3 
<br>

## Ziel: <br>
Eine Textversion des Kartenspiels "Drecksau". 
<br>

**Abgabe-Deadline:** Sonntag, 11.12.2022 23:59 Uhr
<br>

## Rollen:
</br>

| Rolle      | Name & Kürzel |  |
| -----------                   | ----------- | ----------- |
| Product-Owner                 | Sigrist Loris (sigrilo1)          |
| Entwicklung & Dokumentation   | Schliewe Lisa Marie (schlilis)    |
| Entwickler                    | Salustowicz Piotr (saluspio)      |
|   **Kontakt**                 |                                   | 
| Product-Owner                 | Sigrist Loris (sigrilo1)| sigrilo1@students.zhaw.ch |
</br>



# Spielablauf  & Spielbeschrieb
<br>

### **Spielkarten**
<br>

-  **12 doppelseitige Schweinekarten** <br>
Sauberschwein/Drecksau<br>
- **21 Matschkarten** <br> 
damit wird ein eigenes Schwein zur Dreckssau (eine Schweinekarte gedreht) <br>
- **4 Regenkarten** <br> 
es werden alle ausliegenden Drecksäue (ohne Stall) wieder sauber – auch die eigenen! <br>
- **9 Stallkarten** <br> 
Kann an ein beliebiges eigenes Schwein angelegt werden um dieses vor der Regenkarte zu schützen. Schützt aber nicht vor der Bauer-schrubbt-die-Sau-Karte <br>
- **4 Blitzkarten** <br>
verbrennt einen Stall eines Mitspielers. Der ausgewählte Stall kommt zusammen mit der Blitzkarte auf den Ablagestapel (entfernt auch die Bauer ärger dich Karte eines Stalles) <br>
- **4 Blitzableiterkarten** <br>
kann an einen Stall angelegt werden und schützt diesen vor der Blitzkarte <br>
- **8 Bauer-schrubbt-die-Sau-Karten** <br>
hiermit kann man eine beliebige Drecksau eines Mitspielers wieder sauber schrubben <br>
- **4 Bauer-ärger-dich-Karten** <br>
kann an Stall in dem eine Drecksau ist, angelegt werden und blockt die Bauer-schrubbt-die-Sau-Karte ab <br>
<br> 

### **Spielregeln**
- Jeder Spieler erhält Schweinekarten.
  - Bei 2 Spielern: jeder 5 Karten. Bei 3 Spielern: jeder 4 Karten. Bei 4 Spielern: jeder 3 Karten.

- Jeder Spieler erhält 3 Spielkarten.
  - Der Rest der Spielkarten bildet den Nachziehstapel.

- Jeder Spieler hat 2 Möglichkeiten: <br>
  - Entweder er legt eine seiner Spielkarten an eine seiner Schweinekarten an. Dies geht bei den Karten: Stall, Blitzableiter, Bauer-ärger-dich 
  - Oder er legt die Karte offen neben den Nachziehstapel. Dies geht bei den Karten: Matsch, Regen, Blitz, Bauer-schrubbt-die Sau <br> <br>

- Der Spieler **darf** die Aktion der Karte ausführen, oder aber die Karte ungenutzt auf den Ablagestapel legen. <br>
- Anschliessend zieht der Spieler eine Karte vom Nachziehstapel. 
- Wenn der Spieler keine Karte ausspielen kann (zB 3 Blitzableiterkarten auf der Hand aber kein eigener Stall) darf er die Karten zeigen und alle auf den Ablagestapel legen und 3 neue Karten nachziehen. <br>
Dies gilt als Zug - d.h. Dann ist der nächste Spieler dran. 
- Gewinner ist: wer zuerst alle Sauberschweine zu Dreckssäuen gemacht hat. 

<br>


# Anforderungen, Planung und Umsetzung
<br> 

## Anforderungen: 
Eine Textversion des Kartenspiels "Drecksau" mit Python. <br>
**mit folgenden Spielregeln:**
</br>

- Das Spiel soll mit 2 bis 4 Spielern gespielt werden können.
- Die auf dem Tisch abgelegten Karten sollen nach jedem Zug neu angezeigt werden
- Wenn ein Spieler an der Reihe ist sollen zusätzlich seine Karten angezeigt werden 
- Jeder Spieler kann Karten aufnehmen und ablegen.
<br>

**Zusätzliche Anforderungen:**
<br>

- Nur Module / Konstrukte nutzen die in Prog1 und Prog2 durchgenommen wurden.
<br>

- **Clean Code Anforderungen:** Funktionen/ Methoden sollen: <br>
  - kurz sein
  - nur eine Aufgabe erledigen
  - nur Code auf der gleichen Abstraktionsebene enthalten
  - keinen doppelten Code enthalten
  - beschreibende Namen verwenden
  - nur gewollte, auf das Minimum reduzierte, Seiteneffekte enthalten
  - maximal 4 Argumente enthalten
</br>
</br>

## **Verantwortlichkeiten, Kommunikationsmedium & Termine**:
Wir haben die **Aufgaben** wie folgt verteilt: <br>
- Loris & Lisa stellen die Grundstruktur des Spiels bereit. 
- Piotr implementiert die Karten und ertellt eine zusätzliche Karte

<br>

**Kommunikationsmedium:** Teamschat <br> 
**Besprechungstermine:** Meetings: 26.11.2022, 03.12.2022 <br> 
**Schlussbesprechung:** 11.12.2022
<br> 

## **Grundaufbau**
<br>

```
Game:
  players: [Player]
  currentPlayer: int
  new_cards: Stack
  played_cards: Stack
  deck: dict
  running: bool

  # Setup
  reset() -> void
  addPlayer() -> bool
  setStartingPlayer() -> void

  # Play
  play() -> void
  hasWinner() -> bool
  printBoard() -> void
  printRuleset() -> void

  # Getter/Setter
  isRunning() -> bool

```

```
Player:
  name: String
  hand: Stack
  pigs: Stack

  makeTurn() -> void
  canMakeTurn() -> void

```

```
Card:
  type: string
  game: Game
  children: Stack

  execute() -> bool
  action(Card) -> None
  condition(Card) -> String
  determineTarget() -> Card

```

```
Stack:
  cards: [Card]

  shuffle() -> void
  draw(amount) -> void
  view() -> void
```
</br>

## **Vorgehen:** 
</br>

- ✔ Rollen festlegen
- ✔ Grundklassen erstellt 
  - [x] Menu
  - [x] Game 
  - [x] Player
  - [x] Card
- ✔ Karten hinzufügen
  - [x] Schweinekarten
  - [x] Matschkarten
  - [x] Regenkarte
  - [x] Stallkarte
  - [x] Blitzkarte
  - [x] Blitzableiterkarte
  - [x] Bauer-schrubbt-die-Sau-Karte
  - [x] Bauer-ärger-dich-Karte
- [x] Funktionen erfüllt?
- [ ] Zusätzliche Aktionskarte hinzufügen
- [ ] Blitzdrecksau implementieren
- [ ] Tests 



<br>

## Zusätzliche Überlegungen, Absprachen und Problematiken: 
<br>

- Edge-Case: Wenn nur noch 2 Karten auf dem Ablagestapel liegen und ein Spieler keine seiner Karten spielen kann und somit 3 Karten aufnehmen muss 
<br>
[ ] gelöst
<br>
- Einheitlicher Weg um verschachtelten output zu printen [printNestedMsg(msg)] 
<br>
- "In  einem  zweiten  Schritt,  überlegen  und implementieren Sie eine Erweiterung der Spiellogik (eine weitere Aktionskarte)". <br>
[x] für Karte entschieden [ ] Karte implementiert 
<br>
- In der Anleitung ist " Blitzdrecksau " beschrieben, in der Variante wird mit 4 Spielkarten auf der Hand gespielt. <br>
[x] Umsetzung besprochen [ ] implementiert 
<br>
- Matschkarte: "Der Spieler ruft laut „Drecksau!“". Machen wir da auch einen "Ausruf" draus? <br>
[ ] entschieden [ ] implementiert 
- Game als Singleton umsetzen oder als Argument weitergeben? <br>
[ ] besprochen 
<br>
- shuffle 

## Rückblick / Ausblick: Mögliche Erweiterungen / Verbesserungen
- Rückblickend... <br>
...lässt sich sagen, dass wir, wie wahrscheinlich jedes Team, bei jedem Projekt, gerade gegen den Schluss etwas mehr Zeit hätten gebrauchen können. 
<br>

# Anmerkung zur Benutzung / Bewertung 
<br>

> **Für das Programm ist mindestens die Pythonversion 3.9 nötig**
<br>
- **Zusatzkarte:** <br>
Um die Anforderungen nach der Implementation einer zusätzlichen Spielkarte zu erfüllen, haben wir, als Zusatzkarte, die "Mudstorm-Card hinzugefügt. <br>
Durch die "Mudstorm-Card" haben alle Schweine, die keinen Stall haben, eine 50:50 Chance dreckig zu werden. Diese Karte kann zu jedem Zeitpunkt gespielt werden. <br>
Die Nutzung dieser Karte hat zur Folge, dass bei mehreren Spielern gleichzeitig alle Schweine dreckig werden
und somit mehrere Spieler gleichzeitig gewinnen können. <br>
Dies haben wir bei den Gewinnkonditionen dementsprechend angepasst. 

