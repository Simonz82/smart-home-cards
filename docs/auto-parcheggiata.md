# Auto parcheggiata (`shc-parking-card`)

**IT** — Mostra dove hai lasciato l'auto: disegno dell'auto (o una tua foto), mappa OpenStreetMap con il segnaposto, da quanto è parcheggiata, indirizzo, distanza da te, chi ha registrato la posizione e con quale metodo, il pulsante **Portami all'auto** (navigazione a piedi su Google Maps) e il pulsante **Registra posizione adesso**.

**EN** — Shows where you left the car: a car drawing (or your own photo), an OpenStreetMap map with a pin, how long it has been parked, address, distance from you, who saved the position and how, a **Take me to the car** button (walking directions) and a **Save position now** button.

<p align="center"><img src="screenshot/galleria/parcheggio.gif" width="360" alt="shc-parking-card"></p>



## Prima di iniziare ti serve

**IT**

- **Home Assistant** (qualsiasi installazione).
- **smart-home-cards** installata dal Marketplace (o HACS), versione **1.28.1 o più nuova**.
- Un telefono **Android** con l'**app Companion** di Home Assistant. Serve per salvare la posizione da solo quando scendi dall'auto.
- Nell'app Companion il sensore **Bluetooth connection** deve essere acceso. Come si fa: apri l'app Home Assistant sul telefono > **Impostazioni** > **App Companion** > **Gestisci sensori** > **Bluetooth connection** > accendi **Abilita sensore**. Se Android lo chiede, dai il permesso "Dispositivi nelle vicinanze".
- Con un **iPhone** non esiste il sensore Bluetooth. Hai due strade: l'app **Comandi** di Apple per riconoscere **CarPlay** (vedi il capitolo "Scegli come capisce che sei in auto"), oppure solo il pulsante **Registra posizione adesso**.

**EN** — You need: Home Assistant; smart-home-cards 1.28.1 or newer (Marketplace/HACS); an Android phone with the Companion app, with the **Bluetooth connection** sensor turned on (app > Settings > Companion app > Manage sensors > Bluetooth connection > Enable sensor). On iPhone only the manual **Save position now** button works.

## Installazione, passo per passo

La card da sola **non basta**. Ha bisogno di un file in più, il **package** (un file di testo con helper, sensore, script e automazioni). Senza il package la card mostra "Manca il package". Fai i passi in ordine, uno alla volta.

### Passo 1 - Aggiorna la card

1. Vai su **Impostazioni > Marketplace** (o **HACS**).
2. Cerca **smart-home-cards** e premi **Aggiorna** se c'è l'aggiornamento.
3. Sul computer premi **Ctrl+F5**. Sull'app del telefono: **Impostazioni app > Risoluzione dei problemi > Reimposta cache frontend**.

### Passo 2 - Trova il nome del tuo telefono

1. Vai su **Impostazioni > Dispositivi e servizi > Entità**.
2. Nella casella di ricerca scrivi `bluetooth_connection`.
3. Vedrai una riga come `sensor.pixel_8_bluetooth_connection`. Il **nome del telefono** è la parte tra `sensor.` e `_bluetooth_connection`. In questo esempio è **`pixel_8`**.
4. Scrivilo su un foglio. Ti serve nei passi 5 e 8.
5. Se non trovi nessuna riga: il sensore Bluetooth non è acceso (vedi "Prima di iniziare") oppure hai un iPhone. **Con l'iPhone** cerca invece `geocoded_location`: se vedi `sensor.iphone_di_anna_geocoded_location`, il nome è `iphone_di_anna`.

### Passo 3 - Controlla che i package siano attivi

1. Apri il file `/config/configuration.yaml` con **File editor** o **Studio Code Server** (si installano da **Impostazioni > App**).
2. Cerca queste due righe. Se ci sono già, vai al passo 4. Se mancano, aggiungile **in fondo al file**:

```yaml
homeassistant:
  packages: !include_dir_named packages
```

3. Se esiste già un blocco `homeassistant:` nel file, **non scriverlo due volte**: aggiungi solo la riga `packages: !include_dir_named packages` sotto quello che c'è.
4. Salva.

### Passo 4 - Copia il package

