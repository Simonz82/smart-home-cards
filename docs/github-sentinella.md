# Sentinella GitHub (`shc-github-card`)

**IT** — Una card per tenere d'occhio **GitHub** da Home Assistant: **interruttore** del controllo automatico, **ogni quante ore** e in **che fascia oraria** gira, **elenco di issue, pull request e discussioni in attesa** (i tuoi repo e quelli di altri), tasto **Controlla ora** e tasto **Apri notifiche GitHub**. Mostra anche quando c'è stato l'ultimo controllo, quando sarà il prossimo e un eventuale errore.

**EN** — A card to keep an eye on **GitHub** from Home Assistant: **switch** for the automatic check, **every how many hours** and in **which time window** it runs, **list of issues, pull requests and discussions waiting** (your repos and other people's), **Check now** button and **Open GitHub notifications** button. It also shows the last check, the next one and any error.

<p align="center"><img src="screenshot/galleria/github.gif" width="320" alt="shc-github-card"></p>

## Come funziona (leggi questo prima)

**IT** — La card **non parla con GitHub da sola**. Legge dei sensori di Home Assistant. Questi sensori leggono un file, `/config/.github_sentinella/summary.json`, che deve scrivere **uno script tuo** (`/config/scripts/github_sentinella.py`) ogni volta che gira. Lo script **non è incluso** in questo repository (usa il tuo token GitHub personale e dipende da cosa vuoi controllare). Quello che trovi qui è tutto il resto: il package con gli helper, l'automazione oraria e lo script "Controlla ora", più la card. Per provare la card **senza scrivere nessuno script** c'è il passo 7 (un file JSON scritto a mano).

**EN** — The card **does not talk to GitHub by itself**. It reads Home Assistant sensors. Those sensors read a file, `/config/.github_sentinella/summary.json`, that **your own script** (`/config/scripts/github_sentinella.py`) must write every time it runs. The script is **not included** in this repository (it uses your personal GitHub token and depends on what you want to watch). Everything else is here: the package with the helpers, the hourly automation and the "Check now" script, plus the card. To try the card **without writing any script** see step 7 (a hand-written JSON file).

## Prima di iniziare ti serve

- **Home Assistant** e **smart-home-cards** versione **1.47.0 o più nuova** (Marketplace o HACS).
- L'editor di file (add-on **File editor** o **Studio Code Server**, si installano da **Impostazioni > App**).
- Per l'uso vero: uno script tuo che scrive il file `summary.json` (vedi "Il file summary.json").

## Installazione, passo per passo

### Passo 1 - Aggiorna la card

1. Apri **HACS** (o **Marketplace**), cerca **smart-home-cards**, premi **Aggiorna** o **Scarica** all'ultima versione.
2. Sul computer premi **Ctrl+F5** (sull'app del telefono: **Impostazioni app > Risoluzione dei problemi > Reimposta cache frontend**).

### Passo 2 - Controlla che i package siano attivi

1. Apri `/config/configuration.yaml`.
2. Cerca queste due righe. Se ci sono già, vai al passo 3. Se mancano, aggiungile **in fondo al file**:

```yaml
homeassistant:
  packages: !include_dir_named packages
```

3. Se esiste già un blocco `homeassistant:`, **non scriverlo due volte**: aggiungi solo la riga `packages: !include_dir_named packages` sotto quello che c'è.
4. Salva.

### Passo 3 - Copia il package

1. Apri [`packages/github_sentinella.yaml`](../packages/github_sentinella.yaml) su GitHub e premi **Copy raw file** (l'icona con i due quadrati).
2. Crea la cartella `/config/packages` se non c'è.
3. Dentro crea il file `/config/packages/github_sentinella.yaml`, incolla tutto e salva.
4. Il package crea queste entità (la card usa proprio questi nomi, **non rinominarli**):

| Cosa | Entità |
|---|---|
| Interruttore | `input_boolean.github_sentinella_attiva` |
| Ogni quante ore (1-12) | `input_number.github_sentinella_ogni_ore` |
| Ora di inizio | `input_datetime.github_sentinella_inizio` |
| Ora di fine | `input_datetime.github_sentinella_fine` |
| Voci in attesa | `sensor.github_sentinella` |
| Controlla ora | `script.github_sentinella_controlla_ora` |

### Passo 4 - Crea la cartella del file

1. Crea la cartella `/config/.github_sentinella` (con il punto davanti).
2. Se vuoi solo provare la card, vai al passo 7. Se hai già il tuo script, fallo scrivere lì il file `summary.json`.

### Passo 5 - Riavvia Home Assistant (completo)

1. **Impostazioni > Sistema > icona di accensione in alto a destra > Riavvia Home Assistant**. Un semplice "ricarica YAML" **non basta**: nascono entità nuove.
2. Aspetta che torni.

### Passo 6 - Aggiungi la card

1. Dashboard > matita (Modifica) > **Aggiungi card** > cerca **GitHub sentinella**.
2. Salva. Non serve scrivere altro: i nomi delle entità sono già quelli del package.

YAML minimo:

```yaml
type: custom:shc-github-card
```

Con tutte le opzioni (i valori scritti sono i predefiniti):

```yaml
type: custom:shc-github-card
title: GitHub                                          # titolo in alto
enable: input_boolean.github_sentinella_attiva         # interruttore
interval: input_number.github_sentinella_ogni_ore      # ogni quante ore
start: input_datetime.github_sentinella_inizio         # ora di inizio
end: input_datetime.github_sentinella_fine             # ora di fine
sensor: sensor.github_sentinella                       # voci in attesa
check_script: script.github_sentinella_controlla_ora   # tasto Controlla ora
notifications_url: https://github.com/notifications    # tasto Apri notifiche
```

Ogni entità è **facoltativa**: se la togli (o non esiste) sparisce solo la sua parte, la card non si rompe. Se non trova **nessuna** entità ti dice cosa fare.

### Passo 7 - Prova subito con un file scritto a mano (senza script)

1. Crea il file `/config/.github_sentinella/summary.json` e incolla questo:

```json
{
  "last_run": "2026-12-24T12:00:00+01:00",
  "last_error": "",
  "mie": 1,
  "altri": 1,
  "altri_vecchie": 0,
  "items": [
    {"tipo": "ISSUE", "repo": "tuonome/tuo-repo", "num": 12, "titolo": "Esempio di issue", "autore": "amico", "last": "amico", "data": "2026-12-23T18:30:00+01:00", "url": "https://github.com/tuonome/tuo-repo/issues/12", "own": true},
    {"tipo": "PR", "repo": "altro/altro-repo", "num": 3, "titolo": "Esempio di pull request", "autore": "tuonome", "last": "altro", "data": "2026-12-22", "url": "https://github.com/altro/altro-repo/pull/3", "own": false}
  ]
}
```

2. Aspetta un minuto (il sensore rilegge il file ogni 60 secondi) oppure premi **Controlla ora** sulla card.
3. Sulla card compaiono 2 voci e il numero 2 in alto.

### Passo 8 - Controlla che funzioni

1. Accendi l'interruttore in alto: sotto compare "Prossimo: ...". Spegnilo: compare "Sentinella spenta".
2. Premi **+** o **−** vicino a "Ogni": il numero cambia e sotto la riga "Gira alle: ..." mostra gli orari.
3. Cambia "dalle" e "alle" nei menu: gli orari si aggiornano. Se "alle" è uguale o minore di "dalle", la fascia attraversa la mezzanotte (per esempio dalle 08:00 alle 00:00 = tutto il giorno e fino a mezzanotte).
4. Tocca una riga dell'elenco: GitHub si apre in una nuova scheda.
5. **Apri notifiche GitHub** apre la pagina delle notifiche in una nuova scheda.

## Come decide gli orari

Il controllo gira **solo a ore piene**. In quell'ora gira se: l'interruttore è acceso, l'ora è dentro la fascia da "dalle" ad "alle" (estremi compresi) e il numero di ore passate dall'inizio si divide esattamente per "ogni N ore". Esempio: dalle 08:00 alle 00:00 ogni 4 ore = **8 · 12 · 16 · 20 · 00**. La card calcola il "Prossimo" con la stessa regola dell'automazione nel package.

## Il file summary.json

È un oggetto JSON con questi campi (tutti facoltativi):

| Campo | Cosa è |
|---|---|
| `last_run` | data e ora dell'ultimo controllo (formato ISO, per esempio `2026-12-24T12:00:00+01:00`) |
| `last_error` | testo dell'errore dell'ultimo controllo, vuoto se tutto bene (la card lo mostra in rosso) |
| `items` | elenco delle voci in attesa (il sensore mostra quante sono) |
| `mie`, `altri`, `altri_vecchie` | contatori; se `altri_vecchie` è maggiore di 0 la card scrive quante voci vecchie di altri non sono mostrate |

Ogni voce di `items`: `tipo` (`ISSUE`, `PR` o `DISC`), `repo` (`proprietario/nome`), `num` (numero), `titolo`, `autore`, `last` (chi ha scritto per ultimo), `data` (ISO o `AAAA-MM-GG`), `url` (deve cominciare con `https://`), `own` (`true` = repo tuo, finisce nel gruppo "I miei repo"; `false` = nel gruppo "Repo di altri").

## Problemi comuni

- **"Custom element doesn't exist: shc-github-card"** -> la card è vecchia o il browser ha la cache vecchia. Aggiorna smart-home-cards (passo 1) e premi **Ctrl+F5**.
- **La card dice "Sentinella GitHub non trovata"** -> il package non è caricato. Controlla che il file sia in `/config/packages/github_sentinella.yaml` (passo 3), che `configuration.yaml` abbia le righe dei package (passo 2) e fai il riavvio completo (passo 5).
- **Manca l'interruttore o la parte "Ogni"** -> manca quell'entità. Vai in **Strumenti per sviluppatori > Stati**, cerca `github_sentinella` e controlla i nomi. Se li hai chiamati diversamente, scrivili nella card (YAML con tutte le opzioni).
- **L'elenco è sempre vuoto e "Ultimo controllo: mai"** -> il file `summary.json` non c'è o è sbagliato. Controlla la cartella `/config/.github_sentinella` (passo 4) e prova con il file del passo 7. Il JSON deve essere valido (le virgolette sono quelle dritte `"`).
- **"Controlla ora" non fa niente di nuovo** -> lo script `shell_command.github_sentinella` lancia `/config/scripts/github_sentinella.py`: se non esiste non succede nulla. Con il file a mano (passo 7) il tasto aggiorna solo la lettura del file.
- **Il tasto "Controlla ora" resta "Controllo in corso..."** -> dura pochi secondi poi dice "Fatto". Se non torna normale, ricarica la pagina.
- **"Prossimo" sembra sbagliato** -> ricorda che conta solo la fascia e le ore piene dall'inizio (vedi "Come decide gli orari").

**EN** — Quick start: 1) update smart-home-cards (1.47.0+) and press Ctrl+F5; 2) make sure `configuration.yaml` has `homeassistant: packages: !include_dir_named packages`; 3) copy [`packages/github_sentinella.yaml`](../packages/github_sentinella.yaml) to `/config/packages/`; 4) create the folder `/config/.github_sentinella`; 5) do a **full restart**; 6) add the card **GitHub sentinella** (`type: custom:shc-github-card`, no options needed); 7) to test without a script, write `/config/.github_sentinella/summary.json` using the example above (fields: `last_run`, `last_error`, `items[]` with `tipo` ISSUE/PR/DISC, `repo`, `num`, `titolo`, `autore`, `last`, `data`, `url`, `own`). The card never talks to GitHub: your own script writes that file. Schedule rule: runs on whole hours only, if the switch is on, the hour is inside `start`..`end` (inclusive; end <= start crosses midnight) and `(hour - start) mod N == 0`. Every entity is optional: a missing one just hides its part. Troubleshooting: "Custom element doesn't exist" -> update + Ctrl+F5; "GitHub sentinel not found" -> package path / package lines in configuration.yaml / full restart; empty list -> check the JSON file and its folder.

## Aspetto

Tre colori di etichetta: azzurro per le **issue**, verde per le **pull request**, ambra per le **discussioni**. Il numero nel badge in alto è quante voci aspettano. L'interruttore, i bordi e il tema chiaro/scuro seguono le altre card **shc**.
