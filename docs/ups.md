# 🔋 Card UPS (`shc-ups-card`)

Stato del gruppo di continuità: online/a batteria, percentuale di carica, carico attuale, autonomia residua. La card più semplice della raccolta — niente popup Impostazioni, va dritta al punto.

| Chiaro | Scuro |
|---|---|
| ![Card UPS](screenshot/ups.png) | ![Card UPS scuro](screenshot/ups-dark.png) |

## Cosa ti serve prima di iniziare

Un UPS collegato via USB/rete al tuo server, esposto in Home Assistant tramite l'integrazione **[NUT (Network UPS Tools)](https://www.home-assistant.io/integrations/nut/)** (supporta la maggior parte delle marche, incluso APC) — Impostazioni → Dispositivi e servizi → Aggiungi integrazione → cerca "NUT". Quell'integrazione crea automaticamente sensori di stato, carica, carico e autonomia: i nomi esatti dipendono dal modello, controllali in Impostazioni → Entità dopo averla configurata.

## 🚀 Metodo veloce: usa il mio package originale

Il package completo — notifiche di caduta/ritorno corrente (con coda differita se manca anche internet), spegnimento/ripristino automatico di alcune luci, manutenzione batteria — è in [`packages/centro_controllo_ups.yaml`](../packages/centro_controllo_ups.yaml). A differenza degli altri package non ha un blocco "impostazioni" unico in cima (è più vecchio), quindi qui sotto trovi l'elenco di cosa cercare e sostituire nel file (Ctrl+F):

| Cerca | Sostituisci con |
|---|---|
| `sensor.ups_stato`, `sensor.ups_carica_batterie`, `sensor.ups_autonomia_della_batteria`, `sensor.ups_tensione_di_ingresso` | i TUOI sensori creati dall'integrazione NUT |
| `sensor.fritzbox` | il TUO sensore di connettività/internet (per capire se manca anche la rete, non solo la corrente) |
| `light.striscia_cucina`, `light.striscia_armadio` | le TUE luci da spegnere/ripristinare al blackout (o cancella questa parte se non ti interessa) |
| `binary_sensor.presenza_salone_occupancy` | il TUO sensore di presenza, se vuoi la stessa logica "ripristina solo se c'è qualcuno" |
| `sensor.presa_nas_power`, `sensor.proxmox_power` | i TUOI sensori di potenza, se li hai (usati solo per un piccolo sensore "NAS Watt" di comodo) |
| `mobile_app_il_tuo_telefono` / `mobile_app_del_partner` | i TUOI `notify.mobile_app_xxx` |
| `chat_id: [111111111, 222222222]` | i TUOI ID chat Telegram (o cancella i blocchi `telegram_bot.send_message` se non lo usi) |