1. Apri [`packages/auto_parcheggio.yaml`](../packages/auto_parcheggio.yaml) su GitHub e premi **Copy raw file** (l'icona con i due quadrati).
2. Nel File editor crea la cartella `/config/packages` se non c'è.
3. Dentro crea il file `/config/packages/auto_parcheggio.yaml` e incolla tutto il testo copiato. Salva.

### Passo 5 - Metti il nome del tuo telefono nel file

1. Apri `/config/packages/auto_parcheggio.yaml`.
2. Usa **cerca e sostituisci**: nel File editor premi **Ctrl+H** (in Studio Code Server **Ctrl+H** oppure menu **Edit > Replace**).
3. In "Cerca" scrivi `persona1`. In "Sostituisci con" scrivi il nome del telefono del passo 2, per esempio `pixel_8`.
4. Premi **Sostituisci tutto** e salva.
5. Hai più telefoni? Ripeti con `persona2` e `persona3`. Se hai un solo telefono lascia `persona2` e `persona3` come sono: non danno fastidio.

### Passo 6 - Riavvia Home Assistant (completo)

1. Vai su **Impostazioni > Sistema** e premi l'icona di accensione in alto a destra > **Riavvia Home Assistant**.
2. Serve il **riavvio completo**. **Ricaricare** o "ricarica YAML" **non basta**: gli helper nascono solo al riavvio.
3. Aspetta 1-2 minuti.

### Passo 7 - Aggiungi la card

1. Apri la dashboard > matita in alto a destra > **Aggiungi scheda** > **Manuale** (in fondo alla lista).
2. Cancella il testo e incolla questo:

```yaml
type: custom:shc-parking-card
car: 1
```

3. Premi **Salva**. Per una seconda auto aggiungi una seconda card con `car: 2` (poi `car: 3`).

### Passo 8 - Imposta l'auto con l'ingranaggio

Sulla card premi l'**ingranaggio** in alto a destra. Compila campo per campo:

| Campo | Cosa scrivere |
|---|---|
| **Nome dell'auto** | Come vuoi chiamarla, per esempio `Golf`. |
| **Persona associata** | Il nome del telefono del passo 2, per esempio `pixel_8`. Riceve le notifiche e dà la posizione. |
| **Notifica a ogni parcheggio** | Acceso = ricevi una notifica ogni volta. Spento = la posizione si salva lo stesso, senza notifica. |
| **Come capisco che sono in auto** | Scegli uno: **Bluetooth**, **Android Auto**, **CarPlay (Comandi iPhone)** o **Solo pulsante**. Se non sai quale, leggi il capitolo qui sotto. All'inizio è **Bluetooth**. |
| **Nome Bluetooth dell'auto** | Compare **solo se hai scelto Bluetooth**. Il nome con cui l'auto compare nel Bluetooth del telefono (Android > Impostazioni > Bluetooth), per esempio `Uconnect`. Anche solo un pezzo del nome. Più nomi: separali con la virgola. Vuoto = niente salvataggio automatico. |
| **Anche quando scendo dall'auto** | Acceso = salva anche quando il telefono capisce che hai smesso di guidare. Attenzione: vale anche per bus e treno. Meglio lasciarlo spento. |
| **Precisione GPS massima** | Metri. Se il GPS è più impreciso, la posizione automatica viene scartata. Lascia 60. |

### Passo 9 - Controlla che funzioni

1. Vai su **Impostazioni > Dispositivi e servizi > Entità** e cerca `auto_parcheggio`. Devono esistere:
   - `sensor.auto_parcheggio_auto1_posizione`
   - `script.auto_parcheggio_salva`
   - `script.auto_parcheggio_leggi`
   - `automation.auto_parcheggio_bluetooth`
   - molti `input_text.auto_parcheggio_auto1_...` e `input_number.auto_parcheggio_auto1_...`
2. Vai sulla card, **esci all'aperto** (il GPS in casa è impreciso) e premi **Registra posizione adesso**.
3. Dopo 10-30 secondi la card mostra mappa, indirizzo e "Parcheggiata". Se hai la notifica accesa, ti arriva sul telefono.
4. Prova automatica: vai in auto con il Bluetooth collegato, scendi e aspetta circa 30 secondi. La posizione si salva da sola.

**EN** — Short version of the steps. 1) Update smart-home-cards to 1.28.1+ and press Ctrl+F5. 2) Find your phone name: Settings > Devices & services > Entities, search `bluetooth_connection`; for `sensor.pixel_8_bluetooth_connection` the name is `pixel_8`. 3) In `/config/configuration.yaml` make sure you have `homeassistant:` / `packages: !include_dir_named packages`. 4) Copy `packages/auto_parcheggio.yaml` into `/config/packages/`. 5) Open it in File editor or Studio Code Server and replace `persona1` with your phone name (Ctrl+H, replace all; same for `persona2`/`persona3` if you have more phones). 6) **Fully restart** Home Assistant (reload is not enough). 7) Add a manual card with `type: custom:shc-parking-card` and `car: 1`. 8) In the gear set car name, linked person (your phone name), notification, car Bluetooth name. 9) Check that `sensor.auto_parcheggio_auto1_posizione` and `script.auto_parcheggio_salva` exist, go outside and press **Save position now**.

