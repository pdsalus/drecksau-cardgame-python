# **Drecksau**
<br>

     ZHAW PM1: Projekt 3 
<br>

## Ziel: 

- Eine Textversion des Kartenspiels "Drecksau". <br>

- **Abgabe-Deadline:** Sonntag, 11.12.2022 23:59 Uhr
<br>
<br>


## Rollen:
### Gruppe Rainbow

| Rolle      | Name & Kürzel |  |
| -----------                   | ----------- | ----------- |
| Product-Owner                 | Sigrist Loris (sigrilo1)          |
| Entwicklung & Dokumentation   | Schliewe Lisa Marie (schlilis)    |
| Entwickler                    | Salustowicz Piotr (saluspio)      |
|   **Kontakt**                 |                                   | 
|   Rolle                       | Name & Kürzel                     | E-Mail
| Product-Owner                 | Sigrist Loris (sigrilo1)| sigrilo1@students.zhaw.ch |

<br>
<br>

# ***Spielablauf  & Spielbeschrieb*** <br>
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
<br>

### **Spielregeln**
<br>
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
<br>

# ***Anforderungen und Planung*** <br> 

## Anforderungen: 
Eine Textversion des Kartenspiels "Drecksau" mit Python. <br>
**mit folgenden Spielregeln:**
<br>

- Das Spiel soll mit 2 bis 4 Spielern gespielt werden können.
- Die auf dem Tisch abgelegten Karten sollen nach jedem Zug neu angezeigt werden
- Wenn ein Spieler an der Reihe ist sollen zusätzlich seine Karten angezeigt werden 
- Jeder Spieler kann Karten aufnehmen und ablegen.
<br>

**Zusätzliche Anforderungen:**
<br>

- Nur Module / Konstrukte nutzen die in Prog1 und Prog2 durchgenommen wurden.
<br>

- Clean Code Anforderungen: Funktionen/ Methoden sollen:
  - nur eine Aufgabe erledigen
  - nur Code auf der gleichen Abstraktionsebene enthalten
  - keinen doppelten Code enthalten
  - beschreibende Namen verwenden
  - nur gewollte, auf das Minimum reduzierte, Seiteneffekte enthalten
  - maximal 4 Argumente enthalten
<br>
<br>

## **Planung: Aufgabenverteilung, Kommunikationsmedium & Termine**:
<br>

  Grundlegend haben wir folgende Organisation festgelegt:
  <br>
  
  - Kommunikationsmedium:Teamschat <br> 
  - Besprechungstermine: Meetings: 26.11.2022, 03.12.2022 <br> 
  - Schlussbesprechung: 11.12.2022

Wir haben die *Grundaufgaben* wie folgt verteilt: <br>
- Loris & Lisa stellen die Grundstruktur des Spiels bereit. <br>
- Piotr implementiert die Karten und erstellt eine zusätzliche Karte <br>

In einem nächsten Schritt haben wir noch folgende *Aufgaben* verteilt: 
  - Loris: Code Kontrolle, Debugging, Tests 
  - Lisa: Dokumentation 
  - Piotr: Testen

<br>
<br>

# ***Umsetzung***
<br>

## **Grundaufbau:**
<br>

> Beschreibungen im Code/in den Kommentaren <br>
<br>


```
Game:
  deck: dict
  running: bool

  # Setup
  reset() -> void
  setupBoardCards() -> void
  setupPlayers() -> void
  setupGameMode() -> void
  addPlayer() -> bool
  setStartingPlayer() -> void
  distributePigs() -> void


  # Play
  play() -> void
  hasWinner() -> bool
  isWinner(player=None) -> bool
  printGameEndMessage() -> void 
  printBoard() -> void
  printRuleset() -> void
  addPlayedCards(cards) -> void
  drawNewCards(amount) -> [Cards]


  # Getter/Setter
  isRunning() -> bool
  getPlayers() -> list 
  getNewCards() -> Stack
  getPlayedCards() -> Stack 

```

```
Player:
  name: String
  hand: Stack
  pigs: Stack

  makeTurn() -> void
  canMakeTurn() -> bool
  addToHand(cards) -> void
  resetPigs(amount) -> void
  shouldExecSelected() -> void


  # Getter/Setter
  getName() -> String
  getPigs() -> list
  setPigs() -> void

```

