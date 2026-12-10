# Registro scuola Nuvola (`shc-school-card`)

**IT** — Il registro elettronico **Nuvola** (Madisoft) dentro Home Assistant: voti e medie, compiti, lezioni del giorno, eventi e verifiche, assenze e ritardi, note, comunicazioni da leggere e pagamenti. Foto del figlio o della figlia sulla card, **notifiche** sul telefono (a chi vuoi tu), **frequenza di aggiornamento** a scelta e **calendario scolastico** (vacanze e festività) per non disturbare quando non c'è scuola.

**EN** — The **Nuvola** (Madisoft) school register inside Home Assistant: grades and averages, homework, today's lessons, events and tests, absences and delays, notes, unread messages and payments. A photo of your child on the card, **notifications** on the phone (to whoever you choose), a **refresh frequency** of your choice and a **school calendar** (breaks and holidays) so nothing bothers you when there is no school.

<p align="center"><img src="screenshot/galleria/scuola.gif" width="320" alt="shc-school-card"></p>

## Prima di iniziare ti serve

**IT**

- **Home Assistant** e **smart-home-cards** versione **1.42.0 o più nuova** (Marketplace o HACS).
- Il **nome utente e la password** dell'app **"Nuvola - Tutore Studente"** (quelli dati dalla segreteria della scuola, **non** lo SPID). Se l'account chiede la verifica in due passaggi non funziona.
- L'integrazione **Nuvola Registro** (`nuvola_registro`) di **@Gapman1980**, versione **0.1.0 o più nuova** (vedi "Integrazione e crediti" qui sotto).

**EN** — Home Assistant, smart-home-cards 1.42.0 or newer, the username and password of the "Nuvola - Tutore Studente" app (the ones the school gave you, not SPID; no two-step verification), and the **Nuvola Registro** integration (`nuvola_registro`) by @Gapman1980, version 0.1.0 or newer.

## Integrazione e crediti / Integration and credits

