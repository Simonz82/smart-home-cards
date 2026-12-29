# 💧 Card Consumi acqua (`shc-water-card`)

Una card per vedere **quanta acqua consumi**: ora, oggi, settimana, mese, anno e totale, in **litri e in m³**, più la **portata in L/min**, un **grafico a barre** dei giorni, l'**avviso perdita**, il **consumo di notte** e, se vuoi, il **costo**.

Funziona con **un solo sensore**: quello che conta *tutta* l'acqua passata e sale sempre (il "totale"). Va bene qualunque fonte: contatore a impulsi (vedi sotto), ESPHome `pulse_meter`, Shelly, l'integrazione del tuo contatore.

![Card consumi acqua](screenshot/galleria/acqua.gif)

## Cosa mostra

| Voce | Come è calcolata |
|---|---|
| Quest'ora, Oggi, Settimana (da lunedì), Mese, Anno | dalle **statistiche a lungo termine** di Home Assistant, più quello che è passato negli ultimi minuti |
| Totale | il valore del sensore |
| Portata adesso (L/min) | dal tuo sensore di portata, oppure calcolata dalla card sugli ultimi 2 minuti (0 se non passa acqua) |
| Grafico | litri di ogni giorno, ultimi 7 o 30 giorni. Tocca una barra per vedere il valore |
| Perdita | se l'acqua scorre **senza mai fermarsi** per 120 minuti (puoi cambiare) la card diventa rossa; se vuoi, solo se in quel tempo passano almeno X litri (vedi [Impostazioni dal pop-up](#impostazioni-dal-pop-up-ingranaggio-dalla-1370)) |
| Notte | litri consumati tra l'1 e le 5 (orari e interruttore si cambiano dal pop-up); avviso se superano un limite che scegli tu |
| Costo | mese e anno, se scrivi il prezzo dell'acqua |

Il pulsante in alto a destra cambia l'unità grande: **auto** (litri se pochi, m³ se tanti), **L**, **m³**. Sotto ogni numero vedi sempre anche l'altra unità.

## Storico: anni e mesi passati (dalla 1.48.0, discussione #32)

<p align="center"><img src="screenshot/galleria/storico-acqua.gif" width="300" alt="Storico consumi acqua"></p>

Le tessere **Oggi**, **Settimana**, **Mese** e **Anno** mostrano solo il periodo in corso. **Toccale** (sono pulsanti) per aprire il pop-up **Storico consumi** e consultare anche il passato, anche dopo il cambio d'anno:

| Scheda | Cosa vedi | Barre |
|---|---|---|
| **Anno** | il totale dell'anno | 12 barre, una per mese. **Tocca un mese** per aprirlo |
| **Mese** | il totale del mese | una barra per giorno. Tocca una barra per vedere quel giorno |
| **Settimana** (da lunedì) | il totale della settimana | 7 barre giornaliere con il valore sopra |
| **Giorno** | il totale del giorno | 24 barre, una per ora |

- Le frecce **◀ ▶** vanno al periodo precedente e successivo (la freccia avanti si ferma al periodo in corso).
- Le schede in alto cambiano tipo di periodo restando sulla stessa data.
- Se hai impostato `price_per_m3`, vedi il **costo** del totale e di ogni barra toccata (nelle tessere compare solo per mese e anno).
- I dati vengono dalle **statistiche a lungo termine** di Home Assistant (`recorder/statistics_during_period`), che non vengono cancellate. Non servono nuovi helper e il package non cambia. Se il sensore è stato aggiunto da poco, i periodi più vecchi risulteranno vuoti ("Nessun dato per questo periodo").

## Installazione passo per passo

1. Installa **Smart Home Cards** (Marketplace/HACS, vedi [installazione](installazione.md)). Se l'hai già, aggiornala alla versione 1.33.0 o successiva.
2. Premi **Ctrl+F5** nella pagina (sul telefono: App Companion > Risoluzione problemi > Reimposta cache del frontend).
3. **Hai già un sensore del totale acqua?** Vai al punto 5. **Hai solo un contatore con contatto a impulsi** (1 impulso = 1 litro)? Fai prima la parte "Contatore a impulsi" qui sotto, poi torna qui.
4. Apri la dashboard, clicca i tre puntini in alto a destra > **Modifica dashboard** > **Aggiungi scheda**.
5. Cerca **Consumi acqua** e cliccala. La card sceglie da sola il primo sensore acqua che trova (campo **Sensore del contatore acqua**). Se è quello giusto, non toccare nulla.
6. Clicca **Salva**.

