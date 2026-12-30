# 🧺 Card Elettrodomestici (`shc-appliance-clone-card`)

Una card, undici "disegni" diversi: lavastoviglie, lavatrice, asciugatrice, forno, TV, scaldabagno, frigorifero, friggitrice ad aria, microonde, piastra e piano a induzione. Cambia solo il campo `artwork` — tutto il resto del comportamento è identico.

| | Chiaro | Scuro |
|---|---|---|
| **Lavatrice** | ![Lavatrice](screenshot/elettrodomestici-lavatrice.png) | ![Lavatrice scuro](screenshot/elettrodomestici-lavatrice-dark.png) |
| **Lavastoviglie** | ![Lavastoviglie](screenshot/elettrodomestici-lavastoviglie.png) | ![Lavastoviglie scuro](screenshot/elettrodomestici-lavastoviglie-dark.png) |
| **Asciugatrice** | ![Asciugatrice](screenshot/elettrodomestici-asciugatrice.png) | ![Asciugatrice scuro](screenshot/elettrodomestici-asciugatrice-dark.png) |
| **Forno** | ![Forno](screenshot/elettrodomestici-forno.png) | ![Forno scuro](screenshot/elettrodomestici-forno-dark.png) |
| **TV** | ![TV](screenshot/elettrodomestici-tv.png) | ![TV scuro](screenshot/elettrodomestici-tv-dark.png) |


> 🎞️ **Le immagini degli elettrodomestici sono animate**, come una GIF: il cestello gira, l'acqua si muove e i colori cambiano in base allo stato (in funzione, in pausa, finito). Le schermate sono foto ferme di un istante.

## Cosa ti serve prima di iniziare

Un modo per misurare quanti **Watt** sta assorbendo l'elettrodomestico in questo momento — cioè una presa intelligente con misurazione di potenza (Shelly Plug S, Sonoff S31/POWR3, TP-Link Kasa KP115, ecc.) collegata via qualsiasi integrazione HA, oppure un misuratore di potenza per elettrodomestici già cablati (es. un contatore su una linea dedicata). Da lì in poi Home Assistant deve esporre un `sensor` in Watt: quello è il `power_entity`, l'unico campo obbligatorio.

**Senza presa con misura dei Watt?** Va bene lo stesso se l'elettrodomestico è "domotico" (lavastoviglie, asciugatrice, forno smart...) e ha un'entità di stato: metti solo `live.state_entity` (con `state_map`) e lascia vuoto `power_entity`. La banda "Potenza attuale" in basso non compare.

> Nella mia installazione uso prese **SONOFF S60TPF** (misurano sia Watt istantanei che kWh cumulati, integrate via eWeLink/Sonoff LAN o Zigbee a seconda del modello) — se vuoi partire da un prodotto concreto invece di scegliere alla cieca, è quello che uso io su tutti gli elettrodomestici di questa guida.

## 🚀 Metodo veloce: usa i miei package originali

Invece di costruire tutto da zero seguendo il resto della guida, puoi partire direttamente dal **package completo che uso io** — stessa logica, stessi helper, stesse automazioni di notifica (push/Alexa/Telegram), già pronto, con solo poche righe da cambiare in cima al file:

| Elettrodomestico | File |
|---|---|
| Lavatrice | [`packages/centro_controllo_lavatrice.yaml`](../packages/centro_controllo_lavatrice.yaml) |
| Lavastoviglie | [`packages/centro_controllo_lavastoviglie.yaml`](../packages/centro_controllo_lavastoviglie.yaml) |
| Asciugatrice | [`packages/centro_controllo_asciugatrice.yaml`](../packages/centro_controllo_asciugatrice.yaml) |
| Forno | [`packages/centro_controllo_forno.yaml`](../packages/centro_controllo_forno.yaml) |
| TV | [`packages/centro_controllo_tv.yaml`](../packages/centro_controllo_tv.yaml) |
| Frigorifero | [`packages/frigo.yaml`](../packages/frigo.yaml) (vedi [Frigorifero](#-frigorifero-non-smart-solo-presa)) |

**Istruzioni:**

1. Copia il file dell'elettrodomestico che ti interessa dentro `/config/packages/` (richiede i [Packages](https://www.home-assistant.io/docs/configuration/packages/) attivi — una tantum, `homeassistant: packages: !include_dir_named packages` in `configuration.yaml`).
2. Apri il file: in cima trovi il blocco **`IMPOSTAZIONI PACKAGE`** (poche righe). È l'unica parte da modificare:
   - `Sensore Consumo Elettrodomestici` → il TUO sensore di potenza in Watt (es. `sensor.la_tua_lavatrice_power`)
   - `Switch Power Elettrodomestici` → uno switch reale solo se vuoi poter togliere corrente da remoto, altrimenti lascialo com'è
   - Alexa: i dispositivi Alexa non si scrivono più nel file: si scelgono dagli interruttori **Alexa Salone / Bagno / Cameretta / Camera** nell'ingranaggio della card (vedi [centro-notifiche.md](centro-notifiche.md#scegliere-su-quali-alexa-annunciare))
   - `Device per notifica push` → i TUOI `notify.mobile_app_xxx` (uno o più)
3. Cerca `xxx` nel file (Ctrl+F): se qualche riga non è già stata compilata, è lì che manca un tuo valore.
4. Riavvia Home Assistant (i package si caricano solo al riavvio).
5. Aggiungi la card alla dashboard con la configurazione minima o completa più sotto in questa guida.

**Hai più di un elettrodomestico dello stesso tipo?** Duplica il file, rinominalo, e nel nuovo file sostituisci ogni ricorrenza del numero finale (es. `_1` → `_6`) con Trova e sostituisci — tutti i nomi interni (sensori, helper, automazioni) sono numerati così apposta, per evitare collisioni tra un elettrodomestico e l'altro.

Il resto di questa guida spiega **come funziona** ogni campo, utile se vuoi capire il file prima di usarlo, personalizzarlo oltre le poche righe in cima, o costruire qualcosa di completamente tuo invece di partire dal mio.

## Configurazione minima (funzionante da subito)

```yaml
type: custom:shc-appliance-clone-card
name: Lavatrice
artwork: washer          # dishwasher | washer | dryer | oven | tv | fridge | boiler | fritzbox | server | proxmox | nas | energy | ups
power_entity: sensor.mia_lavatrice_power
threshold_run: 5         # sopra questi Watt = "in funzione"
threshold_standby: 1     # sopra questi Watt (ma sotto threshold_run) = "in standby", sotto = "spenta"
max_power: 2200          # Watt massimi della barra di potenza (solo estetico)
```

Con solo questo, la card mostra: nome, disegno scelto, badge di stato (In funzione / Standby / Spenta) calcolato dalle soglie, e la barra di potenza in tempo reale.

## 🖊️ Editor visuale (senza YAML)

Non serve scrivere configurazione a mano: "Aggiungi card" → cerca **"Elettrodomestico"** → scegli il tipo (Lavatrice/Asciugatrice/Lavastoviglie/Forno/TV), se è domotico o solo una presa, e compila i campi — ogni entità si cerca per nome, con anteprima. Lo stesso editor si apre anche per modificare una card già aggiunta (pulsante "⋮" sulla card in modalità modifica → "Edit"). In fondo trovi anche la sezione "Storici" per creare gli helper kWh/costo senza YAML — vedi più sotto.

![Editor elettrodomestico](screenshot/editor-elettrodomestici.png)

⚠️ **Non scrive `settings_sections` / `actions`**: sono elenchi troppo complessi per un editor a campi. Senza quelli, l'icona ⚙️ sulla card si apre ma mostra solo "Nessuna impostazione configurata" — non è un errore, è normale finché non li aggiungi a mano dal blocco YAML qui sotto (o dal paragrafo "🚀 Metodo veloce" in cima alla guida).

Per un tipo **domotico** (es. TV) compaiono anche i campi di stato/programma nativo:

![Editor elettrodomestico, TV domotica](screenshot/editor-elettrodomestici-tv.png)

## Campo per campo

| Campo | Obbligatorio | Default | Descrizione |
|---|---|---|---|
| `power_entity` | **Sì**, se manca `live.state_entity` | — | `sensor` in Watt che misura l'assorbimento attuale. Se è vuoto o l'entità non esiste, la banda della potenza non compare e lo stato viene solo da `live.state_entity` |
| `name` | No | `"Elettrodomestico"` | Nome mostrato in alto |
| `artwork` | No | `"dishwasher"` | Disegno (novità 1.20.0: `pellet`, `printer3d`, `battery`, `watermeter`, `pool`, `blind`, `xmastree`, `console`, vedi README): `dishwasher`, `washer`, `dryer`, `oven`, `tv`, `fridge`, `boiler` (anche `fritzbox`/`server`/`proxmox`/`nas`/`energy`/`ups`, condivisi con le altre card) |
| `image` | No | — | Una tua immagine fissa (percorso `/local/...` o URL) al posto del disegno animato |
| `image_off` | No | — | Immagine (anche GIF) quando l'apparecchio è **spento** (1.37.0). Anche dall'editor: "Immagine quando è spento" |
| `image_on` | No | — | Immagine (anche GIF animata) quando l'apparecchio è **acceso**, cioè in funzione o in standby (1.37.0) |
| `threshold_run` | No | `5` | Soglia in Watt sopra cui è "in funzione" |
| `threshold_standby` | No | `1` | Soglia in Watt sopra cui è "in standby" (sotto è "spenta") |
| `max_power` | No | `2200` | Fondo scala della barra di potenza |
| `hide_power` | No | `false` | `true` nasconde la banda della potenza anche se il sensore c'è (anche dall'editor: "Nascondi la banda della potenza") |
| `power_label` | No | `"Potenza attuale"` | Etichetta sopra la barra di potenza |
| `power_unit` | No | `"W"` | Unità mostrata |
| `power_decimals` | No | `0` | Decimali mostrati sulla potenza |
| `room` | No | — | Sottotitolo (es. "Cucina") |
| `label` | No | — | Etichetta d'angolo, utile per marcare una card "di prova" |
| `state_map` | No | vedi sotto | Rimappa gli stati grezzi di un `live.state_entity` in stato/etichetta della card |
| `settings_sections` | No | `[]` | Contenuto del popup ⚙️ — vedi [settings-sections.md](settings-sections.md) |
| `warn_entities` | No | `[]` | Avvisi lampeggianti (es. "Sale in esaurimento") — vedi sotto |
| `notif_center_path` | No | — | Percorso di una tua pagina Lovelace condivisa dove centralizzi le impostazioni Alexa di più card. Senza questo campo il pulsante megafono resta **nascosto** |

### `live` — stato dettagliato da un dispositivo "smart" (opzionale)

Se il tuo elettrodomestico ha un'integrazione nativa (es. Home Connect, LG ThinQ, un `media_player` per la TV) invece del solo misuratore di potenza, puoi collegare i suoi sensori per mostrare molto di più:

```yaml
live:
  state_entity: sensor.lavastoviglie_operation_state   # stato nativo del dispositivo
  progress_entity: sensor.lavastoviglie_program_progress   # % avanzamento programma
  remaining_entity: sensor.lavastoviglie_remaining_program_time
  extra:                                                # righe extra a piacere
    - entity: sensor.lavatrice_job_state
      label: Fase
      value_map:                                        # traduce i valori grezzi
        drying: Asciugatura
        cooling: Raffreddamento
      fallback_label: In corso                           # se il valore non è nella mappa
    - entity: binary_sensor.lavatrice_child_lock
      label: Blocco bambini
      boolean: true
      on_state: "on"
      on_label: Attivo
      off_label: Disattivo
    - entity: media_player.tv                            # esempio per artwork: tv
      label: Volume
      attribute: volume_level
      format: percent
```

`state_map` (se usi `live.state_entity`) traduce lo stato grezzo in uno dei 4 stati della card:

```yaml
state_map:
  playing: { mode: running, label: "IN RIPRODUZIONE" }
  paused:  { mode: standby, label: "IN PAUSA" }
  off:     { mode: off, label: "SPENTA" }
```

`mode` accetta solo: `running`, `standby`, `off`, `unavailable`.

### `warn_entities` — avvisi lampeggianti (opzionale)

```yaml
warn_entities:
  - entity: sensor.lavastoviglie_salt_nearly_empty
    on_state: present
    label: Sale in esaurimento
  - entity: sensor.lavastoviglie_door
    on_state: open
    label: Porta aperta
```

Quando una di queste entità è nello stato indicato, la card mostra la relativa etichetta in un banner di avviso.

### Riepilogo ciclo, storico e costi (opzionale, avanzato)

> **1.17.2:** senza `cycle_sensor` (e senza `side`) il riquadro "Ultimo ciclo" mostra il suggerimento "Imposta cycle_sensor e cycle_attrs per vedere l'ultimo ciclo" invece dei trattini. Esempio completo col forno più sotto in questa pagina ("Esempio: riquadro Ultimo ciclo del forno").

Questi campi mostrano l'ultimo ciclo (fine/durata/consumo/costo), i costi per periodo (oggi/ieri/mese/anno) e i cicli contati. **Non sono entità singole**: sono i **nomi degli attributi** che la card legge da un unico sensore "riepilogo", che indichi con `cycle_sensor`:

```yaml
cycle_sensor: sensor.mia_lavatrice_ciclo
cycle_attrs:
  end: terminato            # nome attributo con l'orario/stato di fine ciclo
  duration: tempo_ciclo     # nome attributo con la durata testuale (es. "1h 12m")
  energy: consumo_ciclo     # nome attributo con il consumo del ciclo (es. "0.85 kWh")
  cost: costo_ciclo         # nome attributo con il costo del ciclo (es. "0.21")
period_attrs:
  today:      { time: Oggi, cost: costo_oggi }
  yesterday:  { time: Ieri, cost: costo_ieri }
  month:      { time: Mese, cost: costo_mese }
  month_prev: { time: "Mese Precedente", cost: costo_mese_prec }
  year:       { time: Anno, cost: costo_anno }
  year_prev:  { time: "Anno Precedente", cost: costo_anno_prec }
stats:
  cycles_today: sensor.mia_lavatrice_cicli_oggi   # queste 3 SONO entità vere e proprie
  cycles_month: sensor.mia_lavatrice_cicli_mese
  cycles_year: sensor.mia_lavatrice_cicli_anno
```

Per produrre quegli attributi ti serve un **template sensor** che li calcoli, più un'automazione che salvi l'energia a inizio ciclo (presuppone che `power_entity` sia anche un accumulatore di energia, cioè che la stessa presa esponga anche un `sensor` in kWh — le prese SONOFF S60TPF che uso io lo fanno, come la maggior parte delle prese smart con misura di potenza).

Tutto questo è già scritto e pronto nei miei package originali — vedi il paragrafo "🚀 Metodo veloce" in cima a questa guida.

Per i costi per periodo (`costo_oggi`, `costo_mese`, ecc.) il modo più semplice è creare degli **helper "Contatore di utenza" (Utility Meter)** da Impostazioni → Helper, agganciati al tuo sensore di energia totale, con reset giornaliero/mensile/annuale — poi moltiplichi il loro valore per `input_number.costo_energia` in altrettanti attributi dello stesso template sensor.

`week_rows` (7 giorni × cicli/tempo/consumo/costo) ed `energy_stat_entity` seguono la stessa logica — sono avanzati, aggiungili solo se ti interessa davvero uno storico settimanale dettagliato; senza, la card funziona comunque perfettamente.

#### `week_rows` — sezione "Ultimi 7 giorni"

Senza questa chiave, nel popup **Consumi** la sezione "Ultimi 7 giorni" mostra *Nessun dato configurato*. Se usi i miei package originali gli helper esistono già (`input_text` per cicli e tempo, `input_number` per consumo e costo, uno per giorno): basta elencarli nella card. Esempio per la lavatrice (`_1`; per gli altri elettrodomestici cambia il numero finale come nel tuo package):

```yaml
week_rows:
  - day: Lunedì
    cicli: input_text.lunedi_elettrodomestici_cicli_1
    tempo: input_text.lunedi_elettrodomestici_tempo_1
    consumo: input_number.lunedi_elettrodomestici_consumo_1
    costo: input_number.lunedi_elettrodomestici_costo_1
  - day: Martedì
    cicli: input_text.martedi_elettrodomestici_cicli_1
    tempo: input_text.martedi_elettrodomestici_tempo_1
    consumo: input_number.martedi_elettrodomestici_consumo_1
    costo: input_number.martedi_elettrodomestici_costo_1
  - day: Mercoledì
    cicli: input_text.mercoledi_elettrodomestici_cicli_1
    tempo: input_text.mercoledi_elettrodomestici_tempo_1
    consumo: input_number.mercoledi_elettrodomestici_consumo_1
    costo: input_number.mercoledi_elettrodomestici_costo_1
  - day: Giovedì
    cicli: input_text.giovedi_elettrodomestici_cicli_1
    tempo: input_text.giovedi_elettrodomestici_tempo_1
    consumo: input_number.giovedi_elettrodomestici_consumo_1
    costo: input_number.giovedi_elettrodomestici_costo_1
  - day: Venerdì
    cicli: input_text.venerdi_elettrodomestici_cicli_1
    tempo: input_text.venerdi_elettrodomestici_tempo_1
    consumo: input_number.venerdi_elettrodomestici_consumo_1
    costo: input_number.venerdi_elettrodomestici_costo_1
  - day: Sabato
    cicli: input_text.sabato_elettrodomestici_cicli_1
    tempo: input_text.sabato_elettrodomestici_tempo_1
    consumo: input_number.sabato_elettrodomestici_consumo_1
    costo: input_number.sabato_elettrodomestici_costo_1
  - day: Domenica
    cicli: input_text.domenica_elettrodomestici_cicli_1
    tempo: input_text.domenica_elettrodomestici_tempo_1
    consumo: input_number.domenica_elettrodomestici_consumo_1
    costo: input_number.domenica_elettrodomestici_costo_1
```

- `day` deve essere scritto **esattamente** così, con l'accento (`Lunedì`, `Martedì`, …): la card usa il nome per riordinare le righe partendo da ieri, una riga con un nome diverso non viene mostrata.
- Ogni casella viene scritta dal package quando quel giorno finisce, quindi dopo averla configurata i dati compaiono a partire dal giorno successivo.

#### `energy_stat_entity` — grafici "Questo mese" / "Quest'anno"

Gli istogrammi (kWh al giorno e al mese) leggono le **statistiche a lungo termine** di Home Assistant per il sensore indicato (nel package: `sensor.w_kwh_elettrodomestici_1`, il sensore di integrazione kWh). Se mostrano *Nessun dato*, controlla in **Strumenti per sviluppatori → Statistiche** che il sensore compaia senza errori; un sensore appena creato inizia a produrre statistiche dopo circa un'ora.

### 📊 Storici automatici, senza scrivere nulla in YAML (alternativa più semplice)

Se non vuoi costruire un `cycle_sensor` a mano, c'è una scorciatoia pensata apposta per chi installa la card da zero: apri l'**editor visuale** della card (aggiungila alla dashboard, poi "Modifica" invece di "Modifica in YAML") e scorri fino alla sezione **Storici**. Da lì:

1. **"Crea automaticamente dal sensore di potenza"** — crea davvero un helper nativo di Home Assistant (Impostazioni → Helper → Integrazione, somma di Riemann) che trasforma il tuo sensore Watt in un sensore kWh, e lo collega alla card.
2. **"Crea helper costo"** — crea un `input_number` con la tua tariffa €/kWh (se non ne hai già uno).

Fatto questo, la card calcola da sola **Oggi / Ieri / Mese / Anno** (consumo e costo) leggendo le statistiche già salvate da Home Assistant per quel sensore — nessun `cycle_sensor`, `utility_meter` o `week_rows` da scrivere a mano. In cambio non conta i **cicli** (dal solo consumo non si distingue un ciclo dall'altro): per quello serve ancora un sensore di stato dedicato, come nella sezione sopra.

Le due strade sono alternative, non obbligatorie insieme: se la card ha già `cycle_sensor`/`period_attrs` configurati (es. i miei package originali), l'editor lo rileva e non offre i pulsanti di creazione — quella configurazione resta quella attiva.

### `reset_script` / `reset_date_entity` (opzionale)

Se aggiungi un pulsante di reset contatori nel popup Impostazioni (vedi sopra, sezione "Costi" in `settings_sections`), questi due campi collegano rispettivamente lo script da lanciare e l'entità dove salvare la data dell'ultimo reset:

```yaml
reset_script: script.reset_contatori_lavatrice
reset_date_entity: input_text.data_reset_lavatrice
```

## 🕹️ Comandi a distanza (opzionale)

Se il tuo elettrodomestico è **domotico** e accetta comandi da Home Assistant, la card può mostrare un riquadro **Comandi** sotto il riepilogo: avvio, stop, programmi, opzioni e avvio ritardato, senza andare davanti alla macchina.

| Riquadro Comandi | Popup Programmi |
|---|---|
| ![Comandi lavastoviglie](screenshot/elettrodomestici-lavastoviglie-comandi.png) | ![Programmi lavastoviglie](screenshot/elettrodomestici-lavastoviglie-programmi-dark.png) |

> **Esempio reale**: io lo uso sulla **lavastoviglie Bosch SMV4ECX21E** con l'integrazione ufficiale **Home Connect**. Con Home Connect le entità hanno già i nomi giusti (`select.<nome>_selected_program`, `select.<nome>_active_program`, `button.<nome>_stop_program`…), cambia solo il nome della tua macchina.

Cosa fa:

- **▶ Avvia**: avvia il programma scelto. Se la macchina è spenta la accende prima.
- **■ Stop**: ferma il ciclo. Serve un **secondo tocco entro 4 secondi**, per non fermarlo per sbaglio.
- **Programmi**: popup con i programmi della macchina (nomi in italiano per Home Connect: Eco 50°, Auto 45-65°, Intensivo 70°…), le **opzioni** che scegli tu (mezzo carico, VarioSpeed, igiene…) e l'**avvio ritardato** (Subito, 1 h, 2 h, 3 h, 4 h, 6 h, 8 h). A ciclo in corso programma e opzioni si cambiano solo a macchina ferma.
- **Accendi/Spegni** quando la macchina è ferma.
- Accanto a "Comandi" compare il programma scelto, ad esempio "Eco 50° · tra 3 h".
- Se sulla macchina il **controllo remoto non è attivo** (Avvio remoto di Home Connect, Smart Control di SmartThings), i pulsanti restano visibili ma disattivati, con la spiegazione di cosa fare.

C'è anche un secondo modo, per gli elettrodomestici che hanno un solo `select` con le opzioni `run`/`pause`/`stop` (ad esempio alcune asciugatrici e lavatrici SmartThings): con `machine_select` compaiono **Avvia/Riprendi**, **Pausa** e **Stop**.

> ⚠️ Per sicurezza molti elettrodomestici **non si riaccendono da remoto** dopo un blackout o se il controllo remoto è disattivato: va riattivato dal pannello della macchina. La card non può aggirarlo.

```yaml
controls:
  program_select: select.lavastoviglie_selected_program
  start_select: select.lavastoviglie_active_program
  stop_button: button.lavastoviglie_stop_program
  power_switch: switch.lavastoviglie_power
  remote_entity: binary_sensor.lavastoviglie_remote_start
  delay_entity: number.lavastoviglie_start_in_relative
  options:
    - entity: switch.lavastoviglie_vario_speed
      name: VarioSpeed (più veloce)
    - entity: switch.lavastoviglie_half_load
      name: Mezzo carico
    - entity: switch.lavastoviglie_hygiene
      name: Igiene
    - entity: switch.lavastoviglie_eco_dry
      name: Asciugatura extra
    - entity: switch.lavastoviglie_silence_on_demand
      name: Silenzio su richiesta
```

| Campo | Cosa fa |
|---|---|
| `program_select` | Programma scelto (`select`): elenco nel popup Programmi |
| `start_select` | Programma attivo (`select`): Avvia lo imposta uguale al programma scelto |
| `stop_button` | Pulsante (`button`) che ferma il ciclo |
| `machine_select` | In alternativa: `select` con `run`/`pause`/`stop` (Avvia, Pausa, Riprendi, Stop) |
| `power_switch` | Interruttore di accensione (`switch`) |
| `remote_entity` | `binary_sensor` acceso quando la macchina accetta comandi a distanza |
| `remote_hint` | Testo da mostrare quando il controllo remoto è spento |
| `delay_entity` | Avvio ritardato in secondi (`number`) |
| `delay_choices` | Ore proposte per l'avvio ritardato, default `[0, 1, 2, 3, 4, 6, 8]` |
| `options` | Interruttori delle opzioni nel popup (`entity`, `name`) |
| `program_names` | Nomi tuoi per i programmi, es. `{dishcare_dishwasher_program_eco_50: "Eco"}` |

Senza `controls` la card resta come prima, senza comandi.

### Tapparella (o altra `cover`): Apri, Stop, Chiudi

Per **comandare** una tapparella, una tenda o un cancello e non solo vederli, usa `artwork: blind` con `controls.cover_entity`. Compaiono i pulsanti **▲ Apri**, **■ Stop**, **▼ Chiudi** (solo quelli che la cover supporta) e, se la cover accetta `set_cover_position`, un **cursore della posizione** 0-100%.

```yaml
type: custom:shc-appliance-clone-card
name: Tapparella salotto
artwork: blind
level_entity: cover.tapparella_salotto
level_attribute: current_position
controls:
  cover_entity: cover.tapparella_salotto
```

La card chiama i servizi `cover.open_cover`, `cover.close_cover`, `cover.stop_cover` e `cover.set_cover_position`. `level_entity` serve solo per l'animazione del disegno (vedi sotto); `level_invert: true` se nella tua cover 100 = chiusa.

## 🧺 Samsung con LocalThings (asciugatrice, lavatrice...)

Con l'integrazione **LocalThings** (comunicazione locale con gli elettrodomestici Samsung, senza cloud) le entità sono quasi tutte `sensor`, `select`, `switch`, `binary_sensor` e `button`. La card le mostra così:

- barra di avanzamento in %, fine stimata e tempo rimanente, fase del ciclo;
- programma (con i tuoi nomi in italiano), livello e tempo di asciugatura, antipiega, avviso umidità, blocco bambini, avvio ritardato, firmware e connessione;
- allarmi **solo se presenti** (nessuna riga quando il codice è `none`/`0`);
- **Avvia / Pausa / Stop** e popup **Programmi** solo se il controllo remoto (`smart_control`) è acceso; se è spento i comandi spariscono e restano le righe di sola lettura.

Nessuna entità è scritta nel codice: scegli tu le tue nell'esempio qui sotto (i nomi sono di fantasia, sostituiscili con quelli della tua macchina).

```yaml
type: custom:shc-appliance-clone-card
name: Asciugatrice
power_entity: sensor.asciugatrice_power           # facoltativo
live:
  state_entity: sensor.asciugatrice_operation_state
  progress_entity: sensor.asciugatrice_progress
  remaining_entity: sensor.asciugatrice_remaining_time
  extra:
    - entity: sensor.asciugatrice_phase
      label: Fase
      value_map: { drying: Asciugatura, cooling: Raffreddamento }
      fallback_label: In corso
    - entity: select.asciugatrice_dry_level
      label: Livello
    - entity: sensor.asciugatrice_dry_time
      label: Tempo di asciugatura
      format: minutes            # numero di minuti -> "1 h 30 min"
      hide_values: ["0"]         # nasconde la riga con questi valori
    - entity: sensor.asciugatrice_remaining_hms
      label: Rimanente
      format: hms                # "01:30:00" -> "1 h 30 min"
      zero_label: Terminato
warn_entities:
  - entity: sensor.asciugatrice_alarm
    not_states: ["none", "0", "no_alarm"]   # avviso se il valore NON è fra questi
    label: "Allarme {state}"                 # {state} = valore dell'entità
controls:
  start_button: button.asciugatrice_start
  pause_button: button.asciugatrice_pause
  stop_button: button.asciugatrice_stop
  running_entity: binary_sensor.asciugatrice_running
  remote_entity: binary_sensor.asciugatrice_smart_control
  hide_when_remote_off: true        # senza smart_control niente comandi
  edit_while_running: true          # programma/opzioni modificabili anche a ciclo avviato
  program_select: select.asciugatrice_program
  program_names: { course_1: Cotone, course_2: Delicati }
  delay_entity: number.asciugatrice_delay
  delay_unit: h                     # il number è in ore (default: secondi)
  selects:                          # select aggiuntivi nel popup Programmi
    - entity: select.asciugatrice_dry_level
      label: Livello di asciugatura
    - entity: select.asciugatrice_dry_time
      label: Tempo di asciugatura
      names: { "30": 30 min, "60": 1 h }
  options:
    - entity: switch.asciugatrice_wrinkle_prevent
      name: Antipiega
```

Novità dei campi usati:

| Campo | Cosa fa |
|---|---|
| `live.extra[].format: minutes` / `hms` | Mostra minuti o `hh:mm:ss` come "1 h 30 min"; `zero_label` per il valore 0 |
| `live.extra[].hide_values` | Elenco di valori per cui la riga non compare |
| `warn_entities[].not_states` | Avviso quando lo stato è valido ma non fra questi valori (codici allarme); `label` accetta `{state}` |
| `controls.start_button` / `pause_button` / `stop_button` | Tre pulsanti Avvia / Pausa / Stop (`button.press`) |
| `controls.running_entity` | `binary_sensor` acceso con ciclo in corso (con `start_button`) |
| `controls.hide_when_remote_off` | Nasconde del tutto i comandi se `remote_entity` è spento |
| `controls.edit_while_running` | Toglie l'avviso "si cambia a macchina ferma" nel popup Programmi |
| `controls.delay_unit` | `h` se `delay_entity` è in ore (default secondi) |
| `controls.selects` | `select` extra nel popup Programmi (`entity`, `label`, `names`) |

## 🧊 Frigorifero non smart (solo presa)

Per un frigo "normale" basta una presa intelligente con misura dei Watt. Il disegno `artwork: fridge` mostra il frigo; al posto del riquadro "Ultimo ciclo" la nuova opzione `side` mette un pannello tutto tuo con fino a 4 righe (nome, icona, entità, formato). Funziona con qualunque artwork, non solo con il frigo.

![Frigo](screenshot/elettrodomestici-frigo-dark.png)

**Il compressore si deduce dai Watt**: il file [`packages/frigo.yaml`](../packages/frigo.yaml) crea `binary_sensor.frigo_compressore` (acceso sopra 20 W, con 10 secondi di attesa all'accensione e 2 minuti allo spegnimento per non contare i picchi) e due contatori di oggi: tempo acceso e numero di avvii. Cambia solo `sensor.frigo_power` con il tuo sensore dei Watt.

> 🔒 **Niente interruttore on/off, di proposito.** Sulla card del frigo non c'è nessun pulsante per spegnere la presa: se ci fosse, un tocco sbagliato (o una scena, o un assistente vocale) toglierebbe corrente al frigo e il cibo si rovinerebbe senza che te ne accorgi. Per questo la card legge soltanto, e anche tu non devi esporre la presa a pulsanti, scene o Alexa.

```yaml
type: custom:shc-appliance-clone-card
name: Frigo
artwork: fridge
power_entity: sensor.frigo_power
threshold_run: 20           # Watt sopra i quali il compressore e' acceso
threshold_standby: 1
max_power: 150
side:
  title: Compressore        # titolo del pannello
  rows:                     # da 1 a 4 righe
    - label: Compressore
      icon: flag            # bolt | flag | timer | euro
      entity: binary_sensor.frigo_compressore
      format: onoff
      on_label: Acceso
      off_label: Spento
    - label: Acceso oggi
      icon: timer
      entity: sensor.frigo_compressore_tempo_oggi
      format: hours
    - label: Avvii oggi
      icon: bolt
      entity: sensor.frigo_avvii_compressore_oggi
      format: count
    - label: Consumo oggi
      icon: euro
      entity: sensor.frigo_energia      # kWh di oggi della tua presa (il nome cambia con la presa)
      format: kwh
auto_stats: true
energy_stat_entity: sensor.frigo_energia
settings_sections: []
```

> **IT:** dalla 1.17.1 `auto_stats: true` non serve più: basta `energy_stat_entity` (più `cost_entity` per i costi) e il popup Consumi diventa automatico, a meno che la card abbia una configurazione avanzata (`period_attrs`, `cycle_sensor`, `week_rows`). `auto_stats: false` lo spegne.
>
> **EN:** since 1.17.1 `auto_stats: true` is no longer needed: `energy_stat_entity` (plus `cost_entity` for costs) is enough and the Consumption popup becomes automatic, unless the card has an advanced setup (`period_attrs`, `cycle_sensor`, `week_rows`). `auto_stats: false` turns it off.

## 🍟 Friggitrice, microonde, piastra e piano a induzione

Quattro disegni in più, con la stessa logica degli altri: `artwork` + `power_entity` (la presa con misura dei Watt) e, se vuoi, il riquadro `side` per temperatura, tempo residuo o livello. Se l'apparecchio non è smart, bastano i Watt: sopra `threshold_run` la card passa a "IN FUNZIONE" e il disegno si anima.

| Friggitrice ad aria | Microonde |
|---|---|
| ![Friggitrice](screenshot/elettrodomestici-friggitrice.png) | ![Microonde](screenshot/elettrodomestici-microonde.png) |
| **Piastra / bistecchiera** | **Piano a induzione** |
| ![Piastra](screenshot/elettrodomestici-piastra.png) | ![Induzione](screenshot/elettrodomestici-induzione.png) |

Nell'editor visuale compaiono nella lista dei tipi ("Friggitrice ad aria", "Microonde", "Piastra / bistecchiera", "Piano a induzione"). Nelle immagini i dati sono di esempio.

### Friggitrice ad aria (`artwork: airfryer`)

La ventola gira e la resistenza si accende quando consuma.

```yaml
type: custom:shc-appliance-clone-card
name: Friggitrice
artwork: airfryer
power_entity: sensor.presa_friggitrice_potenza
threshold_run: 50
max_power: 1800
side:
  title: Cottura
  rows:
    - label: Temperatura
      icon: sun
      entity: sensor.friggitrice_temperatura     # facoltativo, se l'apparecchio e' smart
    - label: Tempo residuo
      icon: timer
      entity: sensor.friggitrice_minuti
```

### Microonde (`artwork: microwave`)

Piatto che gira, lampada accesa e onde.

```yaml
type: custom:shc-appliance-clone-card
name: Microonde
artwork: microwave
power_entity: sensor.presa_microonde_potenza
threshold_run: 80
max_power: 1500
side:
  title: Cottura
  rows:
    - label: Tempo residuo
      icon: timer
      entity: sensor.microonde_minuti
    - label: Potenza
      icon: bolt
      entity: sensor.presa_microonde_potenza
```

### Piastra / bistecchiera (`artwork: griddle`)

Resistenza rossa accesa, righe incandescenti e fumo.

```yaml
type: custom:shc-appliance-clone-card
name: Piastra
artwork: griddle
power_entity: sensor.presa_piastra_potenza
threshold_run: 50
max_power: 2000
side:
  title: Piastra
  rows:
    - label: Temperatura
      icon: sun
      entity: sensor.piastra_temperatura
```

### Piano a induzione (`artwork: induction`)

Quattro zone. Per default, quando il piano e' in funzione si accendono tutte. Se hai un'entità che dice quali sono accese, mettila in `zones_entity`: un **numero** (le prime N zone, es. `2`) oppure un **elenco** come `1,3` (sinistra-alto = 1, destra-alto = 2, sinistra-basso = 3, destra-basso = 4). Le zone non attive restano spente.

```yaml
type: custom:shc-appliance-clone-card
name: Piano a induzione
artwork: induction
power_entity: sensor.piano_induzione_potenza
threshold_run: 100
max_power: 7400
zones_entity: sensor.piano_induzione_zone_attive   # facoltativo (predefinito: tutte insieme)
side:
  title: Piano
  rows:
    - label: Zone accese
      icon: flag
      entity: sensor.piano_induzione_zone_attive
```

## 📺 Telecomando Samsung sotto la card TV (1.16.0)

La card **Elettrodomestici** con `artwork: tv` può mostrare, **sotto la card**, lo stesso telecomando in stile Samsung della card [samsung-tv-remote-card](https://github.com/Simonz82/ha_tv_samsung): tasti, D-pad, volume e canali, tasti colorati, app, sorgenti, immagine/audio, Art Mode. Tutto in una sola risorsa: non serve installare altro. È **facoltativo e spento di default**: senza l'opzione la card TV resta identica a prima.

```yaml
type: custom:shc-appliance-clone-card
name: TV
artwork: tv
power_entity: sensor.presa_tv_power
live:
  state_entity: media_player.tv
show_samsung_remote: true        # il telecomando compare sotto la card
```

<table>
  <tr>
    <td align="center" valign="top" width="40%"><img src="screenshot/elettrodomestici-tv-telecomando.png" width="300" alt="Card TV con telecomando (telefono)"><br><sub>Telefono: telecomando verticale</sub></td>
    <td align="center" valign="top" width="60%"><img src="screenshot/elettrodomestici-tv-telecomando-largo.png" width="420" alt="Card TV con telecomando (tablet/PC)"><br><sub>Tablet / PC: telecomando + pannello</sub></td>
  </tr>
</table>

**Requisiti.** Una TV Samsung Tizen e l'integrazione **[SamsungTV Smart](https://github.com/ollo69/ha-samsungtv-smart)** (integrazione custom, si installa da HACS: `ollo69/ha-samsungtv-smart`). Serve quella, e non solo l'integrazione Samsung TV di Home Assistant, perché molte funzioni del telecomando sono sue:

| Funzione | Con SamsungTV Smart | Con la sola integrazione core "Samsung TV" |
|---|---|---|
| Accensione/spegnimento, volume, muto, play/pausa/stop | si | si (sono funzioni standard del `media_player`) |
| Tasti del telecomando (frecce, OK, Home, Menu, colori, numeri...) | si (`media_player.play_media` con `send_key`) | solo se indichi una `samsung_remote_entity` (un'entità `remote` che accetta `send_command`); non verificato |
| Elenco sorgenti | si (attributo `source_list`) | in parte: dipende da cosa espone l'integrazione |
| Avvio app (Netflix, YouTube...) | si (`play_media` di tipo `app`) | no |
| Immagine e audio (modalità) | si (`picture_mode_list`, `sound_mode_list`, servizio `select_picture_mode`) | no, i selettori restano nascosti |
| Art Mode (The Frame) | si (`art_mode_status`, servizio `set_art_mode`) | no, il tasto resta nascosto |

Le sezioni che la TV non espone (immagine/audio, Art Mode) vengono nascoste da sole. Con la TV spenta o non disponibile restano attivi solo l'accensione e lo spegnimento.

**Opzioni** (tutte facoltative tranne `show_samsung_remote`):

| Opzione | Cosa fa |
|---|---|
| `show_samsung_remote: true` | mostra il telecomando sotto la card (solo con `artwork: tv`) |
| `samsung_remote_position` | `below` (predefinito: telecomando sempre sotto la card) oppure `button` (telecomando chiuso, si apre dal pulsante `mdi:remote-tv` accanto all'ingranaggio) |
| `epg_channels` | Elenco canali per la guida TV (EPG): `[{number, name, id}]`, `id: null` = canale senza guida. Con l'elenco la card mostra sotto la barra della potenza la riga del canale in onda e i pulsanti Telecomando / EPG (con `epg_channels` `samsung_remote_position` non serve: il telecomando si apre dal pulsante). Senza elenco la card resta identica. Sensori attesi: `sensor.<id>_program_current`, `_upcoming` e, se presente, `_primetime` (scheda "Prima serata"). Logo: automatico da `image.<id>_icon` (opzione "enable_channel_icons" dell'integrazione XMLTV EPG) oppure campo facoltativo `logo` (URL) per canale; senza logo resta il numero |
| `remote_mode` | Con `popup` il telecomando (con `show_samsung_remote: true`) si apre in un pop-up invece di allungare la card (1.20.0) |
| `epg_mode` | Con `popup` la guida TV (con `epg_channels`) si apre in un pop-up invece di allungare la card (1.20.0) |
| `channel_entity`, `channel_name_entity` | Sensori con numero e nome del canale corrente (es. SmartThings). Il canale si riconosce prima dal numero, poi dal nome. Se non disponibili la card usa l'ultimo canale scelto da lei (tocco nell'EPG o tasti numerici del telecomando), salvato nel browser |
| `samsung_entity` | `media_player` della TV, se diverso da `live.state_entity` (se manca si usa quello) |
| `samsung_remote_entity` | entità `remote` per inviare i tasti con `remote.send_command` invece di `play_media` |
| `samsung_turn_on_script` | script da lanciare per accendere (utile se la TV non si accende da sola, es. con Wake-on-LAN o presa) |
| `samsung_layout` | `auto` (predefinito: affiancato da 600 px in su), `remote` (solo telecomando), `panel` |
| `samsung_apps` | elenco app, fino a 4 sul telecomando: `- { name: Plex, app_id: "3201512006963", color: "#e5a00d" }`; con `source:` usa `select_source` |
| `samsung_sources` | elenco sorgenti da mostrare al posto di `source_list` |
| `samsung_show_picture`, `samsung_show_sound`, `samsung_show_art`, `samsung_show_ambient` | `false` per nascondere la sezione |

**Editor visuale: dove si trova la spunta.** La spunta non è sulla card ma nell'editor della card:
1. Apri la dashboard in modifica (matita in alto a destra) e premi **Modifica** sulla card TV (`artwork: tv`).
2. Scorri l'editor fino in fondo, dopo la sezione "Accensione con script (facoltativo)".
3. Nella sezione **"Telecomando Samsung (facoltativo)"** spunta **"Mostra il telecomando Samsung sotto la card"**.
4. Si aprono i campi facoltativi *TV (media_player)*, se è diversa dall'entità dello stato live, ed *Entità remote per i tasti*. Salva: il telecomando compare sotto la card TV.

La sezione compare solo con `artwork: tv`. Le app si impostano in YAML (`samsung_apps`). Se dopo l'aggiornamento la sezione non compare, svuota la cache del browser (Ctrl+F5). Nell'app Companion usa Impostazioni → Companion app → Debug → Reimposta cache frontend.

<img src="screenshot/editor-elettrodomestici-tv-telecomando.png" width="480" alt="Editor: sezione Telecomando Samsung">

**Limiti noti.** Le app predefinite (Netflix, YouTube, Prime Video, Disney+) non hanno ID verificati su tutti i modelli: se una non parte, impostala in `samsung_apps` con `app_id` o `source`. Il telecomando integrato è un componente interno della card (`shc-samsung-remote`) e non ha un editor suo: usa questa card. Se hai anche installato `samsung-tv-remote-card` non c'è conflitto (nomi diversi). Provato su una TV Samsung Tizen con SamsungTV Smart (interfaccia, layout, editor); l'invio dei singoli tasti dipende dal modello. Con la sola integrazione core i soli comandi `media_player` sono sicuri.

<details>
<summary><b>English</b></summary>

With `artwork: tv` the **Appliances** card can show, **below the card**, the same Samsung-style remote as [samsung-tv-remote-card](https://github.com/Simonz82/ha_tv_samsung): keys, D-pad, volume/channel, colour keys, apps, sources, picture/sound modes, Art Mode. It is bundled in the same single resource and is **opt-in**: without the option the TV card is unchanged.

```yaml
type: custom:shc-appliance-clone-card
name: TV
artwork: tv
power_entity: sensor.tv_plug_power
live:
  state_entity: media_player.tv
show_samsung_remote: true
```

**Requirements.** A Samsung Tizen TV and the **[SamsungTV Smart](https://github.com/ollo69/ha-samsungtv-smart)** custom integration (HACS: `ollo69/ha-samsungtv-smart`). The core "Samsung TV" integration alone is not enough: power, volume, mute and play/pause/stop are standard `media_player` features and work with both, but remote keys (`send_key`), app launch, `source_list` with apps, picture/sound modes and Art Mode come from SamsungTV Smart. With only the core integration you can pass `samsung_remote_entity` (a `remote` entity supporting `send_command`) for the keys (untested), and the picture/sound/Art Mode sections stay hidden.

**Options:** `show_samsung_remote`, `samsung_entity`, `samsung_remote_entity`, `samsung_turn_on_script`, `samsung_layout` (`auto`/`remote`/`panel`), `samsung_apps`, `samsung_sources`, `samsung_show_picture|sound|art|ambient`. Visual editor: open the TV card editor (pencil, then Edit on the card), scroll to the bottom past "Turn on with a script (optional)", section "Samsung remote (optional)", tick "Show the Samsung remote below the card"; the TV / remote entity pickers then appear. The section is shown only with `artwork: tv`. Apps are set in YAML. If the section is missing after updating, clear the browser cache (Companion app: Settings → Companion app → Debug → Reset frontend cache). Known limits: default app IDs are not verified on every model (set `app_id` or `source` in `samsung_apps`); the embedded remote has no editor of its own; no conflict if `samsung-tv-remote-card` is also installed.

</details>

## 📡 Accensione con script (facoltativo, per tutti gli elettrodomestici)

Per apparecchi comandati a infrarossi o radiofrequenza (per esempio con un Broadlink) puoi avere sulla card un pulsante di accensione che avvia uno script, una scena o un servizio, anche senza una presa smart. E' **spento di default**: senza `power_script` la card non cambia.

```yaml
# 1) con uno script che hai gia' (script, scena, pulsante, automazione...)
power_script: script.accendi_friggitrice
power_script_off: script.spegni_friggitrice   # facoltativo
```

```yaml
# 2) con un'azione diretta, per esempio un comando Broadlink
power_script:
  action: remote.send_command
  target:
    entity_id: remote.broadlink_salone
  data:
    command: accendi_microonde
    device: microonde
```

- Nella testata compare il pulsante di accensione; il tocco avvia lo script. Il pulsante resta **acceso (verde)** quando l'apparecchio risulta acceso e si colora un istante al tocco.
- Senza `power_script_off` il pulsante lancia sempre `power_script` (comodo per gli apparecchi IR con un solo tasto on/off).
- Con `power_script_off`, se l'apparecchio risulta acceso il tocco avvia lo spegnimento, altrimenti l'accensione.
- Come la card capisce se e' acceso: (1) se imposti `power_script_state` (una qualsiasi entita': `switch`, `binary_sensor`, `media_player`... acceso = `on`) usa quella; (2) altrimenti guarda il consumo (IN FUNZIONE o STANDBY); (3) con i telecomandi IR/RF, che non danno feedback, dopo il tocco ricorda l'ultimo comando inviato (acceso/spento) finche' lo stato della card non cambia. Se il consumo a riposo e' sotto la soglia di standby (tipico di lavatrici e forni spenti dal telecomando), imposta `power_script_state` oppure abbassa `threshold_standby`.

```yaml
power_script: script.accendi_lavatrice
power_script_off: script.spegni_lavatrice
power_script_state: switch.presa_lavatrice   # facoltativo
```
- Entità ammesse: `script.`, `scene.`, `button.`, `input_button.`, `automation.` (la avvia), `switch.` e `input_boolean.` (commuta).
- Nell'editor visuale: sezione "Accensione con script"; l'azione diretta si scrive nella vista YAML.
- Non toglie né cambia "Togli corrente": sono due opzioni indipendenti.

## 🔌 Togli corrente (facoltativo, spento di default)

Opzione per chi ne ha bisogno: dal popup impostazioni si può togliere la corrente alla presa dell'elettrodomestico. Non è attiva in nessun esempio e non serve a nessuna delle altre funzioni.

```yaml
power_cut_entity: switch.lavatrice_presa   # la presa da spegnere
allow_power_cut: true                       # predefinito false
```

- Nell'editor visuale: sezione "Togli corrente (facoltativo)"; la spunta si attiva solo dopo la conferma "Sei sicuro?".
- Ogni volta che premi "Togli corrente" viene chiesta una nuova conferma.
- Mai disponibile per `artwork: fridge` né per entità frigo/freezer.

### Stato della presa sulla card (facoltativo, spento di default)

Se vuoi vedere a colpo d'occhio se la presa è accesa o spenta (ad esempio quando spegni l'apparecchio col telecomando ma la presa resta accesa), attiva `show_socket_state`. Nella testata della card, accanto allo stato, compare un indicatore: verde "Presa ON", grigio "Presa OFF", "Presa non disponibile" se la presa è offline. Toccandolo si apre la scheda dell'interruttore. Funziona anche con `allow_power_cut` spento; serve solo `power_cut_entity`.

```yaml
power_cut_entity: switch.lavatrice_presa
show_socket_state: true                     # predefinito false
```

Nell'editor visuale: spunta "Mostra sulla card lo stato della presa", attiva dopo aver scelto la presa. Senza l'opzione la card resta identica.

![Conferma spegnimento](screenshot/elettrodomestici-togli-corrente.png)

### `side` — campi

| Campo | Descrizione |
|---|---|
| `side.title` | Titolo del pannello (predefinito `Stato`) |
| `side.rows[].label` | Nome della riga |
| `side.rows[].icon` | `bolt`, `flag`, `timer` o `euro` |
| `side.rows[].entity` | Entità da mostrare |
| `side.rows[].format` | `onoff`, `hours` (ore decimali in "h min"), `count` (intero), `percent`, `kwh` (2 decimali), `since` (ora dell'ultimo cambio); senza `format` mostra stato e unità |
| `side.rows[].on_label` / `off_label` | Testi per `format: onoff` (predefiniti Acceso / Spento) |

Il pannello è nascosto per le righe che non configuri (massimo 4). Se un'entità non è disponibile la riga mostra "—".

## Esempio completo (lavastoviglie)

```yaml
type: custom:shc-appliance-clone-card
name: Lavastoviglie
artwork: dishwasher
power_entity: sensor.lavastoviglie_power
threshold_run: 5
threshold_standby: 1
max_power: 2300
live:
  state_entity: sensor.lavastoviglie_operation_state
  progress_entity: sensor.lavastoviglie_program_progress
  remaining_entity: sensor.lavastoviglie_remaining_program_time
warn_entities:
  - entity: sensor.lavastoviglie_salt_nearly_empty
    on_state: present
    label: Sale in esaurimento
  - entity: sensor.lavastoviglie_door
    on_state: open
    label: Porta aperta
settings_sections:
  - title: Notifiche
    rows:
      - entity: input_boolean.notify_push_lavastoviglie
        label: Notifica Push
      - entity: input_boolean.notify_alexa_lavastoviglie
        label: Notifica Alexa
      - entity: input_boolean.notify_alexa_lavastoviglie_salone
        label: "↳ Alexa Salone"
      - entity: input_boolean.notify_alexa_lavastoviglie_bagno
        label: "↳ Alexa Bagno"
      - entity: input_boolean.notify_alexa_lavastoviglie_cameretta
        label: "↳ Alexa Cameretta"
      - entity: input_boolean.notify_alexa_lavastoviglie_camera
        label: "↳ Alexa Camera"
  - title: Costi
    rows:
      - entity: input_number.costo_energia
        label: "Costo energia (€/kWh)"
```

Per il pattern notifiche push/Alexa, vedi [notifiche-personalizzate.md](notifiche-personalizzate.md).

## 🖼️ Immagini personali per stato (1.37.0)

Con `image_off` e `image_on` metti **la tua immagine** quando l'apparecchio è spento e quando è acceso, per esempio una foto del tuo forno con lo sportello chiuso e una GIF con il forno acceso:

```yaml
type: custom:shc-appliance-clone-card
artwork: oven
power_entity: sensor.forno_potenza
image_off: /local/foto/forno-spento.png
image_on: /local/foto/forno-acceso.gif
```

- **Acceso** = in funzione **o** in standby. **Spento** = tutto il resto.
- Ordine di scelta: `image_on` / `image_off` (quella dello stato in cui è l'apparecchio), poi `image` (immagine fissa), poi il disegno animato. Se scrivi solo `image_on`, da spento resta `image` oppure il disegno animato.
- Funziona con qualunque `artwork`. Percorso `/local/...` (cartella `www`) o URL completo; formati PNG, JPG, SVG e GIF animata.
- Nell'editor visuale: **Immagine quando è spento** e **Immagine quando è acceso**.

## 🎛️ Layout classico o centrato

Questa card si può mostrare con la foto a sinistra (**classico**) oppure con la foto al centro in alto (**centrato**). Si sceglie dalla prima riga **Layout** delle Impostazioni: vedi la guida [Layout delle card](layout.md) per attivarla (menu `input_select.layout_lavatrice` e parametro `layout_entity`).

```yaml
layout_entity: input_select.layout_lavatrice
settings_sections:
  - title: Aspetto
    rows:
      - { entity: input_select.layout_lavatrice, label: Layout }
  # ...le altre sezioni
```

Dalla 1.16.3 l'editor visuale ha il campo **Layout** (Classico / Centrato, chiave `layout`, predefinito `classico`) per **tutti** i tipi, frigorifero, friggitrice, microonde, piastra e piano a induzione compresi; se imposti `layout_entity`, la riga Layout compare da sola nelle Impostazioni.

| Classico | Centrato |
|---|---|
| ![Lavatrice (uguale per asciugatrice, lavastoviglie, forno e TV, con il proprio menu `layout_<nome>`) classico](screenshot/layout/lavatrice-classico-light.png) | ![Lavatrice (uguale per asciugatrice, lavastoviglie, forno e TV, con il proprio menu `layout_<nome>`) centrato](screenshot/layout/lavatrice-centrato-light.png) |

## 📈 Grafici

Il pulsante con la **linea che sale** apre il grafico storico in **24 h · 7 gg · 30 gg · da … a**. Il grafico mostra la **potenza** del dispositivo. Vedi la guida completa: [Grafici](grafici.md).

I due popup hanno ognuno un solo scopo: **Statistiche** (barrette, solo sugli apparecchi domotici) mostra lo stato live — programma in corso, avanzamento, fine prevista, sale/brillantante — e si nasconde da sola se l'apparecchio non è domotico (niente da mostrare lì). **Consumi** (fulmine) mostra invece i consumi per periodo, per giorno della settimana e gli istogrammi mese/anno — stesso pulsante, stesso contenuto, su tutte le card che misurano energia (anche NAS e Proxmox).

| Chiaro | Scuro |
|---|---|
| ![Grafico, chiaro](screenshot/grafici/lavastoviglie-grafico-24h-light.png) | ![Grafico, scuro](screenshot/grafici/lavastoviglie-grafico-24h-dark.png) |

### ⏱️ Esempio: riquadro "Ultimo ciclo" del forno (1.17.2)

Nelle card **Elettrodomestici** il riquadro "Ultimo ciclo" (fine, durata, consumo, costo) non indovina nulla da solo: legge gli **attributi di un unico sensore** che indichi tu.

- `cycle_sensor`: l'entità "riepilogo" (di solito un template sensor).
- `cycle_attrs`: il **nome degli attributi** di quel sensore, uno per riga del riquadro: `end` (fine), `duration` (durata), `energy` (consumo), `cost` (costo).

Se manca `cycle_sensor` (e non usi `side`), dalla 1.17.2 il riquadro mostra il suggerimento "Imposta cycle_sensor e cycle_attrs per vedere l'ultimo ciclo" invece dei trattini. Il frigo senza `side` continua a nascondere il riquadro. Le card già configurate non cambiano.

Esempio (forno): il sensore `sensor.time_on_elettrodomestici_2` ha gli attributi `terminato`, `tempo_ciclo_elettrodomestici_2`, `consumo_ciclo_elettrodomestici_2`, `costo_ciclo_elettrodomestici_2`:

```yaml
type: custom:shc-appliance-clone-card
name: Forno
cycle_sensor: sensor.time_on_elettrodomestici_2
cycle_attrs:
  end: terminato
  duration: tempo_ciclo_elettrodomestici_2
  energy: consumo_ciclo_elettrodomestici_2
  cost: costo_ciclo_elettrodomestici_2
```

Tutti i nomi sono esempi: usa quelli degli attributi del tuo sensore. Dettagli e campi opzionali (periodi, cicli contati) in [docs/elettrodomestici.md](docs/elettrodomestici.md).

**EN:** the "Last cycle" box reads the attributes of one summary sensor. Set `cycle_sensor` (the entity) and `cycle_attrs` (attribute names for `end`, `duration`, `energy`, `cost`). Without `cycle_sensor` (and without `side`) the box now shows a hint instead of dashes (1.17.2). The fridge without `side` still hides the box; existing setups are unchanged.

## 🎨 Nuovi disegni animati (1.20.0)
Otto nuovi valori per `artwork` nella card Elettrodomestici: `pellet`, `printer3d`, `battery`, `watermeter`, `pool`, `blind`, `xmastree`, `console`. Opzioni correlate:

| Opzione | Cosa fa |
|---|---|
| `level_entity` | sensore con il livello (0-100) che anima `printer3d` (avanzamento), `battery` (carica), `blind` (posizione), `watermeter` (portata); se manca si usa la potenza rispetto a `max_power` |
| `level_attribute` | attributo di `level_entity` da leggere al posto dello stato (es. `current_position`) |
| `level_max` | fondo scala del livello (predefinito 100) |
| `level_invert` | `true` inverte il livello (es. tapparella: 100 = chiusa) |
| `console_model` | con `artwork: console`: `ps3`, `ps4`, `ps5` (predefinito), `xbox`, `switch`, `pc` (PC gaming) |
| `battery_charge_entity` | con `artwork: battery` (facoltativo, dalla 1.39.0): sensore di carica in %; compare la riga **Carica** con la barra e, senza `level_entity`, muove anche il livello del disegno |
| `battery_power_entity` | con `artwork: battery` (facoltativo): sensore di potenza della batteria (W o kW); compare la riga **Potenza batteria** con "in carica" / "in scarica" (sotto 5 W "ferma") e il disegno si anima di conseguenza |
| `battery_power_mode` | segno del sensore di potenza: `bidirectional` (predefinito: positivo = carica, negativo = scarica), `bidirectional_inverted` (positivo = scarica, negativo = carica), `charge` (il sensore dà solo la potenza di carica), `discharge` (il sensore dà solo la potenza di scarica) |

```yaml
type: custom:shc-appliance-clone-card
name: Batteria fotovoltaico
artwork: battery
power_entity: sensor.batteria_potenza
level_entity: sensor.batteria_carica
```

Con i campi facoltativi della 1.39.0 (compaiono solo se li scrivi):

```yaml
type: custom:shc-appliance-clone-card
name: Batteria fotovoltaico
artwork: battery
battery_charge_entity: sensor.batteria_carica      # %
battery_power_entity: sensor.batteria_potenza      # W o kW
battery_power_mode: bidirectional                  # positivo = carica, negativo = scarica
```

### 🖥️ PC gaming (`console_model: pc`)
Per un PC fisso: case tower disegnato, senza marchi. Con il PC acceso (potenza sopra `threshold_run`) le ventole girano e le luci si accendono; da spento il disegno è grigio e fermo. Si sceglie anche dall'editor: disegno **Console**, poi **Modello console** → **PC gaming**.

**EN:** for a desktop PC: a brand-free tower case drawing. When the PC is on (power above `threshold_run`) the fans spin and the lights come on; when off it is greyed out and still. Also in the visual editor: artwork **Console**, then **Console model** → **Gaming PC**.

```yaml
type: custom:shc-appliance-clone-card
name: PC gaming
artwork: console
console_model: pc
power_entity: sensor.pc_gaming_potenza   # presa con misura dei Watt / smart plug with power metering
threshold_run: 60
```

<table>
  <tr>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-pellet.png" width="260" alt="Stufa a pellet"><br><sub><code>pellet</code></sub></td>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-stampante3d.png" width="260" alt="Stampante 3D"><br><sub><code>printer3d</code></sub></td>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-batteria.png" width="260" alt="Batteria"><br><sub><code>battery</code></sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-contatore-acqua.png" width="260" alt="Contatore acqua"><br><sub><code>watermeter</code></sub></td>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-piscina.png" width="260" alt="Pompa piscina"><br><sub><code>pool</code></sub></td>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-tapparella.png" width="260" alt="Tapparella"><br><sub><code>blind</code></sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-albero-natale.png" width="260" alt="Albero di Natale"><br><sub><code>xmastree</code></sub></td>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-console.png" width="260" alt="Console"><br><sub><code>console</code> (foto reali, <a href="../CREDITS.md">crediti</a>)</sub></td>
    <td align="center" width="33%"><img src="screenshot/elettrodomestici-console-pc.png" width="260" alt="PC gaming"><br><sub><code>console</code> + <code>console_model: pc</code></sub></td>
  </tr>
</table>

<sub>Immagini con dati di esempio.</sub>

## 🖼️ Tutte le schermate

Tutti i popup della card, con i dati sensibili (indirizzi IP, nomi, ecc.) oscurati.

### Lavatrice

**Impostazioni (ingranaggio)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/lavatrice-impostazioni-light.png) | ![](screenshot/popup/lavatrice-impostazioni-dark.png) |

**Statistiche (barrette)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/lavatrice-statistiche-light.png) | ![](screenshot/popup/lavatrice-statistiche-dark.png) |

### Asciugatrice

**Impostazioni (ingranaggio)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/asciugatrice-impostazioni-light.png) | ![](screenshot/popup/asciugatrice-impostazioni-dark.png) |

**Statistiche (barrette)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/asciugatrice-statistiche-light.png) | ![](screenshot/popup/asciugatrice-statistiche-dark.png) |

### Lavastoviglie

**Impostazioni (ingranaggio)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/lavastoviglie-impostazioni-light.png) | ![](screenshot/popup/lavastoviglie-impostazioni-dark.png) |

**Statistiche (barrette)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/lavastoviglie-statistiche-light.png) | ![](screenshot/popup/lavastoviglie-statistiche-dark.png) |

### Forno

**Impostazioni (ingranaggio)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/forno-impostazioni-light.png) | ![](screenshot/popup/forno-impostazioni-dark.png) |

**Statistiche (barrette)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/forno-statistiche-light.png) | ![](screenshot/popup/forno-statistiche-dark.png) |

### TV

**Impostazioni (ingranaggio)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/tv-impostazioni-light.png) | ![](screenshot/popup/tv-impostazioni-dark.png) |

**Statistiche (barrette)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/tv-statistiche-light.png) | ![](screenshot/popup/tv-statistiche-dark.png) |