Copialo dentro `/config/packages/` (richiede i [Packages](https://www.home-assistant.io/docs/configuration/packages/) attivi), fai le sostituzioni, riavvia Home Assistant.

## Configurazione minima

```yaml
type: custom:shc-ups-card
name: UPS
status_entity: sensor.ups_status    # unico campo obbligatorio: stato testuale (Online, On Battery, ecc.)
```

## 🖊️ Editor visuale (senza YAML)

Non serve scrivere configurazione a mano: "Aggiungi card" → cerca **"UPS"** → compila i campi, ogni entità si cerca per nome con anteprima. Lo stesso editor si apre anche per modificare una card già aggiunta (pulsante "⋮" sulla card in modalità modifica → "Edit").

![Editor UPS](screenshot/editor-ups.png)

⚠️ **Non scrive `settings_sections` / `actions`**: sono elenchi troppo complessi per un editor a campi. Senza quelli, l'icona ⚙️ sulla card si apre ma mostra solo "Nessuna impostazione configurata" — non è un errore, è normale finché non li aggiungi a mano dal blocco YAML qui sotto (o dal paragrafo "🚀 Metodo veloce" in cima alla guida).

## Campo per campo

| Campo | Obbligatorio | Default | Descrizione |
|---|---|---|---|
| `status_entity` | **Sì** | — | Stato testuale dell'UPS (es. "Online", "On Battery") |
| `name` | No | `"UPS"` | Titolo card |
| `model` | No | — | Testo libero, es. `"APC Back-UPS BE850G2"` |
| `rated_watts` | No | `450` | Potenza nominale dell'UPS, usata come fondo scala della barra di carico |
| `status_code_entity` | No | — | Codice di stato grezzo NUT (es. `OL CHRG`, `OB DISCHRG`). Se c'è, la card lo usa per capire lo stato: `OB` / `DISCHRG` = a batteria; `OL`, `CHRG`, `BOOST`, `TRIM` = online (con `CHRG` il badge dice **IN CARICA**). Senza, legge il testo di `status_entity` ("Online", "Online, Battery Charging", "On Battery") |
| `battery_entity` | No | — | `sensor` percentuale di carica batteria |
| `load_entity` | No | — | `sensor` percentuale di carico attuale |
| `runtime_entity` | No | — | `sensor` autonomia residua stimata (secondi, minuti o ore: la card legge l'unità di misura del sensore; senza unità si considerano secondi) |
| `runtime_low_entity` | No | — | Soglia di autonomia minima configurata sull'UPS stesso, se esposta |
| `input_voltage_entity` | No | — | `sensor` tensione di rete in ingresso |
| `battery_voltage_entity` | No | — | `sensor` tensione della batteria (1.30.0). Compare sulla card e nelle statistiche |
| `last_outage_entity` | No | — | `sensor` o `input_datetime` con data e ora dell'ultimo blackout (1.30.0) |
| `last_outage_auto` | No | `false` | `true` = senza entità, la card cerca nella cronologia l'ultima volta che l'UPS non era "Online" (1.30.0) |
| `last_outage_days` | No | `30` | Quanti giorni di cronologia guardare con `last_outage_auto` (da 1 a 60) |
| `image_scale` | No | `1` | Dimensione della foto/disegno: `1.3` più grande, `0.8` più piccola (1.30.0) |
| `power_entity` | No | — | `sensor` in Watt, se hai anche una presa smart che misura il consumo reale collegato all'UPS (più preciso della sola percentuale di carico) |
| `automation_entity` | No | — | Un'automazione che gestisci tu (es. "spegni i servizi non critici sotto il 20% di batteria") — mostrata come riga informativa/attivabile |
| `automation_entities` | No | `[]` | Elenco di automazioni (novità 1.20.0), ognuna con il suo interruttore nelle impostazioni: `- automation.xxx` oppure `- entity: automation.xxx` + `name: Etichetta`. Si somma a `automation_entity`; i doppioni sono ignorati. Esempio sotto |
| `actions` | No | `[]` | Pulsanti extra con conferma, stesso formato delle altre card — vedi [fritzbox.md](fritzbox.md#actions--pulsanti-con-conferma) per un esempio |
| `settings_sections` | No | `[]` | Vedi [settings-sections.md](settings-sections.md) |

## Esempio completo

```yaml
type: custom:shc-ups-card
name: UPS
model: "APC Back-UPS BE850G2"
image: /local/foto/ups-studio.png   # facoltativo: tua foto (percorso /local/... o URL). Utile con due UPS diversi
status_entity: sensor.ups_status
battery_entity: sensor.ups_battery_charge
load_entity: sensor.ups_load
runtime_entity: sensor.ups_battery_runtime
input_voltage_entity: sensor.ups_input_voltage
rated_watts: 450
```

## 🎛️ Layout classico o centrato

Questa card si può mostrare con la foto a sinistra (**classico**) oppure con la foto al centro in alto (**centrato**). Si sceglie dalla prima riga **Layout** delle Impostazioni: vedi la guida [Layout delle card](layout.md) per attivarla (menu `input_select.layout_ups` e parametro `layout_entity`).

```yaml
layout_entity: input_select.layout_ups
settings_sections:
  - title: Aspetto
    rows:
      - { entity: input_select.layout_ups, label: Layout }
  # ...le altre sezioni
```

| Classico | Centrato |
|---|---|
| ![UPS classico](screenshot/layout/ups-classico-light.png) | ![UPS centrato](screenshot/layout/ups-centrato-light.png) |

## 📈 Grafici

Il pulsante con la **linea che sale** apre il grafico storico in **24 h · 7 gg · 30 gg · da … a**. Il grafico mostra **batteria** e **carico**. Vedi la guida completa: [Grafici](grafici.md).

| Chiaro | Scuro |
|---|---|
| ![Grafico, chiaro](screenshot/grafici/ups-grafico-24h-light.png) | ![Grafico, scuro](screenshot/grafici/ups-grafico-24h-dark.png) |

## 🖼️ Tutte le schermate

Tutti i popup della card, con i dati sensibili (indirizzi IP, nomi, ecc.) oscurati.

**Impostazioni (ingranaggio)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/ups-impostazioni-light.png) | ![](screenshot/popup/ups-impostazioni-dark.png) |

**Statistiche (barrette)**

| Chiaro | Scuro |
|---|---|
| ![](screenshot/popup/ups-statistiche-light.png) | ![](screenshot/popup/ups-statistiche-dark.png) |

### Più automazioni nelle impostazioni (1.20.0)

```yaml
type: custom:shc-ups-card
status_entity: sensor.ups_stato
automation_entities:
  - automation.ups_notifica_blackout
  - entity: automation.ups_spegni_servizi
    name: Spegni servizi sotto il 20%
```

## Tensione della batteria e ultimo blackout (1.30.0), spiegato semplice

### Tensione della batteria

1. Vai su **Impostazioni > Dispositivi e servizi > Entità** e cerca `battery_voltage` (se usi l'integrazione **NUT**, il valore `battery.voltage` dell'UPS diventa un sensore tipo `sensor.ups_battery_voltage`). Se non lo trovi: nell'integrazione NUT apri il dispositivo UPS e controlla che il sensore sia abilitato. Non tutti gli UPS lo comunicano.
2. Scrivi l'ID nella card:

```yaml
battery_voltage_entity: sensor.ups_battery_voltage
```

La tensione compare in una riga sulla card e nelle **Statistiche**. Nell'editor visuale è il campo **Tensione batteria**.

### Data e ora dell'ultimo blackout

Hai **due strade**. Scegline una.

**Strada 1 - senza fare niente (`last_outage_auto`).** La card guarda la cronologia dello stato dell'UPS (`status_entity`) e trova l'ultima volta che non era "Online". Se il blackout è in corso scrive "in corso dal ...". Se non ce n'è nessuno negli ultimi giorni scrive "Nessuno".

```yaml
last_outage_auto: true
last_outage_days: 30      # facoltativo, quanti giorni guardare (da 1 a 60)
```

Limite: funziona finché Home Assistant conserva la cronologia (di solito 10 giorni, vedi `recorder`, `purge_keep_days`).

**Strada 2 - un sensore tuo, che dura per sempre (`last_outage_entity`).** Crea un helper e un'automazione che scrive la data quando l'UPS passa a batteria.

1. **Impostazioni > Dispositivi e servizi > Helper > Crea helper > Data e/o ora**. Nome `UPS ultimo blackout`, scegli **Data e ora**. Si crea `input_datetime.ups_ultimo_blackout`.
2. **Impostazioni > Automazioni e scene > Crea automazione > Modifica in YAML** e incolla (cambia `sensor.ups_status` con il tuo sensore stato):

```yaml
alias: UPS - ricorda ultimo blackout
triggers:
  - trigger: state
    entity_id: sensor.ups_status
    from: Online
actions:
  - action: input_datetime.set_datetime
    target:
      entity_id: input_datetime.ups_ultimo_blackout
    data:
      datetime: "{{ now().strftime('%Y-%m-%d %H:%M:%S') }}"
```

3. Scrivi nella card:

```yaml
last_outage_entity: input_datetime.ups_ultimo_blackout
```

La data compare in una riga sulla card e nelle **Statistiche**. Nell'editor visuale: **Ultimo blackout** (entità) oppure la spunta **Ultimo blackout dalla cronologia**.

### Immagine più grande o più piccola

```yaml
image_scale: 1.3
```

`1` è la dimensione normale. Vedi [opzioni-comuni.md](opzioni-comuni.md).