```
Card:

  getName() -> String
  getInfo(namePrefix="") -> list
  hasChildOfType(cardType) -> bool


  # Getter/Setter
  getChildren() -> Stack

```

```
ActionCard(Card):

  action(target) -> Stack
  condition(target, print_error=True) -> bool
  determineTarget(player) -> Card
  getTargetList(player) -> list

```

```
Stack:
  cards: [Card]

  shuffle(eagerness=2) -> void
  draw(amount=1) -> list
  drawOne(pos) -> Card
  drawOneOfType(cardType) -> Card
  add(card, position="end") -> void
  clear() -> void
  addNewCard(type, amount=1) -> void
  length() -> int
  getInfo() -> list


  # Getter/Setter
  getCards() -> list
  setCards() -> void

```


```
Menu:
  

  select(range) -> int
  printNestedMsg(msg, is_selected=False, Level=0) -> int
  clearConsole() -> void
  printWarning(msg:str) -> void
  printError(msg:str) -> void 

```

<br>

## **Vorgehen:** 
<br>

- ✔ Rollen festlegen
- ✔ Aufgaben verteilen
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
- [x] Zusätzliche Aktionskarte hinzufügen
- [x] Blitzdrecksau implementieren
- [x] Tests 

<br>

## Zusätzliche Überlegungen, Absprachen/Problematiken: 
<br>

- Edge-Case: Wenn nur noch 2 Karten auf dem Ablagestapel liegen und ein Spieler keine seiner Karten spielen kann und somit 3 Karten aufnehmen muss  
  [x] gelöst <br>

- Einheitlicher Weg um verschachtelten output zu printen [printNestedMsg(msg)]  
[x] gelöst <br>

- "In  einem  zweiten  Schritt,  überlegen  und implementieren Sie eine Erweiterung der Spiellogik (eine weitere Aktionskarte)".  
  [x] für Karte entschieden <br>
  [x] Karte implementiert <br>

- In der Anleitung ist " Blitzdrecksau " beschrieben, in der Variante wird mit 4 Spielkarten auf der Hand gespielt.  
  [x] Umsetzung besprochen <br> 
  [x] implementiert 
<br>

- Game als Singleton umsetzen oder als Argument weitergeben?  
  [x] besprochen <br>
<br>

- Shuffle:  Da die Karten nach einem 'Shuffle-Durchgang' noch nicht vollständig gemischt waren, lässt sich an Hand der 'eagerness' die Anzahl Shuffle Durchgänge bestimmen.  
  [x] Umsetzung besprochen <br> 
  [x] implementiert 
<br>


## Rückblick / Ausblick: Mögliche Erweiterungen / Verbesserungen
- **Rückblickend...** <br>
...lässt sich sagen, dass wir, wie wahrscheinlich jedes Team, bei jedem Projekt, gerade gegen den Schluss etwas mehr Zeit hätten gebrauchen können, für den Feinschliff und das Testing. 

- **Mögliche Verbesserungen:** <br>
     sehen wir vorallem in der Darstellung des 'Spielbrettes'. <br>
     Dies übersichtlich und funktional zu gestalten, war, durch die Einschränkungen der Module etwas schwierig.
<br>
<br>

# ***Anmerkung zur Benutzung / Bewertung***
<br>

> **Für das Programm ist mindestens die Pythonversion 3.9 nötig**
<br>

- **Zusatzkarte:** <br>
Um die Anforderungen nach der Implementation einer zusätzlichen Spielkarte zu erfüllen, haben wir, als Zusatzkarte, die "Mudstorm-Card hinzugefügt. <br>
Durch die "Mudstorm-Card" haben alle Schweine, die keinen Stall haben, eine 50:50 Chance dreckig zu werden.<br>
Diese Karte kann zu jedem Zeitpunkt im Spiel gespielt werden. <br>
Die Nutzung dieser Karte hat zur Folge, dass bei mehreren Spielern gleichzeitig alle Schweine dreckig werden
und somit mehrere Spieler gleichzeitig gewinnen können. <br>
Dies haben wir bei den Gewinnkonditionen dementsprechend angepasst. 