**IT** — Questa card **non** contiene l'integrazione: legge i dati dell'integrazione **Nuvola Registro** (`nuvola_registro`, registro elettronico Nuvola di Madisoft), scritta da **[@Gapman1980](https://github.com/Gapman1980)**. Tutto il merito di parlare con Nuvola e di creare i sensori è suo; questo progetto non la distribuisce, non è affiliato a lui né a Madisoft. Un repository pubblico dell'integrazione non risulta (ricerca fatta il 10/12/2026): chiedila all'autore o usa la copia che ti ha dato. Non abbiamo aperto issue né richieste nel suo repository.

La card funziona con l'integrazione **originale 0.1.0**: tessera e giornata mostrano i suoi sensori (voti, compiti, lezioni, eventi, assenze, note, comunicazioni, pagamenti, ultimo aggiornamento) e il tasto aggiorna. Le funzioni in più compaiono **solo se la tua integrazione le offre**; se mancano, la card non dà errori e semplicemente non le mostra:

| Funzione della card | Cosa serve |
|---|---|
| Tessera, giornata, sezioni nascoste se la scuola non le usa, tasto aggiorna | integrazione originale 0.1.0 |
| Foto caricata dall'ingranaggio, notifiche (persone e stanze Alexa), frequenza di aggiornamento, calendario scolastico, "assenze da giustificare: mostra/nascondi" | un'integrazione che espone il sensore `impostazioni` e le azioni `nuvola_registro.imposta` / `nuvola_registro.prova_notifica` (versione modificata 0.2.x di Simonz82: la card in questo caso mostra l'ingranaggio) |
| Stato "giorno di scuola / vacanza / weekend" preciso | `binary_sensor.<alunno>_giorno_di_scuola` (stessa versione modificata). Senza, la card segnala solo il weekend |
| Foto della card | in alternativa, scrivi l'indirizzo nel campo `image` della card (funziona con qualsiasi versione) |

**EN** — This card does **not** include the integration: it reads the data of the **Nuvola Registro** integration (`nuvola_registro`, Madisoft's Nuvola school register), written by **[@Gapman1980](https://github.com/Gapman1980)**. All credit for talking to Nuvola and creating the sensors is his; this project does not distribute it and is not affiliated with him or Madisoft. No public repository of the integration was found (checked 2026-12-10): ask the author. No issue or pull request was opened in his repository.

The card works with the **original 0.1.0** integration (tile, day pop-up, hidden unused sections, refresh button). Extra features appear **only if your integration provides them** (the `impostazioni` sensor and the `nuvola_registro.imposta` / `nuvola_registro.prova_notifica` actions: photo upload, notifications, refresh frequency, school calendar, "absences to justify" switch; the `giorno_di_scuola` binary sensor: exact school day / holiday status). Without them the card shows no gear and raises no errors. The `image` option always works.

## Installazione, passo per passo

### Passo 1 - L'integrazione

Procurati l'integrazione di @Gapman1980 (vedi sopra). Poi:

1. Copia la cartella `nuvola_registro` dentro `config/custom_components/` (con l'add-on **Samba share** o **File editor**).
2. Riavvia Home Assistant: **Impostazioni > Sistema > pulsante di accensione in alto a destra > Riavvia**.
3. Vai su **Impostazioni > Dispositivi e servizi > Aggiungi integrazione**, cerca **Nuvola**, scrivi nome utente e password.
4. Per ogni alunno nasce un dispositivo **"Scuola Nome"** con tutte le entità. Niente da copiare o rinominare.

### Passo 2 - La card

1. Sul computer premi **Ctrl+F5** (sull'app del telefono: **Impostazioni app > Risoluzione dei problemi > Reimposta cache frontend**).
2. Dashboard > matita (Modifica) > **Aggiungi card** > cerca **Scuola (Nuvola)**.
3. Nel menu **Alunno** scegli il dispositivo (se ne hai uno solo si sceglie da solo). Facoltativi: nome visualizzato e foto.
4. Salva. Tocca la card: si apre la giornata a tutto schermo. Tocca un riquadro (compiti, voto, evento...) per andare dritto a quella parte.

YAML minimo:

```yaml
type: custom:shc-school-card
```

Con più figli usa una card per figlio e scegli l'alunno (`device_id`) nell'editor.

### Passo 3 - Foto, notifiche, aggiornamento, calendario (ingranaggio)

Tocca l'ingranaggio sulla card. Tutto si salva da solo appena cambi un valore e resta nell'integrazione (regge riavvii).

1. **Foto**: **Scegli foto**, selezioni l'immagine dal telefono o dal computer. **Togli foto** per tornare alla lettera iniziale.
2. **Notifiche**: scegli **a chi** mandare come nelle altre card della casa: le **persone** di Home Assistant (la notifica arriva sul loro telefono, riconosciuto dal servizio `notify.mobile_app_...` con il loro nome) e, se vuoi, le **stanze Alexa** (`notify.alexa_media_alexa_<stanza>`, annuncio vocale). Non compare l'elenco di tutti i servizi notify. Premi **Invia notifica di prova**. Poi scegli cosa avvisare:
   - **Novità dal registro** (voti, compiti, note, eventi, assenze, pagamenti: ognuno si può spegnere);
   - **Compiti per domani** a un orario;
   - **Verifica o evento domani** a un orario;
   - **Comunicazioni non lette**, **Assenza da giustificare**, **Pagamento in scadenza** (con i giorni di anticipo);
   - **Voto sotto soglia** (un solo messaggio, mai doppione con "nuovo voto");
   - **Orari silenziosi**: le notifiche arrivate di notte aspettano la mattina.
   In vacanza i promemoria di compiti ed eventi non partono; le novità vere arrivano sempre. Più figli: ognuno ha le sue impostazioni.
3. **Assenze da giustificare**: nell'ingranaggio, sezione "Assenze", scegli se mostrarle come problema (riquadro rosso e notifica, predefinito) o nasconderle (restano solo i numeri normali).
4. **Aggiornamento da Nuvola**: scegli i giorni della settimana con la fascia attiva, da che ora a che ora, ogni quanti minuti leggere dentro la fascia, fuori fascia e in vacanza. Predefiniti: lun-sab 7-20 ogni 5 minuti, altrimenti ogni 30, in vacanza ogni 120.
5. **Calendario scolastico**: le chiusure annunciate da Nuvola tra gli eventi della classe vengono usate da sole. In più ci sono le festività italiane, la Pasqua, le vacanze tipiche lombarde (Natale, Pasqua, carnevale ambrosiano), inizio e fine anno (date indicative: correggile). Puoi aggiungere ponti e giorni di chiusura, una riga per periodo: `2027-02-12..2027-02-13 Ponte`.

Le stesse impostazioni di frequenza e calendario si trovano anche in **Impostazioni > Dispositivi e servizi > Nuvola > Configura**.

## Entità create dall'integrazione (per ogni alunno)

`sensor.scuola_<nome>_ultimo_voto`, `_media_voti`, `_compiti_per_domani`, `_compiti_della_settimana`, `_lezioni_di_oggi`, `_prossimo_evento`, `_assenze`, `_note`, `_comunicazioni_da_leggere`, `_pagamenti_da_fare`, `_ultimo_aggiornamento`, `_impostazioni`; `binary_sensor.scuola_<nome>_giorno_di_scuola` (acceso quando oggi c'è lezione, con motivo e prossimo giorno di scuola); `event.scuola_<nome>_novita`; `button.scuola_<nome>_aggiorna_da_nuvola`. Azioni: `nuvola_registro.aggiorna`, `nuvola_registro.imposta`, `nuvola_registro.prova_notifica`. Evento sul bus: `nuvola_registro_novita` (per le tue automazioni).

## Opzioni della card

| Opzione | Significato |
| --- | --- |
| `device_id` | Alunno (dispositivo Nuvola). Vuoto = il primo trovato |
| `entity` | In alternativa: una qualsiasi entità dell'alunno |
| `name` | Nome visualizzato (predefinito: il nome da Nuvola) |
| `image` | Foto (indirizzo). Se c'è, ha la precedenza sulla foto scelta con l'ingranaggio |
| `full_view` | `true` = mostra subito la giornata completa sotto la tessera, senza pop-up (utile in una vista dedicata, come quelle degli elettrodomestici) |
| `exclude_people` | Persone da non far comparire tra i destinatari delle notifiche, per esempio `[person.auto, person.tablet]` (editor: elenco "Persone da escludere") |

**EN** — Options: `device_id` (student/device, empty = first found), `entity` (any entity of the student), `name` (display name), `image` (photo address, wins over the photo chosen from the gear). Photo, notifications, refresh frequency and calendar are set from the gear on the card and stored by the integration. Without notify recipients nothing is sent. Holidays: closures announced by Nuvola are used automatically, plus Italian holidays, Easter and typical Lombardy breaks (indicative dates, editable).

## Problemi comuni

- **"Integrazione Nuvola non trovata"**: aggiungi l'integrazione (Passo 1) e ricarica la pagina.
- **"Impostazioni non disponibili"**: l'integrazione è più vecchia della 0.2.0, aggiornala.
- **Nessuna notifica**: nell'ingranaggio > Notifiche accendi almeno un telefono e prova con **Invia notifica di prova**; controlla che non siano gli orari silenziosi.
- **Una sezione manca**: la scuola non usa quella parte di Nuvola, la card la nasconde da sola.
