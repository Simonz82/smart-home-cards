# 🤖 Card Robot aspirapolvere (`shc-vacuum-card`)

> **Nuova - feedback benvenuto.** Provata con entità simulate (stati, pulsanti, errore, usura): se la usi con il tuo robot scrivimi com'è andata (issue o discussione su GitHub) e la sistemo.

<p align="center"><img src="screenshot/galleria/robot-aspirapolvere.gif" width="360" alt="Card robot aspirapolvere"></p>

Una card per il tuo robot aspirapolvere: vedi se sta pulendo o è in carica, quanta batteria ha, e lo comandi con i pulsanti. Funziona con **qualunque robot che in Home Assistant diventi un'entità `vacuum.…`** (Roborock, Dreame, Xiaomi, Ecovacs, iRobot Roomba, Neato, Tuya e tutti gli altri).

## Cosa vedi

- **Il disegno animato**: durante la pulizia il robot gira per la stanza, la spazzola ruota e la polvere viene risucchiata; quando è in base si ferma accanto alla stazione di ricarica (il LED della base lampeggia di verde); quando torna alla base si muove verso di lei; se c'è un errore il contorno e il LED diventano rossi.
- **Lo stato** (in alto): *In pulizia*, *In base*, *Torna alla base*, *In pausa*, *Fermo*, *Errore*.
- **La batteria**: una barra che diventa gialla sotto il 30 % e rossa sotto il 15 % (e lampeggia se il robot non è in base).
- **Le righe di dettaglio**: potenza di aspirazione, area pulita, durata della pulizia, spazzola principale, spazzola laterale, filtro. Le righe senza dato non compaiono.

## I pulsanti

I pulsanti compaiono **solo se il tuo robot li sa fare** (la card legge le funzioni che il robot dichiara):

| Pulsante | Cosa fa |
|---|---|
| **Avvia** / **Pausa** / **Riprendi** | avvia la pulizia; durante la pulizia diventa *Pausa*; da fermo in pausa diventa *Riprendi* |
| **Stop** | ferma il robot (compare quando sta lavorando o è in pausa) |
| **Base** | lo manda a ricaricarsi |
| **Trova** | il robot suona, così scopri dov'è finito |
| **Punto** | pulisce solo un punto (compare quando è fermo, in pausa o in base) |
| **Mappa** | mostra la mappa (solo se indichi `camera_entity`) |
| **Quiet / Balanced / Turbo / Max...** | la potenza di aspirazione: sono i livelli che dichiara il tuo robot, quello attivo è azzurro |

Toccando il disegno si apre la scheda completa dell'entità. Il pulsante ℹ mostra tutti i dettagli, il pulsante grafico lo storico di batteria / area / durata.

## Come installarla (passo passo)

1. Controlla che il robot sia in Home Assistant: **Impostazioni → Dispositivi e servizi** e cerca il robot. Se non c'è, aggiungi l'integrazione della tua marca.
2. Trova il nome dell'entità: **Strumenti per sviluppatori → Stati**, scrivi `vacuum.` nel filtro. Il nome è del tipo `vacuum.il_mio_robot`.
3. Nella tua dashboard: **Modifica → Aggiungi card → cerca "Robot aspirapolvere"**. Si apre l'editor: scegli il robot dall'elenco e, se vuoi, i sensori facoltativi. Non devi scrivere nulla a mano.
4. Se preferisci scrivere la configurazione, usa l'esempio qui sotto.

## Esempio minimo

```yaml
type: custom:shc-vacuum-card
entity: vacuum.il_mio_robot
```

Questo basta: nome, stato, pulsanti e potenza di aspirazione vengono dal robot. La **batteria** viene cercata da sola: prima tra i sensori "batteria" dello stesso dispositivo, poi nell'attributo `battery_level` del robot.

## Esempio completo

```yaml
type: custom:shc-vacuum-card
name: Robot salotto
entity: vacuum.il_mio_robot
battery_entity: sensor.il_mio_robot_batteria     # se non viene trovata da sola
area_entity: sensor.il_mio_robot_area_pulita     # facoltativo (m²)
time_entity: sensor.il_mio_robot_durata_pulizia  # facoltativo (min)
main_brush_entity: sensor.il_mio_robot_spazzola_principale   # facoltativo (% o ore rimaste)
side_brush_entity: sensor.il_mio_robot_spazzola_laterale     # facoltativo
filter_entity: sensor.il_mio_robot_filtro                    # facoltativo
camera_entity: image.il_mio_robot_mappa          # facoltativo: camera o image con la mappa
wear_low: 10         # avviso se l'usura in % scende sotto il 10 %
wear_low_hours: 5    # avviso se le ore rimaste scendono sotto 5
```

I sensori di area, durata, spazzole e filtro li crea l'integrazione del tuo robot (alcuni sono disattivati di default: li attivi da Impostazioni → Dispositivi → il tuo robot → entità). Quando una spazzola o il filtro scendono sotto la soglia, la riga diventa rossa e in fondo alla card compare "Da sostituire o pulire: ...".

## Opzioni

| Campo | Obbligatorio | Default | Descrizione |
|---|---|---|---|
| `entity` | **Sì** | - | Il robot (`vacuum.…`) |
| `name`, `icon` | No | Robot aspirapolvere, `mdi:robot-vacuum` | Nome e icona del chip |
| `battery_entity` | No | trovata da sola | Sensore batteria (%) |
| `area_entity` | No | - | Sensore area pulita |
| `time_entity` | No | - | Sensore durata della pulizia |
| `main_brush_entity`, `side_brush_entity`, `filter_entity` | No | - | Sensori di usura (% oppure ore rimaste) |
| `wear_low` | No | `10` | Soglia % dell'avviso di sostituzione |
| `wear_low_hours` | No | `5` | Soglia in ore, per i sensori che contano le ore rimaste |
| `camera_entity` | No | - | Camera o image con la mappa: compare il pulsante **Mappa** |
| `automation_entity`, `automation_entities` | No | - | Automazioni con un interruttore nelle Impostazioni (⚙), come nella card UPS |
| `layout`, `layout_entity` | No | centrato | Layout `classico` o `centrato` |

Testi in italiano, inglese e olandese; c'è l'editor visuale.

## Se qualcosa non funziona

- **Non compare un pulsante**: il tuo robot non dichiara quella funzione in Home Assistant (succede per "Punto" e "Pausa" su alcune marche). Provalo da Strumenti per sviluppatori → Azioni.
- **La batteria è un trattino**: indica a mano `battery_entity` con il sensore batteria del robot.
- **Una riga non compare**: non hai indicato quel sensore, oppure non esiste per il tuo modello.
- **La potenza di aspirazione non si vede**: il tuo robot non espone `fan_speed_list`.
- Dopo l'aggiornamento della card da HACS premi **Ctrl+F5** nel browser.

Hai un robot con comandi particolari (stanze, mappa a zone, modalità lavaggio)? Dimmi marca e integrazione in una discussione e vedo cosa aggiungere.
