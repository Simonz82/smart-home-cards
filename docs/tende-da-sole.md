# 🪟 Card Tende da sole (`shc-awning-card`)

> **Nuova - feedback benvenuto (richiesta nell'issue #46).** Provata con entità simulate (aperta, chiusa, in movimento, posizione, inclinazione, vento forte, non disponibile).

<p align="center"><img src="screenshot/galleria/tende-da-sole.gif" width="320" alt="Card tende da sole"></p>

Una card per la tua tenda da sole (o per una tapparella, una veneziana): vedi se è aperta o chiusa, la apri, la chiudi, la fermi e, se la tua tenda lo sa fare, la porti a una posizione precisa o ne regoli l'inclinazione. Vento e sole sono **facoltativi** e **solo da mostrare**: la card non comanda mai nulla da sola.

## Cosa vedi

- **Il disegno animato**: la tenda si estende (o la tapparella scende) in base alla posizione vera, con il sole che gira piano; durante il movimento la barra lampeggia.
- **Lo stato** (in alto): *Aperta*, *Aperta 60%*, *In apertura*, *In chiusura*, *Chiusa*.
- **Le righe di dettaglio**: stato, posizione, inclinazione, vento, sole (le ultime tre solo se disponibili).
- **Il grafico** (icona in alto): compare solo se hai indicato un sensore di vento o di sole.

## I comandi

I comandi compaiono **solo se la tua tenda li supporta** (la card legge le funzioni che l'entità dichiara).

| Comando | Cosa fa |
|---|---|
| **Apri** / **Stop** / **Chiudi** | i tre pulsanti classici |
| **Posizione** (cursore) | porta la tenda a una posizione precisa, 0-100 % (solo se supporta la posizione) |
| **Inclinazione** (cursore) | regola l'inclinazione delle lamelle (solo se supporta l'inclinazione in percentuale) |
| **Inclina apri / Inclina chiudi** | se l'inclinazione è solo a due posizioni |

Toccando il disegno si apre la scheda completa dell'entità. Il pulsante ℹ mostra i dettagli.

## Come installarla (passo passo)

1. Controlla che la tenda sia in Home Assistant: **Impostazioni → Dispositivi e servizi**.
2. Trova il nome dell'entità: **Strumenti per sviluppatori → Stati**, scrivi `cover.` nel filtro (per esempio `cover.tenda_terrazzo`).
3. Nella tua dashboard: **Modifica → Aggiungi card → cerca "Tende da sole"**. Si apre l'editor visuale: scegli la tenda e, se vuoi, i sensori.
4. Se preferisci scrivere la configurazione, usa l'esempio qui sotto.

## Esempio minimo

```yaml
type: custom:shc-awning-card
entity: cover.tenda_terrazzo
```

## Esempio completo

```yaml
type: custom:shc-awning-card
name: Tenda terrazzo
entity: cover.tenda_terrazzo
style: awning            # awning = tenda da sole (si estende), blind = tapparella (scende)
invert: false            # true se il disegno si muove al contrario rispetto alla tua tenda
wind_entity: sensor.vento_velocita      # facoltativo, solo mostrato
wind_warn: 30                           # facoltativo: da questo valore il vento si evidenzia (solo avviso, nessun comando)
sun_entity: sensor.sole_lux             # facoltativo, solo mostrato
```

## Opzioni

| Opzione | Obbligatoria | Cosa fa |
|---|---|---|
| `entity` | sì | l'entità `cover.*` della tenda |
| `name` | no | il titolo della card |
| `style` | no | `awning` (predefinito, tenda che si estende) o `blind` (tapparella che scende) |
| `invert` | no | `true` per invertire il disegno (se per la tua tenda "aperta" è il contrario) |
| `icon` | no | un'altra icona, per esempio `mdi:window-shutter` |
| `wind_entity` | no | sensore del vento, solo mostrato (riga e grafico) |
| `wind_warn` | no | valore del vento da cui la card evidenzia il messaggio "Vento forte" (non comanda niente) |
| `sun_entity` | no | sensore del sole o della luce, solo mostrato (riga e grafico) |
| `automation_entity` / `automation_entities` | no | automazioni da accendere e spegnere dalle Impostazioni della card (vedi [opzioni comuni](opzioni-comuni.md)) |
| `image_scale` | no | ingrandisce o rimpicciolisce il disegno (vedi [opzioni comuni](opzioni-comuni.md)) |

## Se qualcosa non torna

- **Il disegno si muove al contrario** (la tenda è chiusa ma il disegno la mostra aperta): imposta `invert: true`.
- **Manca il cursore della posizione**: la tua tenda non dichiara la posizione (succede con molti motori a soli tre comandi); restano Apri / Stop / Chiudi.
- **Non vedo l'inclinazione**: compare solo se l'entità la supporta.
- La card **non chiude da sola** la tenda quando c'è vento: se vuoi quell'automatismo crealo tu in Home Assistant e collegalo con `automation_entity` per accenderlo e spegnerlo dalla card.