## Scegli come capisce che sei in auto

La card salva la posizione quando **scendi dall'auto**. Per capirlo può usare 4 metodi. Se ne usa **uno solo per auto**, quello che scegli nell'ingranaggio, nel campo **Come capisco che sono in auto**.

| Hai... | Scegli | Come funziona |
|---|---|---|
| Android e l'auto ha solo il Bluetooth (anche senza schermo) | **Bluetooth** | Quando il telefono si scollega dal Bluetooth dell'auto, salva. |
| Android e usi lo schermo **Android Auto** | **Android Auto** | Quando il telefono esce da Android Auto, salva. Non serve scrivere il nome Bluetooth. |
| iPhone con **CarPlay** | **CarPlay (Comandi iPhone)** | Un Comando dell'app Comandi avvisa Home Assistant quando CarPlay si disconnette. |
| Non vuoi niente di automatico | **Solo pulsante** | Salva solo quando premi **Registra posizione adesso**. |

Chi aggiorna da una versione vecchia non deve fare niente: resta su **Bluetooth**.

### Metodo Android Auto

1. Sul telefono apri l'app **Home Assistant** > **Impostazioni** > **App Companion** > **Gestisci sensori** > **Android Auto** > accendi **Abilita sensore**. (In Home Assistant compare `binary_sensor.<nome telefono>_android_auto`: controllalo in **Impostazioni > Dispositivi e servizi > Entità**.)
2. Nel package (`/config/packages/auto_parcheggio.yaml`) il nome del telefono deve essere quello del passo 5. Il file contiene già la regola per Android Auto.
3. **Aggiorna il package**: se lo avevi già copiato con la 1.28, copia di nuovo il file nuovo, rifai cerca e sostituisci di `persona1` e **riavvia del tutto** Home Assistant.
4. Sulla card premi l'ingranaggio > **Come capisco che sono in auto** > **Android Auto**.
5. **Prova**: vai in auto con Android Auto collegato, scendi, scollega il telefono e aspetta circa 30 secondi. La card mostra "Android Auto" come metodo.

### Metodo CarPlay (iPhone)

HA non può vedere CarPlay da solo. Lo fa l'app **Comandi** dell'iPhone, che poi chiama Home Assistant. Servono: app **Home Assistant** sull'iPhone con il permesso posizione su **Sempre**, e il package copiato come nei passi sopra.

1. Nella card: ingranaggio > **Come capisco che sono in auto** > **CarPlay (Comandi iPhone)**.
2. Sull'iPhone apri l'app **Comandi** > scheda **Automazione** > **+** (in alto) > **Crea automazione personale** > **CarPlay**.
3. Scegli **Si disconnette** (e togli la spunta da "Si connette"). Premi **Avanti**.
4. Premi **Aggiungi azione** e cerca **Home Assistant**. Scegli **Chiama servizio** (se vedi **Esegui script** usa quello: vedi sotto).
5. Nel campo **Servizio** scrivi: `script.auto_parcheggio_salva`
6. Nel campo **Dati del servizio** (JSON) scrivi questo, cambiando il nome del telefono (per esempio `iphone_di_anna`: è il nome dell iPhone, trovato come al passo 2 con `device_tracker`):

```json
{"auto": 1, "persona": "iphone_di_anna", "metodo": "carplay"}
```

   `auto` è il numero dell'auto della card (1, 2 o 3). `persona` è il nome dell'iPhone in Home Assistant (la parte tra `device_tracker.` e la fine, o tra `notify.mobile_app_` e la fine). Deve essere uguale al campo **Persona associata** della card.
