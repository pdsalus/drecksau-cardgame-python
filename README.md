# Projekt: Drecksau


## Ziel: <br>
Eine Textversion des Kartenspiels "Drecksau".



## Rollen:


| Rolle      | Kürzel | E-Mail |
| -----------                   | ----------- | ----------- |
| Product-Owner                 | Title       |  Email      |
| Entwicklung & Dokumentation   | Text        |  Email      |
| Entwickler                    | Title       |  Email      |
|   **Kontakt**   |       |
| Product-Owner                 |  xy         | Email       |


 ## Abgabe-Deadline: 
Sonntag, 11.12.2022 23:59 Uhr

<br>

# Anforderungen: 
Eine Textversion des Kartenspiels "Drecksau". <br>
**mit folgenden Spielregeln:**
- Das Spiel soll mit 2 bis 4 Spielern gespielt werden können.
- Die auf dem Tisch abgelegten Karten sollen nach jedem Zug neu angezeigt werden
- Wenn ein Spieler an der Reihe ist sollen zusätzlich seine Karten angezeigt werden 
- Jeder Spieler kann Karten aufnehmen und ablegen.
<br>

**Zusätzliche Anforderungen:**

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

# Spielablauf
- Jeder Spieler erhält Schweinekarten. <br>
  - Bei 2 Spielern: jeder 5 Karten. Bei 3 Spielern: jeder 4 Karten. Bei 4 Spielern: jeder 3 Karten.

- Jeder Spieler erhält 3 Spielkarten. <br>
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

### Spielkarten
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

## Verantwortlichkeiten, Kommunikationsmedium und Terminabsprachen:
Wir haben die **Aufgaben** wie folgt verteilt: <br>
**Loris:**  <br>
**Piotr:** <br>
**Lisa:**  <br>

**Kommunikationsmedium:** Teamschat <br> 
**Besprechungstermine:** Meetings: 26.11.2022 <br> 
**Schlussbesprechung:** 
<br> 
<br> 


## Aufbau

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



## Vorgehen: 

- ✔ Rollen festlegen
- ✔ 

```yml

```


- ✔ 
- ✔ 
- ✔ 
- ✔ :
  - [x]
<br>
<br>

## Zusätzliche Überlegungen, Absprachen und Problematiken: 
<br>

- Edge Case zwei Karten auf Aufnahmestapel -> Spieler kann keine seiner Karten spielen und muss somit drei aufnehmen...
- Einheitlicher Weg um verschachtelten output zu printen [printNestedMsg(msg)] 
- !! "In  einem  zweiten  Schritt,  überlegen  und implementieren Sie eine Erweiterung der Spiellogik (eine weitere Aktionskarte)".



- In der Anleitung ist " Blitzdrecksau " beschrieben, in der Variante wird mit 4 Spielkarten auf der Hand gespielt. <br>
Wollen wir dies ebenfalls implementieren? Also eine variable Spielkartenanzahl?
- Es wird im Uhrzeigersinn gespielt, die kleinste Drecksau beginnt. Wer an der Reihe ist, spielt eine seiner Handkarten aus. <br>
Wollen wir eine Alterabfrage einbauen? 😅
- Matschkarte: "Der Spieler ruft laut „Drecksau!“". Machen wir da auch einen "Ausruf" draus?
- Game als Singleton umsetzen oder als Argument weitergeben?

<br>

> # Hinweise für Bewertung: <br>

<br> 