In YAML basta:

```yaml
type: custom:shc-water-card
entity: sensor.acqua_totale_litri
```

Le statistiche si riempiono con il tempo: il primo giorno vedi poco, dopo qualche ora i numeri e il grafico sono completi.

## Contatore a impulsi (1 impulso = 1 litro)

Serve per creare il sensore del totale. Ti serve un dispositivo che dia a Home Assistant l'impulso come `binary_sensor` (Shelly Uni / Plus i4, ingresso di un ESP32 con ESPHome, sensore porta Zigbee con contatto esterno).

1. Copia il file [`examples/acqua_contatore_impulsi.yaml`](../examples/acqua_contatore_impulsi.yaml) in `/config/packages/acqua.yaml`.
2. In `configuration.yaml` ci deve essere, una volta sola:
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```
3. Nel file `acqua.yaml` cerca la riga `binary_sensor.contatore_acqua_impulso` e scrivi al posto suo il tuo sensore dell'impulso (lo trovi in **Impostazioni > Dispositivi e servizi > Entità**).
4. Cerca anche `notify.notify` e metti il tuo servizio di notifica (per esempio `notify.mobile_app_il_tuo_telefono`), oppure togli quell'automazione se non vuoi l'avviso di notte.
5. **Impostazioni > Sistema > Riavvia Home Assistant** (serve il riavvio completo).
6. Apri una volta il rubinetto: in **Strumenti per sviluppatori > Stati** cerca `sensor.acqua_totale_litri`: deve salire di 1 a ogni litro.
7. Per partire dalla lettura vera del contatore: **Strumenti per sviluppatori > Azioni**, azione `counter.set_value`, entità `counter.acqua_litri_impulsi`, valore = i litri scritti sul contatore.
8. Metti la card con `entity: sensor.acqua_totale_litri`.

> Un sensore Zigbee a batteria può perdere impulsi se l'acqua scorre veloce. Con ESPHome la soluzione più precisa è `pulse_meter` sul microcontrollore (vedi sotto).

### ESPHome (consigliato se hai un ESP32)

```yaml
sensor:
  - platform: pulse_meter
    pin:
      number: GPIO4
      mode: INPUT_PULLUP
    name: "Acqua portata"
    unit_of_measurement: "L/min"
    internal_filter: 100ms
    timeout: 2min
    total:
      name: "Acqua totale"
      unit_of_measurement: "L"
      device_class: water
      state_class: total_increasing
      accuracy_decimals: 0
