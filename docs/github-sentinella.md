# Sentinella GitHub (`shc-github-card`)

**IT** — Una card per tenere d'occhio **GitHub** da Home Assistant: **interruttore** del controllo automatico, **ogni quante ore** e in **che fascia oraria** gira, **elenco di issue, pull request e discussioni in attesa** (i tuoi repo e quelli di altri), tasto **Controlla ora** e tasto **Apri notifiche GitHub**. Mostra anche quando c'è stato l'ultimo controllo, quando sarà il prossimo e un eventuale errore.

**EN** — A card to keep an eye on **GitHub** from Home Assistant: **switch** for the automatic check, **every how many hours** and in **which time window** it runs, **list of issues, pull requests and discussions waiting** (your repos and other people's), **Check now** button and **Open GitHub notifications** button. It also shows the last check, the next one and any error.

<p align="center"><img src="screenshot/galleria/github.gif" width="320" alt="shc-github-card"></p>

## Come funziona (leggi questo prima)

**IT** — La card **non parla con GitHub da sola**. Legge dei sensori di Home Assistant. Questi sensori leggono un file, `/config/.github_sentinella/summary.json`, che scrive **uno script Python** ogni volta che gira. Lo script è **incluso** in questo repository: [`scripts/github_sentinella.py`](../scripts/github_sentinella.py). Chiede a GitHub quali issue, pull request e discussioni aspettano una tua risposta (nei tuoi repo e in quelli di altri dove hai scritto) e scrive il file. Per farlo gli serve **il tuo token GitHub personale**: è come una chiave che dice a GitHub "sono io". **La chiave non è nel repository** e non deve finirci mai: la crei tu, gratis, in due minuti (passo 1). Il resto: package con gli helper, automazione oraria, script "Controlla ora" e la card. Per provare la card **senza token e senza script** c'è il passo 9 (un file JSON scritto a mano).

**EN** — The card **does not talk to GitHub by itself**. It reads Home Assistant sensors. Those sensors read a file, `/config/.github_sentinella/summary.json`, written by a **Python script** every time it runs. The script is **included** in this repository: [`scripts/github_sentinella.py`](../scripts/github_sentinella.py). It asks GitHub which issues, pull requests and discussions are waiting for your reply (in your repos and in other people's repos where you wrote) and writes the file. It needs **your personal GitHub token** (a key that tells GitHub "it's me"). **The key is not in the repository** and must never be: you create it, for free, in two minutes (step 1). Everything else: package with the helpers, hourly automation, "Check now" script and the card. To try the card **without token and script** see step 9 (a hand-written JSON file).

## Prima di iniziare ti serve

- **Home Assistant** e **smart-home-cards** versione **1.47.0 o più nuova** (Marketplace o HACS).
- L'editor di file (add-on **File editor** o **Studio Code Server**, si installano da **Impostazioni > App**).
- Un account **GitHub** (gratis) per creare il token (passo 1).
- Python 3 sul tuo Home Assistant: c'è già in Home Assistant OS e nei container ufficiali, non devi installare niente.

## Installazione, passo per passo

### Passo 1 - Crea il tuo token GitHub (la "chiave")

Il token serve solo allo script, per **leggere** cosa succede nei repository **pubblici**. Non può scrivere, commentare o cancellare niente (se lo crei come sotto).

1. Entra su [github.com](https://github.com) e accedi.
2. In alto a destra clicca sulla **tua foto** > **Settings**.
3. In fondo al menu a sinistra: **Developer settings**.
4. **Personal access tokens** > **Fine-grained tokens** > **Generate new token**.
5. **Token name**: scrivi per esempio `Home Assistant sentinella`.
6. **Expiration** (scadenza): scegli una durata, per esempio **1 anno**. GitHub consiglia di non lasciare token senza scadenza. Segnati la data: quando scade lo script smette di funzionare e devi rifare questo passo (la card mostra l'errore, vedi "Problemi comuni").
7. **Repository access**: scegli **Public repositories (read-only)**.
8. **Permissions**: **non aggiungere niente**. Lascia tutto com'è.
9. Premi **Generate token**. GitHub mostra il token **una volta sola** (comincia con `github_pat_`): copialo subito, ti serve al passo 5. Se lo perdi, ne crei un altro.

Cosa dice la documentazione GitHub, per essere sicuri:

- I token fine-grained **includono sempre l'accesso in sola lettura a tutti i repository pubblici** ([Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)). I permessi aggiuntivi servono solo per i repository **privati** ([Permissions required for fine-grained personal access tokens](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens)).
- Lo script usa solo dati pubblici: elenco dei tuoi repo, issue/PR e commenti, ricerca (Search) e le discussioni (GraphQL). Con questo tipo di token è stato **provato e funziona** su un Home Assistant reale (autore dello script).
- Nelle liste di GitHub **non esiste un permesso "Discussions"** per i dati pubblici. Se l'elenco funziona ma `last_error` dice "parziale: ... RuntimeError" (o simile) sui repo con le discussioni, usa un **token classic** (stesso menu > **Tokens (classic)**) con la sola casella **`public_repo`**: è quello che la guida GitHub per le discussioni indica per i repo pubblici ([Using the GraphQL API for Discussions](https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions)).
- Se vuoi controllare anche **repo privati tuoi**: nel token scegli quei repo (o All repositories) e dai **Issues: Read-only** e **Pull requests: Read-only** (e **Discussions** se compare nella lista).
- Limiti di GitHub (non li raggiungi): 5.000 richieste REST/ora, 30 ricerche/minuto, 5.000 punti GraphQL/ora per utente. Con 1 controllo ogni 4 ore sei lontanissimo.

### Passo 2 - Aggiorna la card

1. Apri **HACS** (o **Marketplace**), cerca **smart-home-cards**, premi **Aggiorna** o **Scarica** all'ultima versione.
2. Sul computer premi **Ctrl+F5** (sull'app del telefono: **Impostazioni app > Risoluzione dei problemi > Reimposta cache frontend**).

### Passo 3 - Controlla che i package siano attivi

1. Apri `/config/configuration.yaml`.
2. Cerca queste due righe. Se ci sono già, vai al passo 4. Se mancano, aggiungile **in fondo al file**:

```yaml
homeassistant:
  packages: !include_dir_named packages
```

3. Se esiste già un blocco `homeassistant:`, **non scriverlo due volte**: aggiungi solo la riga `packages: !include_dir_named packages` sotto quello che c'è.
4. Salva.

### Passo 4 - Copia il package

1. Apri [`packages/github_sentinella.yaml`](../packages/github_sentinella.yaml) su GitHub e premi **Copy raw file** (l'icona con i due quadrati).
2. Crea la cartella `/config/packages` se non c'è.
3. Dentro crea il file `/config/packages/github_sentinella.yaml`, incolla tutto e salva.
4. **Cambia una cosa**: nella riga `shell_command` sostituisci `TUO_LOGIN_GITHUB` con il tuo nome utente GitHub (quello nell'indirizzo del tuo profilo: `github.com/TUO_LOGIN_GITHUB`). Salva.
5. Il package crea queste entità (la card usa proprio questi nomi, **non rinominarli**):

| Cosa | Entità |
|---|---|
| Interruttore | `input_boolean.github_sentinella_attiva` |
| Ogni quante ore (1-12) | `input_number.github_sentinella_ogni_ore` |
| Ora di inizio | `input_datetime.github_sentinella_inizio` |
| Ora di fine | `input_datetime.github_sentinella_fine` |
| Voci in attesa | `sensor.github_sentinella` |
| Controlla ora | `script.github_sentinella_controlla_ora` |

### Passo 5 - Cartella, token e script

1. Crea la cartella `/config/.github_sentinella` (con il punto davanti).
2. Dentro crea un file chiamato **`token`** (senza estensione) e incolla **solo** il token del passo 1, su una riga. Salva.
3. **Proteggi il file** (solo se hai il terminale, add-on *Terminal & SSH*): `chmod 700 /config/.github_sentinella && chmod 600 /config/.github_sentinella/token`. Se non puoi, salta: il token resta comunque dentro `/config`.
4. **Mai** il token in `secrets.yaml` pubblici, nei repository, negli screenshot, nei messaggi o nei forum. Se usi **git** per `/config`, aggiungi al file `.gitignore` la riga `.github_sentinella/`. Se per sbaglio lo mostri a qualcuno: vai su GitHub > Settings > Developer settings > il token > **Delete**, e creane uno nuovo.
5. Crea la cartella `/config/scripts` se non c'è. Apri [`scripts/github_sentinella.py`](../scripts/github_sentinella.py) su GitHub, **Copy raw file**, crea `/config/scripts/github_sentinella.py`, incolla e salva.
6. Se vuoi solo provare la card senza token, salta i punti 2-5 e vai al passo 9.

### Passo 6 - Riavvia Home Assistant (completo)

1. **Impostazioni > Sistema > icona di accensione in alto a destra > Riavvia Home Assistant**. Un semplice "ricarica YAML" **non basta**: nascono entità nuove.
2. Aspetta che torni.

### Passo 7 - Aggiungi la card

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

### Passo 8 - Prima prova con lo script vero

1. Sulla card premi **Controlla ora** (oppure Strumenti per sviluppatori > Azioni > `script.github_sentinella_controlla_ora` > Esegui).
2. Dopo pochi secondi (fino a 1 minuto) la card mostra le voci in attesa e "Ultimo controllo: adesso". Se non c'è niente in attesa, l'elenco è vuoto ed è **giusto così**.
3. La **prima volta** lo script non manda notifiche: si limita a ricordare cosa c'era. Dalla volta dopo ti avvisa (se hai attivato la notifica nel package) solo delle **novità**.
4. Per vedere l'elenco anche dal terminale: `python3 /config/scripts/github_sentinella.py --owner TUO_LOGIN_GITHUB --list`.

### Passo 9 - (facoltativo) Prova la card con un file scritto a mano, senza token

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

### Passo 10 - Controlla che funzioni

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

- **"Custom element doesn't exist: shc-github-card"** -> la card è vecchia o il browser ha la cache vecchia. Aggiorna smart-home-cards (passo 2) e premi **Ctrl+F5**.
- **La card dice "Sentinella GitHub non trovata"** -> il package non è caricato. Controlla che il file sia in `/config/packages/github_sentinella.yaml` (passo 4), che `configuration.yaml` abbia le righe dei package (passo 3) e fai il riavvio completo (passo 6).
- **Manca l'interruttore o la parte "Ogni"** -> manca quell'entità. Vai in **Strumenti per sviluppatori > Stati**, cerca `github_sentinella` e controlla i nomi. Se li hai chiamati diversamente, scrivili nella card (YAML con tutte le opzioni).
- **L'elenco è sempre vuoto e "Ultimo controllo: mai"** -> il file `summary.json` non c'è o è sbagliato. Controlla la cartella `/config/.github_sentinella` (passo 5) e prova con il file del passo 9. Il JSON deve essere valido (le virgolette sono quelle dritte `"`).
- **"Controlla ora" non fa niente di nuovo** -> lo script `shell_command.github_sentinella` lancia `/config/scripts/github_sentinella.py`: se non esiste non succede nulla (passo 5). Con il file a mano (passo 9) il tasto aggiorna solo la lettura del file.
- **La card mostra un errore tipo `HTTPError 401`** -> token sbagliato, scaduto o cancellato. Crea un nuovo token (passo 1) e sostituisci il contenuto del file `/config/.github_sentinella/token`.
- **Errore `HTTPError 403`** -> troppe richieste (limite GitHub) o il token non ha accesso: aspetta un'ora; con "ogni 4 ore" non dovrebbe succedere. Se non passa, controlla che il token sia "Public repositories (read-only)".
- **Errore `FileNotFoundError`** -> manca il file `/config/.github_sentinella/token` (passo 5) o ha un altro nome.
- **Errore "manca --owner"** (nei log) -> nel package non hai sostituito `TUO_LOGIN_GITHUB` con il tuo nome utente (passo 4).
- **Il sensore è vuoto / "unknown"** -> `summary.json` non esiste ancora: premi **Controlla ora**, aspetta un minuto e guarda la cartella `/config/.github_sentinella`.
- **"Controlla ora" non cambia niente e non c'è errore** -> l'ultima volta non c'era nulla in attesa, oppure lo script non è in `/config/scripts/` (passo 5).
- **Il tasto "Controlla ora" resta "Controllo in corso..."** -> dura pochi secondi poi dice "Fatto". Se non torna normale, ricarica la pagina.
- **"Prossimo" sembra sbagliato** -> ricorda che conta solo la fascia e le ore piene dall'inizio (vedi "Come decide gli orari").

**EN** — Quick start: 1) create a GitHub **fine-grained token** (avatar > Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token; expiration e.g. 1 year; Repository access = **Public repositories (read-only)**; add **no** permissions: GitHub always gives fine-grained tokens read-only access to public repositories). If discussions fail with a partial error, use a classic token with only `public_repo`; 2) update smart-home-cards (1.47.0+) and press Ctrl+F5; 3) make sure `configuration.yaml` has `homeassistant: packages: !include_dir_named packages`; 4) copy [`packages/github_sentinella.yaml`](../packages/github_sentinella.yaml) to `/config/packages/` and replace `TUO_LOGIN_GITHUB` with your GitHub login; 5) create `/config/.github_sentinella/token` with the token only (chmod 600; add `.github_sentinella/` to `.gitignore` if you use git; never share it) and copy [`scripts/github_sentinella.py`](../scripts/github_sentinella.py) to `/config/scripts/`; 6) do a **full restart**; 7) add the card **GitHub sentinella** (`type: custom:shc-github-card`); 8) press **Check now** (the first run sends no notification, it only remembers the state); optional: uncomment the notify block in the package script and use your own `notify.*` service. Without token you can test the card with a hand-written `summary.json` (fields: `last_run`, `last_error`, `items[]` with `tipo` ISSUE/PR/DISC, `repo`, `num`, `titolo`, `autore`, `last`, `data`, `url`, `own`). Schedule rule: runs on whole hours only, if the switch is on, the hour is inside `start`..`end` (inclusive; end <= start crosses midnight) and `(hour - start) mod N == 0`. Every entity is optional. Troubleshooting: `HTTPError 401` = token wrong/expired; `403` = rate limit or no access; `FileNotFoundError` = token file missing; "missing --owner" = login not set in the package; "Custom element doesn't exist" -> update + Ctrl+F5; "GitHub sentinel not found" -> package path / package lines / full restart.

## Aspetto

Tre colori di etichetta: azzurro per le **issue**, verde per le **pull request**, ambra per le **discussioni**. Il numero nel badge in alto è quante voci aspettano. L'interruttore, i bordi e il tema chiaro/scuro seguono le altre card **shc**.