7. Premi **Avanti**. Scegli **Esegui immediatamente** (non "Chiedi prima di eseguire") e lascia spento **Notifica quando viene eseguita**. Premi **Fine**.
8. **Prova**: collega l'iPhone a CarPlay, scollegalo e aspetta circa 30 secondi. La card mostra "CarPlay" come metodo.

Se invece di **Chiama servizio** vedi **Esegui script**: scegli lo script **Auto parcheggio - salva posizione** e nei campi scrivi `auto` = 1, `persona` = il nome dell'iPhone, `metodo` = `carplay`.

**EN** — How does the card know you are in the car? Pick one method per car in the gear, field **How I know I'm in the car**: **Bluetooth** (default, unchanged for existing users), **Android Auto** (turn on the Android Auto sensor in the Companion app: Settings > Companion app > Manage sensors > Android Auto; update the package, restart Home Assistant fully), **CarPlay (iPhone Shortcuts)** or **Button only**. CarPlay: in the Shortcuts app go to Automation > + > Create Personal Automation > CarPlay > Is Disconnected > Run Immediately, add the Home Assistant action **Call service** `script.auto_parcheggio_salva` with data `{"auto": 1, "persona": "<iphone name>", "metodo": "carplay"}`. The iPhone needs the Home Assistant app with location set to Always.

## Problemi comuni

- **Vedi "Custom element doesn't exist: shc-parking-card"** -> la card è vecchia o il browser ha la cache vecchia. Aggiorna smart-home-cards (passo 1), poi **Ctrl+F5**.
- **Vedi "Manca il package"** -> il package non è caricato. Controlla che il file sia in `/config/packages/auto_parcheggio.yaml` (passo 4), che `configuration.yaml` abbia le righe dei package (passo 3) e **riavvia del tutto** (passo 6). Poi controlla le entità (passo 9).
- **Vedi "Nessuna posizione"** -> normale all'inizio, non hai ancora salvato nulla. Premi **Registra posizione adesso** all'aperto. Se resta così, guarda in **Impostazioni > Sistema > Registri** se ci sono errori di `auto_parcheggio`.
- **Il pulsante dice "Non salvata"** -> il nome del telefono è sbagliato. Controlla il passo 2, il passo 5 e il campo **Persona associata** (devono essere identici, tutto minuscolo). Controlla anche che l'app Companion abbia il permesso di posizione "sempre".
- **Non arriva nessuna notifica** -> in ingranaggio accendi **Notifica a ogni parcheggio**. Controlla che **Persona associata** sia il nome del telefono giusto. Controlla che esista `notify.mobile_app_<nome>` in **Strumenti per sviluppatori > Azioni**.
- **Il salvataggio automatico non parte** -> controlla che **Nome Bluetooth dell'auto** non sia vuoto e che sia scritto come lo vede il telefono. Per vederlo: **Strumenti per sviluppatori > Stati**, cerca `sensor.<nome>_bluetooth_connection` mentre sei in auto e leggi `connected_paired_devices`.
- **Android Auto non salva** -> controlla che esista `binary_sensor.<nome>_android_auto` (acceso dall'app, vedi il capitolo) e che nell'ingranaggio sia scelto **Android Auto**. Hai aggiornato il package e riavviato del tutto? Senza il package nuovo non esiste il campo.
- **CarPlay non salva** -> apri l'app **Comandi** > **Automazione** e controlla che sia su **Esegui immediatamente**. Controlla che `persona` sia uguale al campo **Persona associata** e che nell'ingranaggio sia scelto **CarPlay**. Prova il Comando a mano (tocca e premi Play): se la posizione si salva, il problema è solo l'avvio automatico di iOS.
- **Nel menu manca "Come capisco che sono in auto"** -> il package è quello vecchio. Copia il file nuovo (passo 4), rifai il passo 5 e riavvia del tutto (passo 6).
- **La posizione di casa è sbagliata** -> a casa la card usa le coordinate della zona **Casa**. Vai in **Impostazioni > Aree, zone e etichette > Zone**, apri **Casa** e sposta il punto sulla tua casa.

**EN** — Common problems: "Custom element doesn't exist" -> update + Ctrl+F5. "Package missing" -> check file path, package lines in configuration.yaml, full restart. "No position" -> press Save position now outside. "Not saved" / no notification -> phone name must be identical everywhere (step 2, 5, gear "Linked person"). Home position wrong -> fix the Home zone in Settings > Areas, labels & zones > Zones.

## Esempio di card con tutte le opzioni

Tutte le opzioni sono facoltative. Per cominciare bastano `type` e `car`.

```yaml
type: custom:shc-parking-card
car: 1                            # 1, 2 o 3 (default 1)
name: La mia auto                 # se manca, il nome impostato nell'ingranaggio
person: person.anna               # per la distanza; se manca, la persona dell'utente collegato
image: /local/auto.jpg            # foto fissa (ha la precedenza sulla foto caricata dalla card)
car_color: "#3b82f6"              # colore del disegno
hide_map: false
history_days: 10                  # giorni di storico soste nel pop-up (default 10)
```

## Più auto (fino a 3)

Ogni card è legata a un'auto con `car: 1`, `2` o `3`: una famiglia mette 1, 2 o 3 card. Ogni auto ha i suoi helper `auto_parcheggio_auto<N>_*` (posizione, indirizzo, foto, nome dell'auto, nome Bluetooth, persona associata, notifica, attività, soglia) e il suo sensore `sensor.auto_parcheggio_auto<N>_posizione`.