```

Nella card: `entity` = "Acqua totale", `flow_entity` = "Acqua portata". Il totale di `pulse_meter` riparte da zero a ogni riavvio dell'ESP: i periodi (oggi, mese...) restano giusti, ma il "Totale" non è quello del contatore. Per un totale che non si perde usa il package qui sopra (il contatore ricorda il valore).

## Tutte le opzioni

| Opzione | Cosa fa | Default |
|---|---|---|
| `entity` | Sensore del totale acqua (L, m³, gal, ft³). Se manca, la card cerca il primo sensore `device_class: water` | automatico |
| `flow_entity` | Sensore di portata (L/min, L/h, m³/h...). Se manca la portata è calcolata dal totale | calcolata |
| `name` | Nome sulla card | Consumo acqua |
| `unit` | Unità grande: `L` o `m3` (vuoto = automatica) | automatica |
| `chart_days` | Giorni del grafico: `7` o `30` | 7 |
| `leak_minutes` | Minuti di acqua senza pause per l'avviso perdita; `0` = spento | 120 |
| `leak_liters` | Litri minimi nel periodo di `leak_minutes` perché scatti l'avviso; `0` = conta solo la durata | 0 |
| `night_enabled` | `false` = niente controllo del consumo di notte | `true` |
| `night_from`, `night_to` | Inizio e fine della notte: ore (`1`, `5`) o `"HH:MM"` (`"22:30"`) | 1 e 5 |
| `leak_minutes_entity` | Helper `input_number` dei minuti di perdita (pop-up) | `input_number.acqua_perdita_minuti` |
| `leak_liters_entity` | Helper `input_number` dei litri di perdita | `input_number.acqua_perdita_litri` |
| `night_enabled_entity` | Helper `input_boolean` della sorveglianza notturna | `input_boolean.acqua_sorveglianza_notturna` |
| `night_from_entity`, `night_to_entity` | Helper `input_datetime` (solo ora) di inizio e fine notte | `input_datetime.acqua_notte_dalle`, `input_datetime.acqua_notte_alle` |
| `night_limit_entity` | Helper `input_number` del limite di litri di notte (dal pop-up). Se è maggiore di 0 vale al posto di `night_limit` | `input_number.acqua_notte_litri` |
| `night_limit` | Litri di notte oltre i quali scatta l'avviso; `0` = solo il numero | 0 |
| `price_per_m3` | Prezzo dell'acqua in euro per m³ (mostra il costo di mese e anno) | spento |
| `currency` | Simbolo della valuta | € |
| `flow_minutes` | Minuti usati per calcolare la portata | 2 |
| `helpers_prefix` | Prefisso dei nomi predefiniti degli helper (es. `acqua_giardino`), per un secondo contatore con il suo package | `acqua` |
| `helpers` | `false` = nessun helper: niente ingranaggio, solo i valori scritti nella card | attivi |

## Impostazioni dal pop-up (ingranaggio, dalla 1.37.0)

Con il package [`packages/consumi_acqua.yaml`](../packages/consumi_acqua.yaml) la card ha un **ingranaggio** in alto (accanto al pulsante dell'unità). Il pop-up si apre sopra la card e ha:

- **Perdita**: *Flusso continuo per* (minuti, predefinito 120) e *Litri in quel tempo* (predefinito 0). L'avviso scatta se l'acqua scorre senza fermarsi per quei minuti **e**, se metti dei litri, in quel tempo ne passano almeno quelli (esempio: "più di 300 litri in 120 minuti di flusso continuo"). 0 minuti = avviso spento; 0 litri = conta solo la durata. Si cambia con **−** / **+** o scrivendo il numero.
- **Sorveglianza notturna**: un **interruttore** per accendere o spegnere il controllo di notte e gli orari **Dalle ore** / **Alle ore** (anche a minuti, per esempio 22:30-06:00, a cavallo della mezzanotte) e **Avviso se di notte passano più di (L)**: il limite di litri della notte (0 = nessun limite sulla card; nelle notifiche del package 0 = avviso a ogni litro). Il conteggio della notte **parte da zero** all'inizio della fascia e **riparte da zero** quando accendi l'interruttore o cambi gli orari durante la notte. L'avviso rosso della card compare solo **mentre la fascia notturna è in corso**; fuori fascia la card mostra solo i litri dell'ultima notte, senza allarme. Il riquadro mostra sempre gli orari interi, per esempio "Notte dalle 19:30 alle 06:00".

I valori restano **salvati in Home Assistant** (negli helper del package) e valgono anche per le **notifiche**: l'avviso perdita e l'avviso del consumo di notte del package usano gli stessi minuti, litri, orari e interruttore. Le notifiche rispettano gli interruttori `notifiche_push` e `notifiche_telegram` di [`notifiche_canali.yaml`](../packages/notifiche_canali.yaml): push spenta = niente push, Telegram acceso = anche Telegram.

### Come si attiva

1. Copia [`packages/consumi_acqua.yaml`](../packages/consumi_acqua.yaml) in `/config/packages/` (e, se ti serve, anche [`packages/notifiche_canali.yaml`](../packages/notifiche_canali.yaml)). Se hai usato `examples/acqua_contatore_impulsi.yaml` il sensore `sensor.acqua_totale_litri` esiste già; altrimenti cerca e sostituisci quel nome con il tuo sensore del totale **in litri**.
2. Scrivi il tuo servizio notify al posto di `notify.mobile_app_il_tuo_telefono` (2 punti, cerca "CAMBIA").
3. **Riavvia Home Assistant** (riavvio completo). Al primo avvio il package scrive i valori iniziali (120 minuti, 0 litri, notte 01:00-05:00 accesa) e non li tocca più.
4. Premi **Ctrl+F5**: sulla card compare l'ingranaggio. Non serve cambiare nulla nella card: i nomi degli helper sono quelli predefiniti.

### Se non hai il package

Niente cambia: l'ingranaggio **non compare** e la card usa i valori scritti in YAML (`leak_minutes`, `leak_liters`, `night_enabled`, `night_from`, `night_to`) o quelli di prima (120 minuti, notte 1-5). Se hai chiamato gli helper in un altro modo, scrivi i loro nomi in `leak_minutes_entity`, `leak_liters_entity`, `night_enabled_entity`, `night_from_entity`, `night_to_entity` (anche dall'editor visuale, sezione **Impostazioni dal pop-up**). Con `false` una di queste opzioni non viene usata.

```yaml
type: custom:shc-water-card
entity: sensor.acqua_totale_litri
# facoltativo: valori di riserva se gli helper non ci sono
leak_minutes: 120
leak_liters: 0
night_enabled: true
night_from: "01:00"
night_to: "05:00"
```

> Dettaglio sull'avviso di perdita nel package: parte una volta per ogni "flusso continuo" (l'acqua è "in uso" se negli ultimi 5 minuti è passato almeno 1 litro); l'avviso scatta quando resta "in uso" per tutti i minuti scelti. Per cambiare i minuti mentre un flusso è già in corso vale il nuovo valore dal flusso successivo.

## Soglie diverse per situazione e anti-allagamento (dalla 1.39.0, facoltativo)

Tutto **facoltativo e retrocompatibile**: se non configuri niente, la card e gli avvisi funzionano esattamente come prima. Pensato per la richiesta di rbattistella1974 (discussione #32).

L'avviso perdita può avere minuti e litri diversi in queste situazioni. Vale la **prima** che è vera adesso:

1. **Modalità vacanza**
2. **Casa vuota con la lavatrice in funzione**
3. **Casa vuota con la lavastoviglie in funzione**
4. **Casa vuota**
5. altrimenti la soglia **standard** (l'ingranaggio di prima)

### Interruttore Modalità vacanza nel pop-up (dalla 1.41.0)

Nel pop-up dell'ingranaggio c'è la sezione **Modalità vacanza**: un **interruttore** (comanda `input_boolean.acqua_vacanza` del package, o l'`input_boolean` / `switch` scelto in `vacation_entity`) con sotto i minuti e i litri di soglia della vacanza. Accendilo quando parti, spegnilo al rientro: finché è acceso valgono le soglie della vacanza (se a 0 vale la standard) e il testo dell'avviso dice che sei in vacanza. Se `vacation_entity` è un sensore (per esempio un `binary_sensor`) lo stato è solo mostrato, non comandabile. Le altre tre situazioni sono nella sezione **Soglie per situazione**. Il pop-up ha ora sezioni distinte (Perdita, Sorveglianza notturna, Modalità vacanza, Soglie per situazione) con sfondo tenue diverso e righe allineate.

![Pop-up impostazioni acqua](screenshot/acqua-impostazioni.png)

Per ogni situazione una soglia a `0` (o non scritta) vuol dire "usa quella standard". Esempio: con la lavatrice in funzione è normale che l'acqua scorra per un po', quindi metti più minuti; con la casa vuota senza elettrodomestici puoi stringere molto (per esempio 30 minuti).

### Con il package (consigliato)

Il package `packages/consumi_acqua.yaml` ora crea:

- gli helper `input_number.acqua_perdita_minuti_fuori`, `..._litri_fuori`, `..._fuori_lavatrice`, `..._fuori_lavastoviglie`, `..._vacanza` (tutti a 0 = standard) e `input_boolean.acqua_vacanza`;
- i sensori `binary_sensor.acqua_casa_vuota` (di base `zone.home` = 0 persone), `binary_sensor.acqua_lavatrice_attiva`, `binary_sensor.acqua_lavastoviglie_attiva` (**cerca "CAMBIA" nel file** e metti le tue entità: sensore del ciclo o presa con potenza), `sensor.acqua_perdita_situazione`, `sensor.acqua_perdita_minuti_effettivi`, `sensor.acqua_perdita_litri_effettivi`;
- l'avviso perdita già collegato a questi valori (nel messaggio compare la situazione). La situazione si valuta quando l'acqua inizia a scorrere; la card la ricalcola di continuo.

La card trova da sola questi nomi: compare in **ingranaggio → Soglie per situazione** (solo se gli helper esistono). Cambia le soglie da lì, senza YAML.

### Senza package: solo la card

```yaml
type: custom:shc-water-card
entity: sensor.acqua_totale_litri
away_entity: zone.home            # casa vuota se 0 persone (anche person / gruppo "not_home", binary_sensor "on")
washer_entity: sensor.presa_lavatrice_potenza        # in funzione se "on" oppure potenza > appliance_watts (10 W)
dishwasher_entity: binary_sensor.lavastoviglie_in_funzione
vacation_entity: input_boolean.vacanza
leak_away_minutes: 30
leak_away_liters: 20
leak_away_washer_minutes: 180      # con la lavatrice in funzione più tolleranza
leak_away_dishwasher_minutes: 150
leak_vacation_minutes: 15
leak_vacation_liters: 10
```

Opzioni: `away_entity`, `washer_entity`, `dishwasher_entity`, `vacation_entity`, `appliance_watts`, e per ogni situazione `leak_away_`, `leak_away_washer_`, `leak_away_dishwasher_`, `leak_vacation_` + `minutes` / `liters` (valore fisso) oppure `minutes_entity` / `liters_entity` (helper `input_number`). Con `false` un'entità non viene usata.

### Anti-allagamento (package, spenti di default)

Due interruttori che trovi in Home Assistant, entrambi **spenti** finché non li accendi tu. Nessuno dei due spegne elettrodomestici o la corrente.

- **`input_boolean.acqua_escalation_perdita`**: se l'acqua continua a scorrere per il **doppio** dei minuti della situazione, arriva un secondo avviso ad alta priorità sul canale "allarme" del telefono (più difficile da perdere), anche su Telegram.
- **`input_boolean.acqua_chiusura_valvola`**: sempre dopo il doppio dei minuti e **solo con casa vuota o modalità vacanza**, chiude **una elettrovalvola** dell'acqua che indichi tu (`valve.acqua_principale` nel package: cambia il nome, oppure usa `switch.turn_off` sul suo interruttore) e ti avvisa. **Non la riapre mai da sola**: la riapri tu dopo il controllo.

### Segnale di allarme e tacita avviso notturno (dalla 1.44.0, package, facoltativo)

Servono gli helper nuovi di `packages/consumi_acqua.yaml` (riavvio completo dopo averlo aggiornato). Senza, la card non mostra nulla di tutto questo.

- **Segnale di allarme** (`input_boolean.acqua_allarme`): un solo interruttore che si accende per **ogni** allarme (perdita, secondo avviso forte, valvola chiusa, consumo di notte), anche con push e Telegram spenti. Lo leggi da Node-RED, da un PLC o da un'automazione. Nell'ingranaggio, sezione **Segnale di allarme**, scegli il modo:
  - **Fisso**: resta acceso finché non premi **Reset** sulla card (compare un riquadro "Segnale di allarme attivo" con il pulsante e la conferma) o non lo spegni a mano;
  - **Impulso**: si spegne da solo dopo da 5 a 20 secondi (helper `input_number.acqua_allarme_secondi`, regolabile dal pop-up).
- **Tacita fino alla prossima notte**: quando la card mostra l'avviso rosso del consumo notturno compare il pulsante **Tacita fino alla prossima notte**, con una conferma. Fino all'inizio della sorveglianza notturna successiva tacciono card, notifiche e segnale di allarme di quell'avviso; un riquadro grigio dice fino a quando e ha il pulsante **Riattiva**. Le **perdite non si possono tacitare**. Lo stato è in `input_datetime.acqua_tacita_fino`.
- Se usi nomi diversi per gli helper: `silence_entity`, `signal_entity`, `signal_mode_entity`, `signal_seconds_entity` (o `false` per non usarli).

## Secondo contatore (es. giardino) (dalla 1.48.0)

Puoi avere **una seconda card** per un altro contalitri (giardino, garage, pozzo...). Sono due cose separate:

- **Solo la card (senza ingranaggio e avvisi)**: basta un'altra card con il suo sensore del totale e `helpers: false`. Senza `helpers: false` la seconda card userebbe gli helper del primo contatore (stessi nomi `acqua_*`) e l'ingranaggio cambierebbe le soglie di quello di casa.
  ```yaml
  type: custom:shc-water-card
  name: Giardino
  entity: sensor.giardino_totale_litri
  helpers: false
  ```
  Le tessere, lo storico, la portata, il grafico, la perdita (`leak_minutes`, `leak_liters`) e la notte (`night_from`, `night_to`) funzionano scritti in YAML, come nella sezione "Se non hai il package".

- **Con ingranaggio, soglie e avvisi propri** (contatore a impulsi): usa i **due file già pronti** nella cartella [`examples/giardino`](../examples/giardino). Hanno già tutti i nomi cambiati (`acqua_giardino_...`), quindi non si scontrano con quelli di casa, e non hanno lavatrice e lavastoviglie. Niente terminale.
  1. Scarica i due file (apri il link, poi in alto a destra il pulsante "Download raw file", la freccia verso il basso) e mettili nella cartella `/config/packages` di Home Assistant (con File editor, Studio Code Server o Samba; se non li scarichi puoi anche creare un file nuovo con lo stesso nome e incollarci dentro il contenuto):
     - [`acqua_contatore_impulsi_giardino.yaml`](https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/examples/giardino/acqua_contatore_impulsi_giardino.yaml): conta gli impulsi e crea `sensor.acqua_giardino_totale_litri`;
     - [`consumi_acqua_giardino.yaml`](https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/examples/giardino/consumi_acqua_giardino.yaml): helper, ingranaggio e avvisi del giardino, leggono quel sensore.
  2. Cambia **solo le righe con la scritta `CAMBIA`**: nel primo file il sensore dell'impulso (`binary_sensor.contatore_giardino_impulso`), nel secondo il servizio notify (4 punti) e, solo se hai una elettrovalvola, `valve.acqua_giardino_principale` (altrimenti lascia com'è: la funzione è spenta di default). Il resto non si tocca.
  3. **Riavvia Home Assistant** (riavvio completo).
  4. Aggiungi la card (Modifica dashboard > Aggiungi card > Manuale) e incolla:
     ```yaml
     type: custom:shc-water-card
     name: Giardino
     entity: sensor.acqua_giardino_totale_litri
     helpers_prefix: acqua_giardino
     washer_entity: false
     dishwasher_entity: false
     ```
     `helpers_prefix` cambia solo i nomi **predefiniti** degli helper (`input_number.acqua_giardino_perdita_minuti`, `input_boolean.acqua_giardino_vacanza`, `input_datetime.acqua_giardino_notte_dalle`, il segnale di allarme, la tacita...). Se una voce ha un nome diverso, scrivila come sempre (`leak_minutes_entity`, `night_from_entity`...): ha la precedenza. `washer_entity: false` e `dishwasher_entity: false` spengono le situazioni "lavatrice" e "lavastoviglie" (i file del giardino non hanno i loro helper, quindi non compaiono nell'ingranaggio).

  Se il giardino **non è a impulsi** (hai già un sensore del totale in litri), usa solo il secondo file e scrivi il tuo sensore al posto di `sensor.acqua_giardino_totale_litri` (cerca e sostituisci nel file e nella card).

  **Alternativa avanzata (Terminale)**: se preferisci creare tu la copia partendo dal package di casa, dal Terminale di Home Assistant (o con un editor di testo: "cerca e sostituisci") tutti gli helper, i sensori, gli script e le automazioni prendono il prefisso `acqua_giardino_`:
  ```bash
  sed -e 's/acqua_/acqua_giardino_/g' \
      -e 's/"Acqua: /"Acqua giardino: /' \
      -e 's/name: Acqua /name: Acqua giardino /' \
      -e 's/ Acqua - / Giardino - /' \
      /config/packages/consumi_acqua.yaml > /config/packages/consumi_acqua_giardino.yaml
  ```
  Lo stesso `sed` vale per `examples/acqua_contatore_impulsi.yaml`. Poi apri il file nuovo e cambia le righe `CAMBIA` (sensore del totale, valvola, notify, lavatrice e lavastoviglie: al giardino di solito non servono, restano "spente").

La card di casa non cambia (senza `helpers_prefix` e senza `helpers: false` usa i nomi `acqua_*` di prima). Le due card sono indipendenti: soglie, orari della notte, vacanza e allarme di ciascuna si cambiano dal suo ingranaggio. Le notifiche Push e Telegram restano comuni ai due (`notifiche_push` e `notifiche_telegram`).

## Se qualcosa non va

- **"Scegli il sensore del contatore acqua"**: nessun sensore acqua trovato. Scrivi tu `entity:`; il sensore deve avere `device_class: water` e `state_class: total_increasing` (o `total`).
- **"Le statistiche non ci sono ancora"**: aspetta un paio d'ore. Se non passa, controlla in **Strumenti per sviluppatori > Statistiche** che il sensore sia elencato senza errori (il sensore deve avere `state_class`).
- **I numeri sono 10 volte troppo piccoli o grandi**: controlla l'unità del sensore (`L` o `m³`): la card converte da sola, ma l'unità deve essere scritta giusta.
- **Il sensore sale solo a scatti di 1 L**: normale con un contatore a impulsi, la portata ha la risoluzione di 1 L per 2 minuti.
- Orari e giorni seguono il fuso orario del dispositivo che guarda la dashboard.
