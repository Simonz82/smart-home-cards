# Notifiche personalizzate (Push + Telegram + Alexa)

Ogni card ha, nel suo popup Impostazioni, uno o più interruttori tipo "Notifica Push" / "Notifica Alexa". **La card non manda nessuna notifica da sola**: quegli interruttori sono solo delle preferenze (`input_boolean`) lette da un'automazione.

**Le automazioni sono già scritte e pronte nei miei package originali, in [`../packages/`](../packages/)** — vedi il paragrafo "🚀 Metodo veloce" in cima alla guida di ogni card per sapere quale file usare e cosa cambiare. Questa pagina spiega solo il **pattern generale** usato in tutte, utile se vuoi aggiungere una notifica in più che non è già coperta.

## L'idea generale

1. Crei due helper `input_boolean` per ogni cosa che vuoi poter notificare, uno per ogni "canale":
   - `input_boolean.notify_push_xxx` → notifica sul cellulare (app Home Assistant Companion).
   - `input_boolean.notify_alexa_xxx` → annuncio vocale su un dispositivo Alexa.
2. Li aggiungi alla card (vedi [settings-sections.md](settings-sections.md)) così puoi accenderli/spegnerli dal popup Impostazioni, senza dover aprire Impostazioni → Helper ogni volta.
3. Scrivi **una automazione** che, quando succede l'evento che ti interessa, controlla quegli interruttori e manda la notifica solo se sono accesi.

## Scegliere il canale: push app e/o Telegram (dal 1.35.0)

I package ora hanno **due interruttori generali e indipendenti**, uno per canale. Puoi accenderne uno, l'altro o tutti e due:

| Interruttore | Cosa comanda | Predefinito |
|---|---|---|
| `input_boolean.notifiche_push` | notifiche push sull'app Home Assistant | **acceso** (come prima) |
| `input_boolean.notifiche_telegram` | notifiche Telegram | **spento** |
| `input_text.notifiche_telegram_chat_id` | a chi mandare su Telegram: uno o più chat ID separati da virgola, per esempio `111111111, 222222222` | vuoto |

Come attivarli, passo per passo:

1. Copia [`packages/notifiche_canali.yaml`](../packages/notifiche_canali.yaml) in `/config/packages/` (richiede i [Packages](https://www.home-assistant.io/docs/configuration/packages/) attivi). Crea i tre helper qui sopra.
2. Copia anche gli altri package che ti servono (lavatrice, energia, UPS...): le loro notifiche leggono già i due interruttori.
3. Riavvia Home Assistant (Strumenti per sviluppatori > Controlla configurazione > Riavvia).
4. Per Telegram: aggiungi l'integrazione **Telegram bot** (Impostazioni > Dispositivi e servizi), scrivi il tuo chat ID in `input_text.notifiche_telegram_chat_id` e accendi `input_boolean.notifiche_telegram`. Se lasci il chat ID vuoto, il bot scrive alla prima chat consentita.
5. Per vederli e cambiarli da una card, mettili nel popup Impostazioni ([settings-sections.md](settings-sections.md)):

```yaml
settings_sections:
  - title: Notifiche
    rows:
      - entity: input_boolean.notifiche_push
        label: Push sull'app
      - entity: input_boolean.notifiche_telegram
        label: Telegram
```

Come si combinano con gli interruttori di ogni evento: la notifica parte solo se **l'evento è attivo** (per esempio `notify_push_elettrodomestici_1`) **e il canale è acceso**. Nei package ogni azione `notify.mobile_app_*` / `notify.gruppo_*` è dentro una condizione su `notifiche_push`, ogni `telegram_bot.send_message` dentro una condizione su `notifiche_telegram`. Per aggiungere il canale ai tuoi package scrivi:

```yaml
- if:
    - condition: state
      entity_id: input_boolean.notifiche_telegram
      state: "on"
  then:
    - action: telegram_bot.send_message
      data:
        chat_id: "{{ states('input_text.notifiche_telegram_chat_id').split(',') | map('trim') | map('int', 0) | reject('eq', 0) | list }}"
        message: "Il tuo messaggio"
```

Nota per chi aggiorna: prima di questa versione i messaggi Telegram partivano insieme alle push. Ora Telegram è un canale a parte e parte solo se accendi `notifiche_telegram`.

Le push invece si fermano solo se `input_boolean.notifiche_push` esiste ed è **spento**: se copi un solo package senza `notifiche_canali.yaml`, le push partono come prima.

## Esempio completo: notifica fine ciclo lavatrice

Helper da creare (Impostazioni → Dispositivi e servizi → Helper → Aggiungi helper → Interruttore):
- `input_boolean.notify_push_lavatrice`
- `input_boolean.notify_alexa_lavatrice`

Automazione:

```yaml
alias: "Notifica fine ciclo lavatrice"
trigger:
  - platform: state
    entity_id: sensor.lavatrice_operation_state
    to: "finished"
action:
  - if:
      - condition: state
        entity_id: input_boolean.notify_push_lavatrice
        state: "on"
    then:
      - service: notify.mobile_app_il_tuo_telefono   # sostituisci col tuo notify.mobile_app_xxx
        data:
          title: "Lavatrice"
          message: "Ciclo terminato ✅"
  - if:
      - condition: state
        entity_id: input_boolean.notify_alexa_lavatrice
        state: "on"
    then:
      - service: notify.alexa_media_cucina           # richiede l'integrazione HACS "Alexa Media Player"
        data:
          message: "La lavatrice ha finito il ciclo"
          data:
            type: announce
```

Puoi copiare lo stesso schema per qualsiasi altra notifica: cambia solo l'`entity_id` del trigger e i due `input_boolean` di preferenza.

## Notifiche con fascia oraria

Alcune card (Energia, FritzBox) hanno anche due `input_datetime` per "non disturbare" fuori da una certa fascia oraria (es. non avvisare di notte). Nell'automazione basta aggiungere una condizione in più:

```yaml
condition:
  - condition: time
    after: input_datetime.orario_inizio_notifiche_xxx
    before: input_datetime.orario_fine_notifiche_xxx
```

## Cosa serve per Alexa

Le notifiche Alexa **non** sono native in Home Assistant: servono l'integrazione [Alexa Media Player](https://github.com/alandtse/alexa_media_player) (si installa da HACS) e un dispositivo Alexa già collegato al tuo account Amazon. Se non ti interessa Alexa, ignora semplicemente gli interruttori `notify_alexa_xxx` — lascia solo quelli push, funziona lo stesso.