**EN** — Each card is tied to one car with `car: 1`, `2` or `3`, so a family can add 1, 2 or 3 cards. Every car has its own helpers `auto_parcheggio_auto<N>_*` (position, address, photo, car name, Bluetooth name, linked person, notification, activity, threshold) and its own sensor `sensor.auto_parcheggio_auto<N>_posizione`.

## Come funziona il salvataggio automatico

1. Ad ogni auto è associata una persona (`input_text.auto_parcheggio_auto<N>_persona`, il nome come in `person.<nome>`). Il telefono di quella persona (app Companion Android) espone `sensor.<persona>_bluetooth_connection`; l'attributo `connected_paired_devices` elenca i dispositivi Bluetooth collegati.
2. In `input_text.auto_parcheggio_auto<N>_bt` scrivi il nome Bluetooth di quell'auto (anche solo un pezzo, più nomi separati da virgola).
3. Quando quel nome sparisce dai dispositivi collegati e resta assente 20 secondi, un'unica automazione chiama `script.auto_parcheggio_salva` con `auto: N`: chiede al telefono una posizione fresca (`request_location_update`), scarta il risultato se il GPS è più impreciso della soglia dell'auto (`input_number.auto_parcheggio_auto<N>_soglia_precisione`, 60 m, fino a 3 tentativi) e salva coordinate, ora e indirizzo sull'auto N. Se sei a casa usa le coordinate della zona Casa.
4. In alternativa, con `input_boolean.auto_parcheggio_auto<N>_usa_attivita` acceso, anche l'uscita dall'attività `in_vehicle` del telefono associato salva la posizione (spento di default: vale anche per bus e treno).
5. Il pulsante della card salva sull'auto della card, con la posizione del telefono di chi preme (la persona dell'utente Home Assistant collegato, altrimenti la persona associata all'auto). La notifica va sempre alla persona associata all'auto.

Metodo ispirato al video https://www.youtube.com/watch?v=JF5k4Pg0IEY (sensore Bluetooth dell'app Companion + `request_location_update`). Su iPhone il sensore Bluetooth non esiste: resta il pulsante manuale.

## Impostazioni (ingranaggio)

L'ingranaggio in alto a destra della card apre le impostazioni dell'auto della card, come nelle altre card smart-home-cards: **nome dell'auto**, **persona associata**, **notifica a ogni parcheggio** (spento = la posizione si registra comunque, senza notifica), **nome Bluetooth dell'auto**, **zona abituale**, **anche quando scendo dall'auto** e **precisione GPS massima**. Sono gli helper `auto_parcheggio_auto<N>_*` del package; le righe compaiono solo se l'helper esiste. Entità personalizzabili con `entity`, `name_entity`, `phone_entity`, `notify_entity`, `activity_entity`, `threshold_entity`, `bt_entity`, `zone_entity`, `photo_entity`.

**EN** — The gear icon opens the settings of the car of that card: car name, linked person, notify on every parking (off = position still saved, no notification), car Bluetooth name, also detect when leaving the car (activity) and maximum GPS accuracy. Rows only appear when the helper exists; every entity can be overridden in the card config.

## Zona abituale di parcheggio

Se lasci di solito l'auto in una zona **vicina a casa** (per esempio dai genitori) e il GPS al chiuso oscilla tra le due zone, imposta la **zona abituale** dell'auto: nell'ingranaggio compare la riga "Zona abituale di parcheggio" (helper `input_text.auto_parcheggio_auto<N>_zona`). Scrivi l'entità zona, per esempio `zone.garage_genitori`; vuoto = Casa (`zone.home`). Quando la persona è in Casa o in quella zona, la sosta si salva al **centro della zona** con il **nome della zona** come indirizzo. Serve il package aggiornato (1.36.0): l'helper nasce con il riavvio. La zona abituale sostituisce Casa come punto di sosta anche quando il telefono risulta a casa. Se non lo usi non cambia nulla.

**EN** — If you usually leave the car in a zone close to home and indoor GPS flips between the two, set the car's **usual zone** in the gear panel (helper `input_text.auto_parcheggio_auto<N>_zona`, e.g. `zone.parents_garage`; empty = Home). When the person is in Home or in that zone, parking is saved at the zone centre, with the zone name as address. Needs the updated package (1.36.0).

## Priorità e controlli sul salvataggio

- **Con il Bluetooth dell'auto ancora collegato non si salva** da "anche quando scendo dall'auto" (attività) né da Android Auto: l'auto non è parcheggiata (es. scarichi la spesa e riparti). Controlla il sensore `bluetooth_connection` del telefono; con il nome Bluetooth vuoto non c'è nessun blocco.
- **Il Bluetooth ha la priorità**: la regola "niente doppioni negli ultimi 3 minuti" vale solo se l'ultimo salvataggio era già Bluetooth; lo stacco del Bluetooth sovrascrive un salvataggio recente da attività o Android Auto.

**EN** — While the car's Bluetooth is still connected, activity and Android Auto do not save (empty Bluetooth name = no block). Bluetooth has priority: the 3-minute duplicate rule only applies when the last save was Bluetooth, so a Bluetooth disconnect overrides a recent activity / Android Auto save.

## Storico delle soste

Il pulsante con l'icona **storico** (orologio con freccia), in alto nella card accanto alla fotocamera, apre un pop-up con tutte le volte che l'auto è stata lasciata, dalla più recente: **data e ora**, **via e città**, **precisione GPS** in metri (se è 0 o manca, la sosta è in una zona e compare "zona"), il **metodo** di rilevamento (Bluetooth, In auto, Android Auto, CarPlay, Pulsante). Toccando una riga si apre il punto su Google Maps. Se l'indirizzo non c'è, vedi le coordinate.

I dati arrivano dallo storico di Home Assistant (recorder) del sensore posizione dell'auto e vengono letti solo quando apri il pop-up. Con `history_days` scegli quanti giorni mostrare (default **10**, da 1 a 365). Attenzione: il recorder di Home Assistant tiene **10 giorni** di storico in modo predefinito, quindi per vedere più giorni alza `purge_keep_days` nella sezione `recorder:` di `configuration.yaml` (e riavvia).

**EN** — The **history** button (top of the card, next to the camera) opens a pop-up listing every time the car was left, newest first: date and time, street and city, GPS accuracy in metres (0 or missing = a zone, shown as "zone") and the detection method. Tap a row to open the spot in Google Maps; without an address you see the coordinates. Data comes from the recorder history of the car position sensor and is loaded only when the pop-up opens. `history_days` sets how many days to show (default **10**, 1-365). Home Assistant's recorder keeps **10 days** by default: raise `purge_keep_days` under `recorder:` to see more.

## Foto dell'auto

Il disegno è quello predefinito. L'icona della fotocamera in alto a destra apre il dialogo **Foto dell'auto**: scegli una foto dal telefono, viene ridimensionata a 1000 px, caricata in Home Assistant (stessa API delle foto persona, serve un utente amministratore) e il suo indirizzo salvato in `input_text.auto_parcheggio_auto<N>_foto`, quindi la vedono tutti i dispositivi. **Usa il disegno** la rimuove. Con `image:` in YAML la foto è fissa.

## Note

- La mappa usa le tessere di OpenStreetMap (nessuna chiave); se il sensore non ha l'indirizzo, la card lo chiede una sola volta per punto a Nominatim (OpenStreetMap) e lo ricorda nel browser.
- Posizione, ora, indirizzo e metodo sono helper (`input_number`, `input_datetime`, `input_text`): reggono riavvio e reload di Home Assistant.
