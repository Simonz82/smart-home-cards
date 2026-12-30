# Changelog

## 1.49.0 (prepared 2026-12-30): gaming PC in the console artwork (#47)

- **`shc-appliance-clone-card` - `console_model: pc` (issue #47, thanks @flbsoft)**: a brand-free gaming PC tower (original SVG drawing) next to the console models, also in the visual editor. Fans and lights are animated while running; greyed out and still otherwise. The other models do not change.
- Fix: an unexpected `console_model` value such as `constructor` now falls back to `ps5` instead of breaking the drawing.

## Unreleased: docs and examples only (no change to the JS, no release)

- **Discussion #32, second water meter without the terminal**: two ready-made files in `examples/giardino/` (`acqua_contatore_impulsi_giardino.yaml` and `consumi_acqua_giardino.yaml`), already renamed to `acqua_giardino_*` (no clash with the home package), without washing machine / dishwasher parts. Only the lines marked `CAMBIA` are left to edit (pulse sensor, optional valve, notify). `docs/acqua.md` section "Secondo contatore" now starts from these files and gives the card YAML (`helpers_prefix`, `washer_entity: false`, `dishwasher_entity: false`); the `sed` command stays as an advanced alternative.

## 1.48.0 (prepared 2026-12-27): new sun awning card (#46)

- **New card `shc-awning-card` ("Tende da sole", issue #46, thanks @ambaradaus-bit)**: any `cover.*` entity as a sun awning (extends) or roller blind (`style: blind`, comes down). Animated drawing that follows the real position, Open / Stop / Close, position slider and tilt (slider or open/close buttons) only when the entity supports them, status (open, open 60%, opening, closing, closed), optional `wind_entity` / `sun_entity` (display only, with history graph) and optional `wind_warn` (only highlights a message, never sends a command), `invert` for covers that move the other way. Visual editor, it/en/nl. Guide: `docs/tende-da-sole.md`.
- **`shc-water-card` - history pop-up (discussion #32, thanks @rbattistella1974)**: tap the Today / Week / Month / Year tiles to open **Usage history** and browse the past with ◀ ▶ (also after the new year): year = total and 12 monthly bars (tap a month to open it), month = total and daily bars, week = total and 7 daily bars, day = total and 24 hourly bars. Cost shown where a price is set. Data from `recorder/statistics_during_period` (long-term statistics, kept forever): no new helpers, package unchanged. Texts it/en/nl; guide section in `docs/acqua.md`.
- **`shc-water-card` - second meter (discussion #32)**: new options `helpers_prefix` (default helper names `acqua_*` become `<prefix>_*`, e.g. `acqua_giardino`, to use a copy of the package with its own helpers) and `helpers: false` (no helpers at all, no gear). Without them nothing changes. Guide section "Secondo contatore" in `docs/acqua.md` with the exact `sed` command to copy the package.

## 1.47.0 (prepared 2026-12-24): new GitHub sentinel card + the script that feeds it

- **New card `shc-github-card` ("GitHub sentinella")**: switch for an automatic GitHub check, "every N hours" with + / - and the time window ("from ... to ...", end <= start crosses midnight) with a live preview of the hours it will run, last / next check (the next one is computed with the same rule as the automation), discreet error line, list of waiting issues, pull requests and discussions in two groups ("My repos" / "Other people's repos", each row opens GitHub in a new tab), **Check now** button (with a short busy / done feedback) and **Open GitHub notifications** button. Every entity is optional: a missing one hides only its part. Visual editor (it / en / nl) and new package `packages/github_sentinella.yaml` (helpers, sensor reading `summary.json`, check script, hourly automation). 
- **New `scripts/github_sentinella.py` (standard library only, no token inside)**: the script that writes `summary.json`. Lists issues, pull requests and discussions waiting for your reply in your repos and, via the Search API, in other people's repos where you are involved (bots ignored, other people's repos only from the last 30 days). Your login comes from `--owner`, the token is read from `/config/.github_sentinella/token` (or `--token-file`), folder with `--dir`; options `--list`, `--notify`, `--prima-volta-tutto`; on any error it leaves the state untouched and never prints the token. The package now runs it (replace `TUO_LOGIN_GITHUB` with your GitHub login) and has an optional, commented-out notification with your own `notify` service. Step by step guide (how to create the token, where to put it): `docs/github-sentinella.md`.

## 1.46.0 (prepared 2026-12-22): Proxmox card - one meter bar per extra disk

- **`shc-proxmox-card` - extra disk bars on the front**: every entry of `disks:` from the second one on that has a `usage` sensor now gets its own meter bar right after "Disk" (same look and tap-for-history as the NAS volumes; label = `label`, else `name`, else "Disco 2", ...). New optional key **`disks[0].label`** renames the first bar (default "Disco"). Nothing changes without these options: the Statistics popup and the old `disk_health2` / `sensors.disk2_*` configs work as before.
- Climate vane blinds icon (#43) was already in 1.45.0.

## 1.45.0 (prepared 2026-12-19): water night watch fixes (#32), climate vane blinds icon (#43)

- **`shc-water-card` + `packages/consumi_acqua.yaml` - night watch fixes (issue #32, thanks @rbattistella1974)**: (1) the red night alert no longer shows outside the night window (it was showing the previous night's total as soon as you enabled the watch); (2) the night counter now restarts from zero at the start of the window (the card reloads at that moment instead of waiting up to 5 minutes) and when you switch the watch on or change the hours during the night; (3) new **night litres limit** in the gear pop-up (`input_number.acqua_notte_litri`, option `night_limit_entity`), also used by the package: the night notification now fires only above the limit (0 = every litre, as before), using the new `utility_meter` `sensor.acqua_notte_consumo` reset by the new automation `acqua_notte_azzera`; (4) the night label shows full times ("Notte dalle 19:30 alle 06:00"). After updating the package do a full restart.
- **`shc-climate-card` - vane sensor icon (issue #43)**: the door icon is replaced by blinds/louvre icons (`mdi:blinds-horizontal` open, `mdi:blinds-horizontal-closed` closed), more coherent for an air conditioner vane.

## 1.44.0 (released 2026-12-16): climate vane sensor and temperature tap (#43), water alarm signal and silence button (#32)

- **`shc-climate-card` - vane/door sensor (issue #43, thanks @giandena)**: new optional `vane_entity` (binary_sensor or sensor) shows an open (green) / closed door icon in the card header, for air conditioners that are not Wi-Fi and are driven by IR/Broadlink with a door sensor on the vane; tap = history of the sensor. Optional `vane_name`. Visual editor field included (it/en/nl).
- **`shc-climate-card` - tap on the room temperature (issue #43)**: with an external `temperature_entity` the tap on the temperature line now opens that sensor's history (more-info) instead of the climate dialog. New option `temperature_tap: climate` keeps the old behaviour.
- **`shc-water-card` + `packages/consumi_acqua.yaml` - alarm signal (issue #32, thanks @rbattistella1974)**: new `input_boolean.acqua_allarme`, switched on by script `acqua_segnale_allarme` for every alarm (leak, strong second alert, valve closed, night usage), even with push/Telegram off. Mode from the gear pop-up (`input_select.acqua_allarme_modo`): `fisso` stays on until **Reset** on the card (with confirmation), `impulso` turns off after 5-20 s (`input_number.acqua_allarme_secondi`). Meant for Node-RED / PLC / sirens.
- **`shc-water-card` + package - silence the night alert (issue #32)**: button **Tacita fino alla prossima notte** (with confirmation) writes the start of the next night watch to `input_datetime.acqua_tacita_fino`; until then card, notifications and signal of the night alert stay quiet, a grey bar shows until when and has **Riattiva**. Leaks cannot be silenced.
- All new helpers are optional: without them the card and the alerts behave exactly as before. After updating the package do a full restart.

## 1.43.0 (released 2026-12-11): climate package fix (#41), optional max fan speed and room target, school card pop-ups (1.42.1)

- **`packages/clima.yaml` - fan automation fix (issue #41, thanks @drakmanga)**: the check `state_attr(clima, 'fan_mode') != ventola` compared a number with a text for numeric speeds (the script variable `'3'` becomes the number `3`, the entity attribute is the text `"3"`), so `climate.set_fan_mode` was sent at every run (every 5 minutes and at every sensor change) - a waste with limited cloud APIs such as Daikin Onecta. Now both sides are compared as text: `(state_attr(clima, 'fan_mode') | string) != (ventola | string)`. It was the only comparison of this kind in the file.
- **`packages/clima.yaml` - optional max fan speed (issue #41)**: new helper `input_number.clima_salone_ventola_max` (0-5). `0` (default, or helper missing) = the usual scale `auto` / `3` / `2`. From `1` to `5` = numeric scale without `auto` up to the chosen maximum (gap 1 degree or more: max, less: max-1, reached: max-2, never below 1).
- **`packages/clima.yaml` + `shc-climate-card` - optional room target (issue #41)**: new `input_boolean.clima_salone_obiettivo_stanza_attivo`, `input_number.clima_salone_obiettivo_stanza`, `input_number.clima_salone_scarto_riscaldamento` and `input_number.clima_salone_scarto_raffrescamento` (separate heat / cool offsets, 0-10 degrees) and a new automation that sets the split setpoint to room target + heating offset (heat) or room target - cooling offset (cool), rounded to the climate step and limited to its min / max, sent only when it changes. The automatic fan then computes the gap on the room target. The card has the new option **`room_target_entity`** (`input_number` / `number`, also in the visual editor): + / - and the red needle work on the room target, the split display keeps the real setpoint. Everything optional: with the switch off and without the option the behaviour is the same as before.
- **`shc-school-card` 1.42.1** (see below): pop-ups centred on the page with inner scroll, `full_view` option.

## 1.42.1 (included in 1.43.0, prepared 2026-12-10) - school card pop-ups centred and scrolling, full-day view option

- **`shc-school-card` - pop-ups (day, settings)**: they are now mounted on the page itself (own shadow root, same style), so they stay **centred on the screen** even when the card sits inside a container that moves `position: fixed` (sections views, browser_mod pop-ups) - before they could appear shifted to the top. Maximum height = screen minus margins, the dialog scrolls inside (touch scrolling, `overscroll-behavior: contain`), the header with the close button stays visible, the page below does not scroll. Checked at 412 px and 1024 px.
- **`shc-school-card` - `full_view: true`**: shows the whole day (homework, lessons, grades, events, absences, notes, payments) directly under the tile, no pop-up - for a dedicated view like the appliance views. The tile rows scroll to their section; the gear still opens the settings pop-up. Visual editor: "Show the full day right away".
- The stat boxes of the day wrap on narrow screens instead of being cut.

## 2026-12-10 - 1.42.0: new school register card `shc-school-card` (Nuvola / Madisoft)

- **New `shc-school-card`**: the Nuvola (Madisoft) school register in one card. Card with photo, name, class, "today at school / absent / holiday" status and six shortcuts (homework, last grade, average, next event, messages, absences); tap for the full-screen day pop-up (homework, today's lessons, grades with averages per subject, events and tests, absences and delays, notes, payments, last update, refresh button). Sections the school does not use are hidden by themselves.
- **Visual editor**: pick the student (Nuvola device), display name, optional photo address. Entities are found by themselves from the device, nothing to replace in YAML.
- **Settings from the card (gear)**: photo (upload from the phone/computer, stored in Home Assistant), **notifications** (recipients chosen like the other cards of the house: the people of Home Assistant (their phone push) and the Alexa rooms, never the raw list of every notify service; news by type, homework for tomorrow, test or event tomorrow, unread messages, absence to justify, payment due, grade below a threshold, quiet hours with delivery in the morning), **refresh frequency** (days, active time window, minutes inside / outside / on holidays) and **school calendar** (Italian holidays, Easter, typical Lombardy breaks, Ambrosian carnival, own periods).
- **Look**: same family as the other cards (shared style: header chip, badge, hero photo, side list, panel, pop-ups, switches), light and dark theme.
- **Works with the original `nuvola_registro` integration by @Gapman1980 (0.1.0)**; the gear (photo, notifications, frequency, calendar, "absences to justify" switch) and the exact school-day status only appear when the integration provides the `impostazioni` sensor / `giorno_di_scuola` binary sensor. The integration is not part of this repository. See `docs/scuola-nuvola.md`.
- **Options**: `exclude_people` leaves people out of the notification recipients; school/class line wraps on up to two lines; "Absences to justify" can be shown as a problem (default) or hidden.

## 2026-12-09 - 1.41.0: water card settings pop-up - vacation mode switch and clearer layout (discussion #32)

- **`shc-water-card` - Vacation mode switch**: the settings pop-up (gear) now has a **Vacation mode** section with an on/off switch for `vacation_entity` (default `input_boolean.acqua_vacanza`; `input_boolean` or `switch` can be toggled, any other entity is shown read-only) and the vacation minutes / litres thresholds under it. The pop-up refreshes by itself when the switch changes. Section text in it / en / nl.
- **`shc-water-card` - Pop-up layout**: sections (Leak, Night watch, Vacation mode, Thresholds by situation) with their own soft background and tinted title, all rows on the same label / control grid (right-aligned controls of equal width), stacked rows on narrow screens. Only this pop-up changes; no new option, no new helper (the package already had `input_boolean.acqua_vacanza`).

## 2026-12-07 - 1.40.1: climate power button without TURN_OFF support (#39), HA report on Telegram / push (#40), Supervisor API token repair

- **Climate / heater cards - power button (issue #39)**: on climate entities that do not support the `climate.turn_off` / `climate.turn_on` actions (for example some Fujitsu integrations, error "does not support the action climate.turn_off") the button now checks `supported_features` first. Turning off: `climate.turn_off` only if the entity has the TURN_OFF feature (128), otherwise `climate.set_hvac_mode` with `off` (when `off` is in `hvac_modes`). Turning on: the last used mode as before; otherwise `climate.turn_on` only if the entity has the TURN_ON feature (256), otherwise `set_hvac_mode` with the first available among `heat_cool`, `auto`, `cool`, `heat` (or any mode other than `off`). Same logic in `shc-climate-card` and `shc-heater-card` through one shared helper; entities that support the actions behave exactly as before.
- **`packages/statistiche_ha.yaml` - Home Assistant report on Telegram and push (issue #40)**: the daily report (trigger `orario_report_ha`) is still posted as a persistent notification and is now also sent to Telegram when `input_boolean.notifiche_telegram` is on (chats from `input_text.notifiche_telegram_chat_id`, HTML parse mode, text escaped, `**bold**` converted) and as a push when `input_boolean.notifiche_push` is not off. The text is built once in a variable and reused by the three channels (Telegram text limited to 3300 characters before escaping).
- **`packages/statistiche_ha.yaml` - Supervisor API token repair**: removed the `command_line` sensors "Updater Core" and "Supervisor updates" that called `http://supervisor/...` with `SUPERVISOR_TOKEN` (Home Assistant repair "Deprecated use of the Supervisor API token", it stops working in HA 2027.6.0). Core and Supervisor updates now come from the native `update.home_assistant_core_update` and `update.home_assistant_supervisor_update` entities; add-on updates from the new template sensor `sensor.addon_da_aggiornare` (count of pending add-on updates). If you copied this package earlier, replace `sensor.updater_core` and `sensor.supervisor_updates` with these entities (the `addon_count` option of the Home Assistant server card now points to `sensor.addon_da_aggiornare`; docs/homeassistant-server.md).

## 2026-12-04 - 1.40.0: Proxmox card, optional "Energy today / month" rows (discussion #34)

- **`shc-proxmox-card` - Consumption pop-up**: the **Energy today** and **Energy month** rows (real-time section) are now hidden when `power.energy_day` / `power.energy_month` are not set or the entity does not exist, so they no longer show a dash. New option `show_energy_rows: false` hides both rows even when the entities are set (also in the visual editor). Default `true`: cards with the entities configured look exactly as before.

## 2026-12-03 - 1.39.0: robot vacuum dock / tanks / preferences, water leak thresholds by situation, battery artwork charge / power

Requests from issue #38 (Dreame X60 Pro Ultra, phase 1), discussion #32 (water card) and discussion #36 (battery).

- **`shc-vacuum-card` - dock status**: new `dock_status_entity`. New **Dock** row; when the vacuum says `docked` the badge follows the dock (washing mop, drying mop, emptying dust, filling water, charging). The vacuum entity still decides which buttons are shown.
- **`shc-vacuum-card` - tanks, dust bag, detergent**: new `clean_water_entity`, `dirty_water_entity`, `dust_bag_entity`, `detergent_entity`. Text states (`installed`, `not_installed`, `low_water`, `full`...), `binary_sensor` and numeric `%` sensors (`tank_low` / `tank_full`); no percentage is ever assumed, the enumeration `value` attribute is ignored. A red row and a "Check the dock" warning appear only when the value means "needs attention".
- **`shc-vacuum-card` - cleaning preferences**: new `cleaning_mode_entity`, `cleaning_route_entity`, `mop_humidity_entity`, `cleangenius_entity` (select / input_select drop-downs with the real options), `wetness_entity` (number / input_number slider using the real **min / max / step**, not a percentage) and `progress_entity`. Availability comes from the entity: `unavailable` means the control is not usable; if the vacuum exposes the same value as an attribute it is shown **read-only**, otherwise the row is hidden. No brand-specific conditions. Visual editor, IT / EN / NL, docs updated. Tested with the real states and availability table posted in the issue (mock entities), not yet with a real robot.
- **`shc-water-card` + `packages/consumi_acqua.yaml` - leak thresholds by situation (discussion #32, optional)**: different minutes / litres for the leak alert with **vacation mode**, **nobody home**, **nobody home + washing machine running**, **nobody home + dishwasher running** (first match wins; 0 or unset = standard threshold; with nothing configured the card and the alerts behave exactly as before). Card: `away_entity`, `washer_entity`, `dishwasher_entity`, `vacation_entity`, `appliance_watts`, `leak_away_*`, `leak_away_washer_*`, `leak_away_dishwasher_*`, `leak_vacation_*` (`minutes` / `liters`, or `*_entity` helpers); the situation is shown in the warning, the gear pop-up gets a "Thresholds by situation" section only when the helpers exist, visual editor, IT / EN / NL. Package: new helpers, situation sensors (placeholders to adapt, marked CAMBIA), effective minutes / litres sensors used by the leak automation. **Anti-flood, both off by default and never switching off appliances or power**: `acqua_escalation_perdita` (second loud alarm-channel alert after twice the minutes) and `acqua_chiusura_valvola` (closes one optional water valve you name, only with nobody home or vacation mode, never reopens it by itself). Docs: docs/acqua.md.
- **`shc-appliance-clone-card` `artwork: battery` - charge and power (discussion #36, optional)**: new `battery_charge_entity` (charge %, **Charge** row with bar, also drives the drawing level when no `level_entity`), `battery_power_entity` (W or kW, **Battery power** row with "charging" / "discharging" / "idle", animates the drawing) and `battery_power_mode` (`bidirectional` = positive charging / negative discharging, default; `bidirectional_inverted`; `charge`; `discharge`). Shown only when set; visual editor, IT / EN / NL. This is not a new battery card: charts and chips are not included. Docs: docs/elettrodomestici.md.

## 2026-11-30 - 1.38.0: new robot vacuum card, UPS card understands NUT status codes

Requests from issue #37 (robot vacuum card) and issue #35 (UPS shown "on battery" while charging).

- **New card `shc-vacuum-card` (robot vacuum, any `vacuum.*` entity)**: animated robot (cleans along a path with spinning brush and dust, stops next to its dock when docked, moves towards the dock when returning, red outline and blinking LED on error), status badge (cleaning, docked, returning, paused, idle, error), battery bar (found by itself from the device battery sensor, the `battery_level` attribute or `battery_entity`), suction power chips from `fan_speed_list`, and buttons **Start / Pause / Resume, Stop, Dock, Find, Spot** shown only when `supported_features` allows them. Optional sensors: `area_entity`, `time_entity`, `main_brush_entity`, `side_brush_entity`, `filter_entity` (warning when worn: `wear_low` % or `wear_low_hours`), and `camera_entity` for a **Map** pop-up. Info pop-up, graph (battery / area / time), automation switches in Settings, visual editor, IT / EN / NL. Docs: [docs/robot-aspirapolvere.md](docs/robot-aspirapolvere.md). Tested with simulated entities, not yet with a real robot: feedback welcome.
- **`shc-ups-card` (issue #35)**: the status is now classified with the NUT status codes of `status_code_entity` when set (`OB` / `DISCHRG` = on battery; `OL`, `CHRG`, `BOOST`, `TRIM`... = online), otherwise from the text ("Online", "Online, Battery Charging", "On Battery"...). **Online and charging no longer shows ON BATTERY**: the badge says CHARGING (IN CARICA / OPLADEN). `last_outage_auto` uses the same classification, so charging and temporary unknown / unavailable states are not counted as outages. A status text that is not recognised still counts as on battery, as before.

## 2026-11-29 - 1.37.0: water card pop-up settings, own images for on / off appliances, Proxmox card with the new integration

Requests from discussions #32 (water card) and #34 (appliance images, Proxmox VE).

- **`shc-water-card` - settings pop-up (gear)**: new gear button that opens a pop-up with **leak alert** (minutes of continuous flow, default 120, and a litres threshold in that time, default 0 = duration only) and **night watch** (on / off switch, start and end time at minute precision, default 01:00-05:00, midnight crossing supported). Values are stored in helpers (`input_number`, `input_boolean`, `input_datetime`) and are used by both the card and the notifications. The gear only shows when at least one helper exists; without the package the card works as before with the YAML values.
- **`packages/consumi_acqua.yaml`** (new): the five helpers (`acqua_perdita_minuti`, `acqua_perdita_litri`, `acqua_sorveglianza_notturna`, `acqua_notte_dalle`, `acqua_notte_alle`), a "water in use" sensor, initial values written once, and two notifications (**leak**: once per continuous flow longer than the chosen minutes and litres; **night use**: at most one per hour, only while the night watch is on and inside the chosen hours). Both respect `notifiche_push` / `notifiche_telegram` (1.35.0); the push goes first and the Telegram action has `continue_on_error`, so an empty chat ID cannot block the push. The leak trigger only starts from `off`, so a restart during a flow does not reset the starting total. The night automation that was in `examples/acqua_contatore_impulsi.yaml` (fixed 01:00-05:00, plain `notify.notify`) moved here. Needs a restart.
- New water card options: `leak_liters`, `night_enabled`, `night_from` / `night_to` also as `"HH:MM"`, and the helper names `leak_minutes_entity`, `leak_liters_entity`, `night_enabled_entity`, `night_from_entity`, `night_to_entity` (defaults are the package helpers; `false` = not used). Night usage is now computed with 5-minute statistics when the window does not start on the hour. Visual editor, IT / EN / NL and `docs/acqua.md` updated.
- **Appliance card - own images per state**: new `image_off` (when off) and `image_on` (when running or standby, a GIF works too). Order: `image_on` / `image_off`, then the fixed `image`, then the animated drawing. New fields in the visual editor (IT / EN / NL) and in `docs/elettrodomestici.md`.
- **`shc-proxmox-card` - Proxmox VE integration of the core**: the card now finds its entities by itself (entity registry: integration and translation key, not the entity names), for the core integration added from the UI and for `proxmoxve_custom`; anything written in `sensors` still wins. With the core integration, which no longer has the number of running VMs and containers, the card **counts the guests** whose *Status* is `running` (same node); the disk percentage is calculated from *Disk usage* / *Max disk usage*. New `node` option for several nodes.
- **`shc-proxmox-card` - GPU and CPU temperature bars**: they are hidden when the entity does not exist and with `show_gpu: false` / `show_cpu_temp: false` (editor checkboxes). **Meters without a sensor are now hidden; before they showed 0 %** (the GPU bar always did). The status badge shows "—" when there is no status entity or it is unavailable (it used to say ONLINE); the core `node_status` sensor (`online`) is also understood.
- `docs/proxmox.md`: table of the entities used by the two integrations; `packages/proxmox_ve.yaml` notes that YAML setup is no longer possible with the recent core integration.
- Packages: every `telegram_bot.send_message` action now has `continue_on_error: true`, so an empty or wrong Telegram chat ID no longer stops the push notification of the same run.

## 2026-11-29 - 1.36.1: parking card accuracy row

- **Parking card**: when the stop was saved at the centre of a zone (home or the usual parking zone, accuracy 0) the Accuracy row said "At home" even if the car was in another zone. The package now saves the zone radius as accuracy for zone-based stops, so the row shows e.g. "± 16 m"; older stops saved with 0 show "Zone centre". The zone name is already in the Address row.

## 2026-11-29 - 1.36.0: parking card - parking history pop-up, usual zone, Bluetooth priority

- **`packages/auto_parcheggio.yaml` - usual parking zone**: new helpers `input_text.auto_parcheggio_auto<N>_zona` (`zone.xxx`, empty = Home). The "at home" branch of `script.auto_parcheggio_leggi` now also triggers when the person is in the usual zone and saves the centre and the name of that zone (before it always used Home). New `zona` field of the script. In the card's gear panel: "Usual parking zone" row (`zone_entity`). Needs the updated package and a restart.
- **`packages/auto_parcheggio.yaml` - activity / Android Auto**: no save while the car's Bluetooth is still connected (checked on the phone's `bluetooth_connection` sensor; empty Bluetooth name = no block).
- **`packages/auto_parcheggio.yaml` - Bluetooth priority**: the 3-minute duplicate rule in `auto_parcheggio_bluetooth` only applies when the last save was Bluetooth; a Bluetooth disconnect overrides a recent activity / Android Auto save.
- The `notifiche_push` / `notifiche_telegram` flags (1.35.0) and the `inizio` fix (1.35.1) are kept.
- **`shc-parking-card`**: new **history** button (`mdi:history`) in the top bar, next to the camera. It opens a pop-up with the parking history of the selected car, newest first: date and time, street and city (split from `address` when there is no separate city), GPS accuracy in metres (0 or missing = "zone"), method (Bluetooth / in vehicle / Android Auto / CarPlay / button). Tap a row to open the spot in Google Maps; without an address the coordinates are shown. "No parking recorded" when there is no data.
- Data: recorder history of the position sensor (`history/history_during_period`), read only when the pop-up opens (no polling). One row per distinct state; attribute-only changes are merged, the last valid attributes are kept.
- New option `history_days` (default 10, 1-365) and a field in the visual editor. Home Assistant's recorder keeps 10 days by default: raise `purge_keep_days` to see more. Italian / English / Dutch. Guide: `docs/auto-parcheggiata.md`.

## 2026-11-29 - 1.35.1: parking package saves the position away from home again

- **`packages/auto_parcheggio.yaml`**: `script.auto_parcheggio_leggi` stored the start time as a string and compared it with the tracker's `last_updated` (a datetime), so the script failed with `TypeError: '>' not supported between instances of 'datetime.datetime' and 'str'` every time the car was parked away from home: no position was saved (Bluetooth, activity and Android Auto triggers alike). Now both sides are timestamps. The home branch was not affected. Update the package file and reload scripts.

## 2026-11-29 - 1.35.0: Router card with system sensors, switches and Speedtest pop-up; push / Telegram channels

Requests from discussion #34 (GL.iNet Flint 3), but everything works with any router.

- **`shc-router-card` - system rows (info pop-up)**: new **System** section with temperature, CPU, RAM, fan (speed and status), WireGuard / OpenVPN (or generic VPN) clients, open ports and the status of the ethernet ports, found by itself among the entities of the router device (device class, unit, translation key / entity id / name). **If the router has the sensor the row is shown, otherwise there is no row** (no empty rows, no dashes). CPU, RAM and fan in % get a bar; numeric rows open the chart. `system_sensors: false` hides them. The VPN client sensors are no longer mistaken for the "Devices" counter.
- **`shc-router-card` - `extra_sensors`**: any other entity as an extra row (`entity`, `name`, `min` / `max` for the bar, `show_graph`), same format and same code (`shcSensorValue`, `shcServerExtras`) as the Server card.
- **`shc-router-card` - switches (gear pop-up)**: new **Router switches** section with the `switch` entities of the same router device (VPN tunnels, AdGuard filter, status LED...), shown only if they exist; `auto_switches: false` hides them. `extra_switches` adds any `switch`, `input_boolean`, `light`, `fan`, `automation` (toggle) or `button`, `input_button`, `script` (Run button).
- **`shc-router-card` - Speedtest pop-up**: if there are Speedtest entities (custom integration `ookla_speedtest` = hass-speedtest-ookla, or core `speedtestdotnet`) a **Speedtest** row appears next to the picture. It opens a pop-up with download, upload, ping, jitter, server, ISP, last test and a **Run test** button (`ookla_speedtest.run_speedtest`, or `homeassistant.update_entity` for Speedtest.net). No entity, no row. Optional `speedtest:` block (`download`, `upload`, `ping`, `jitter`, `server`, `isp`, `last_test`, `run_entity`, `run_service`) or `speedtest: false`.
- GL.iNet routers (`glinet`, name Flint / Beryl / Brume / Spitz) are recognised by the automatic search. Visual editor, IT / EN / NL texts and `docs/router.md` updated.
- **Notification channels**: new `packages/notifiche_canali.yaml` with two independent switches, `input_boolean.notifiche_push` (default on, as before) and `input_boolean.notifiche_telegram` (default off), plus `input_text.notifiche_telegram_chat_id` (one or more chat IDs). All packages that notify (washer, dryer, dishwasher, energy, UPS, Proxmox, boiler, fan, coffee, Zigbee, oven, FRITZ!Box, server statistics, parked car) now skip the push only if `notifiche_push` exists and is off (a package copied alone, without `notifiche_canali.yaml`, keeps sending push as before) and send Telegram only if `notifiche_telegram` is on; the hard-coded Telegram chat IDs are replaced by the input_text. Guide in `docs/notifiche-personalizzate.md`. **Note for upgrades**: Telegram messages used to go out together with the push; now turn on `notifiche_telegram` to keep receiving them.
- Includes 1.34.1 (speed units on Router and FRITZ!Box cards).

## 2026-11-28 - 1.34.1: speed units respected on Router and FRITZ!Box cards

- **`shc-router-card`, `shc-fritz-card`**: line speed (max) and live speed now read the sensor's `unit_of_measurement` (bit/s, kbit/s, Mbit/s, Gbit/s, bps / kbps / Mbps / Gbps, B/s, kB/s, KiB/s, MB/s, MiB/s, GB/s, GiB/s; capital B = bytes, small b = bits), convert everything to one base and show it with automatic scale (kbps / Mbps / Gbps). Bars and percentages use the converted values. The FRITZ!Box card used to print the raw live number followed by a fixed "Mbps" (e.g. 626 kbit/s shown as "626.0 Mbps"); the line maximum was shown unconverted. Sensors without a recognised unit behave as before.

## 2026-11-27 - 1.34.0: extra sensor rows on the Server card

- **`shc-server-card`** (issue #33): new optional `extra_sensors` list. Each entry has `entity` (required), `name`, `icon` (default: the sensor's own icon), the unit is read from the sensor, optional bar with `min` / `max` (or `bar: {min, max}`, `show_bar: true/false`), tap the row for the history graph (`show_graph: false` to turn it off; the card's graph button also includes the extra rows). Rows appear after CPU / RAM / disk. `unknown`, `unavailable` or missing sensors show "—", never an error; text states are shown as they are. Visual editor: new "Extra sensors" list (sensor, name, icon, bar minimum / maximum). Italian / English / Dutch. Without `extra_sensors` the card is unchanged. Guide: `docs/homeassistant-server.md`.

## 2026-11-26 - 1.33.0: new Water usage card

- **New `shc-water-card`** (discussion #32): water consumption from ONE total sensor (litres or m³, `device_class: water`, `state_class: total_increasing`; any source: pulse counter package, ESPHome `pulse_meter`, Shelly, meter integrations). The visual editor picks the first water sensor by itself and explains each field in plain words. This hour / today / week / month / year come from the long-term statistics (`recorder/statistics_during_period`, `change`) plus what flowed in the last minutes; "Total" is the sensor value. Every number is shown in litres and in m³ (automatic conversion from the sensor unit, `unit` option to choose the big one).
- Flow in L/min: from the optional `flow_entity`, otherwise worked out from the recent history of the total (0 when nothing flows).
- Extras: daily bar chart (7 or 30 days, tap a bar), leak alert (`leak_minutes`, default 120: water running with no pause), night usage (`night_from`, `night_to`, optional `night_limit` alert), optional cost (`price_per_m3`, `currency`). Italian, English, Dutch.
- New `examples/acqua_contatore_impulsi.yaml`: package for a pulse meter (1 pulse = 1 litre: counter, automation, total sensors in L and m³, flow, utility meters, night alert) and `docs/acqua.md` with numbered steps.

## 2026-11-26 - 1.32.0: generic Router / Gateway card, public radio logos

- **New `shc-router-card`** (discussion #13): one card for any router (UniFi, FRITZ!Box, TP-Link / Omada, OpenWrt, ASUS, MikroTik, Netgear, UPnP...). It finds the router in the Home Assistant registry by itself and maps connection status, external IP, uptime, download/upload speed (any unit), line speed, total traffic, connected devices (sensor or `device_tracker` count), Wi-Fi switches, reconnect/reboot buttons and the firmware update. Missing items are hidden, never an error. Minimal config: `type: custom:shc-router-card`. Visual editor: router device selector ("Automatic" by default) and every entity field already filled with what was found, all overridable. Guide with numbered steps: `docs/router.md`. Italian / English.
- **`shc-router-card` and `shc-fritz-card`**: new "Network devices" button (monitor icon). It lists the devices by numeric IP (192.168.1.2 before .10) with name, IP, MAC, Wi-Fi, a green/grey dot (home / away, last seen), filter Connected / All. Source is automatic: the router's `device_tracker`s (FRITZ!Box, UniFi...) and/or `nmap_tracker`, merged by MAC without duplicates. Option `devices_source: auto | router | nmap` (default `auto`, also in the visual editor). No source = button hidden. Guides updated (`docs/router.md`, `docs/fritzbox.md`).
- **`shc-alexa-webradio-card`** (discussion #16): station logos now come from the public `radio-logos/` folder of this repository (jsDelivr) when you do not have them locally; the local `/local/loghi_radio_alexa/...` path still wins. A logo that cannot be found anywhere is hidden (the old fallback was broken and never hid it). Logos belong to their respective owners and are used only to identify the stations; removal on request.

## 2026-11-25 — 1.31.0: WebRadio alarm popup stays in sync, coffee card `side`

- **`shc-alexa-webradio-card`** (discussion #31): bug fix. The alarm popup (clock icon) and the "automatic reduced volume" popup read the Home Assistant state as it was when they were opened, so the switch, the day buttons and the times did not update while the popup stayed open (the alarm looked off even after pressing it, and a second press switched it off again). They now follow Home Assistant live.
- `packages/alexa_webradio.yaml`: the `Multiroom Alexa` automation reads the station sensor from one `variables: radio_sensor:` line (the trigger keeps one more line), and a comment explains what to change if `sensor.radio_alexa` is not created. Behaviour unchanged for working setups.
- `docs/alexa.md`: new "Problemi comuni" entry for the log message `ID ... already exists - ignoring` (change name + unique_id in the package, then `station_sensor_entity` and the automation).
- **`shc-coffee-card`** (discussion #28): new `side` option, same format as the appliance cards (`side.title`, `side.rows[]` with `label`, `icon`, `entity`, `format`, `on_label`, `off_label`). If you set it, your rows replace the automatic ones next to the picture. Visual editor: Look section ("Side panel title / rows"). `automation_entities` is now also in the visual editor of the coffee card. Defaults unchanged.
- `docs/macchina-caffe.md`: new `side` guide with numbered steps.

## 2026-11-25 — 1.30.1: Alexa WebRadio finds the station sensor under another name

- **`shc-alexa-webradio-card`** (discussion #31): if `sensor.radio_alexa` does not exist, the card looks for `sensor.radio_alexa_2` / `_3`, `sensor.template_radio_alexa`, any sensor named "Radio Alexa" or with the attributes `select` and `servizi`, and uses it. The orange box tells you the name that was found and the option `station_sensor_entity` to set. When only that sensor is missing, the box suggests Developer tools > Check configuration and the log, and reminds that `configuration.yaml` must have a single `homeassistant:` key. Italian / English / Dutch.
- `docs/alexa.md`: new "Problemi comuni" part (sensor not found, `_2` entity, doubled `homeassistant:` key, Check configuration, package in a subfolder).

## 2026-11-25 — 1.30.0: Alexa WebRadio diagnostics, coffee/UPS options, common options

- **`shc-alexa-webradio-card`** (discussion #31): the card now shows an orange box that says what is missing (package not loaded and which entities are not found, speakers that do not exist in Home Assistant, speaker names that are not in the package list). Station logos that are missing are hidden instead of showing a broken image. `docs/alexa.md` WebRadio part rewritten as a simple step-by-step guide with common problems.
- **`shc-coffee-card`** (discussion #28): `show_capsule_bar: false` keeps only the text "Capsules: N" (no bar, threshold or days); `show_power: false` hides all consumption (power band, watts on the drawing, energy row). Defaults unchanged. Both in the visual editor.
- **`shc-ups-card`** (discussion #29): `battery_voltage_entity` (battery voltage row on the card and in the statistics), `last_outage_entity` (date/time of the last outage) and `last_outage_auto: true` (no entity: the last outage is found in the history of the status sensor, `last_outage_days` 1-60). Documented with the NUT sensor names and an automation + `input_datetime` recipe.
- **Common options** (discussion #13), see `docs/opzioni-comuni.md`: `automation_entities` now works on every card with a settings popup that did not have it yet (Fritz, Server, NAS, Proxmox, Energy, Garbage, Appliance) and in their visual editors; `image_scale` (number, `1` = normal) resizes the picture/drawing on all cards that have one, also in the visual editors. Without these options every card looks as before.

## 2026-11-25 — 1.29.0: parking card recognises Android Auto and CarPlay

- **`shc-parking-card`**: new gear field **How I know I'm in the car** per car (Bluetooth / Android Auto / CarPlay via iPhone Shortcuts / button only). The Bluetooth name field only shows when Bluetooth is chosen; a CarPlay hint with a link to the guide is shown. Without the new helper the card behaves as before (Bluetooth).
- Package: new `input_select.auto_parcheggio_auto<N>_rilevamento` (default `bluetooth`, so existing setups do not change) and a new automation `auto_parcheggio_android_auto` (`binary_sensor.<phone>_android_auto` on -> off, 20 s debounce, no duplicates in 3 minutes). `script.auto_parcheggio_salva` accepts `metodo: android_auto` and `metodo: carplay` (an iPhone Shortcuts automation calls it; `request_location_update` works on iOS too). The Bluetooth automation only fires for cars set to Bluetooth.
- Docs: new chapter "Scegli come capisce che sei in auto" with the Android Auto and CarPlay steps, new common problems. After updating, copy the new package file and restart Home Assistant fully.

## 2026-11-24 — 1.28.1: parking card setup guide and settings popup number/select

- **`shc-parking-card`**: when the package is missing (no `sensor.auto_parcheggio_auto<N>_posizione` or no `script.auto_parcheggio_salva`) the card now shows a clear "install the package" message with the guide link instead of an empty card; the manual button no longer calls a missing script.
- Manual save uses the phone name of the linked person unless the viewer's person has a matching `device_tracker`.
- Docs rewritten as a very simple 9-step guide (what you need, finding the phone name, copy the package, replace, full restart, add the card, gear fields, check, common problems).
- Package: the "at home" check also works when the person name differs from the phone name; header explains what to replace; docs rewritten as numbered install steps (update + Ctrl+F5, packages in `configuration.yaml`, copy, replace `persona1/2/3` with the phone name, restart).

### Settings popup: inline number / select controls

- **`settings_sections`**: rows with a native `number` / `input_number` entity now show a slider (min / max / step / unit from the entity attributes, value label updated while dragging, `set_value` called only on release), and rows with a native `select` entity show a dropdown (`select.select_option`, same as `input_select`). Controls are disabled when the entity is unavailable or unknown. Existing YAML is unchanged. Applies to all cards with a settings popup. (Issue #30)

## 2026-11-23 — 1.28.0: new card `shc-parking-card` (parked car)

- **New card Auto parcheggiata / Parked car** (`car: 1|2|3`, one card per car): car drawing or your own photo (upload from the card), OpenStreetMap map with pin, how long parked, address, distance from you, who saved it, **Take me to the car** (walking directions) and **Save position now**. Visual editor included, Italian / English / Dutch.
- **Package `packages/auto_parcheggio.yaml`**: up to **3 cars**, each with its own position (`auto_parcheggio_auto<N>_*` helpers and `sensor.auto_parcheggio_auto<N>_posizione`). A single automation saves the position when the car Bluetooth name disappears from the linked person's phone (Companion sensor `connected_paired_devices`, 20 s debounce, fresh `request_location_update`, discarded if GPS accuracy is too low); optional `in_vehicle` activity exit; one script with an `auto` parameter. Notifications go to the person linked to the car. Everything is stored in helpers without `initial`, so it survives restarts.
- **Settings (gear icon)** on the parking card, for the car of that card: car name, linked person, notify on every parking (off = position still saved without notification), car Bluetooth name, activity detection and GPS accuracy threshold. The visual editor has a car 1 / 2 / 3 field; options `name_entity`, `phone_entity`, `notify_entity`, `activity_entity`, `threshold_entity`, `bt_entity`. Italian / English / Dutch.
- Docs: [docs/auto-parcheggiata.md](docs/auto-parcheggiata.md).

## 2026-11-23 — 1.27.0: several physical disks and a Backup and load block in the Proxmox card Statistics popup

- **Proxmox card, `disks`** (YAML only): the **Statistics** popup shows one block per physical disk. Each item of the list takes `name`, `usage`, `used`, `total`, `temperature`, `wearout`, `power_on_hours`, `power_cycles` and `health`, and only the rows you configure are shown. Old configs keep working: `disk_health` is still the first disk and `disk_health2` + `sensors.disk2_*` the second one.
- **Proxmox card, `extra`** (YAML only): optional **Backup and load** block (last backup, duration, result, swap %, load average 5 / 15 min, certificate expiry). It only appears if configured; entities of the Proxmox VE custom integration (`proxmoxve_custom` 6.x) are given as example. Look and buttons are unchanged, the card front is unchanged.
- **Docs**: [docs/proxmox.md](docs/proxmox.md), new section with a YAML example for one or two disks plus backup, in Italian and English.
- Dutch translation of the new Statistics labels.

## 2026-11-21 — 1.26.0: classic / centred layout on the coffee machine and speaker cards (discussion #28)

- **Coffee machine card, `layout`**: `classico` shows the photo on the left and the "Today" details on the right, like the other appliance cards; `centrato` (default, same as before) keeps the photo on top. The option existed but did nothing since the 1.24.0 restyle; now it works. Same `layout` / `layout_entity` options as every other card, with a Layout field in the visual editor.
- **Speaker card, `layout`**: new `centrato` shows the speaker picture large on top with the info centred below; `classico` (default, unchanged) keeps picture left, info right. `layout_entity` (a Classic/Centered `input_select`) also works. Visual editor field included.
- Cards with no photo to place beside the details (Alexa Text, Memo, WebRadio, Notification centre, clocks) are not affected; thermostat cards (climate, boiler, heater, water heater) already had the option and are unchanged. Without the new settings nothing changes.

## 2026-11-20 — 1.25.0: VM / CT buttons on the Proxmox card, Docker button on the NAS card

- **Proxmox card, `guests`** (YAML only): **VM** and **CT** buttons open a popup listing the guests (from a REST sensor on the Proxmox API) with their state and **START / SHUTDOWN / STOP / REBOOT**; forced STOP asks for confirmation. `guests.exclusive` (`vmid: incompatible vmid`) asks for confirmation and lets the script shut the incompatible guest down first (e.g. two guests sharing a GPU). New package `packages/proxmox_guests.yaml` (sensor, `rest_command`, script that whitelists type/action/vmid). Needs a Proxmox API token with `VM.Audit` + `VM.PowerMgmt`; with `privsep=1` the role must be granted to the user as well, otherwise 403.
- **NAS card, `docker`** (YAML only): **Docker** button with the container list of a Synology NAS and **START / STOP / RESTART**; `docker.critical` containers ask for two confirmations on STOP / RESTART. New packages `packages/nas_docker.yaml` and `packages/ha_docker.sh` (SSH key bound to a forced command, the wrapper only accepts `list` and `start|stop|restart <validated name>`).
- **Docs**: [docs/vm-ct-docker.md](docs/vm-ct-docker.md), step by step in Italian and English: Proxmox role/token commands, SSH key setup, card YAML and a security section. Without the new options both cards are unchanged. Popup texts are Italian only for now.

## 2026-11-19 — 1.24.0: coffee card restyle and capsule stock, TV card local SamsungTV Smart (TheFab21) (#26)

- **TV card, `channel_attribute`** (#26): new optional setting, the name of an attribute of the Samsung `media_player` that holds the channel (e.g. `media_channel` from [TheFab21/ha-samsungtv-smart](https://github.com/TheFab21/ha-samsungtv-smart)), so no extra template sensor is needed. Order: `channel_entity`, then `channel_attribute`, then `channel_name_entity`, then `shared_channel_entity`, then the browser memory. Without it nothing changes.
- **TV card, apps over a stale channel** (#26): `input_source: TV` alone no longer proves the digital tuner is on screen. With `media_content_type: app` and no `app_id` / `app_name`, the panel shows the app (name from `source`, then `media_title`) and no guide, and choosing a channel first switches to the digital TV source. `media_content_type: channel` is still always live TV, and existing setups with `app_id` / `app_name` behave as before.
- **Docs** (`docs/tv.md`): TheFab21/ha-samsungtv-smart as a local, SmartThings-free alternative (tested on a Samsung Q60 Tizen, other models may differ), real channel with `channel_attribute` or a `media_channel` template sensor + `shared_channel_entity` fallback, and the per-model source sequence `KEY_EXIT+2000+KEY_TV+KEY_EXIT` as an example (not a default).
- **Coffee machine card, same look as the appliance cards + capsule stock** (Facebook feedback): the card now uses the layout of the washing machine / dishwasher / purifier cards (name in the header, drawing on the soft gradient background, details section, power band with bar, ⚙ Settings, graphs and ⓘ Status windows, same sizes). New optional **capsule stock**: `capsules_entity` (`input_number` / `counter` kept in Home Assistant, -1 per coffee), remaining capsules in big numbers with a bar, red "Time to buy" below `capsules_threshold`, days left from `avg_entity`, a confirm-to-add "I restocked (+pack)" button (`capsules_pack`, or your own `refill_script`), `capsule_unit` for pods / grams. New **maintenance** counters with "every N coffees" and a "Done" reset in the Status window (`descale_*`, `water_*`, `tray_*`: used capsule tray), `cups_week_entity`, `auto_off_entity` (minutes, editable in Settings) and `automation_entities`. Customisable by hand: `image`, `icon`, `capsule_color`, `low_color`, `bar_color`, `power_max`, `show_steps`, `hide_capsules` / `hide_refill` / `hide_rows` / `hide_power_band`; visual editor with every option. New package `packages/coffee_capsule.yaml` (counts a coffee from the power peak with minimum duration and no double counts, a single low-stock alert until you restock, maintenance alerts, daily/weekly reset with a 7-day moving average that survives restarts, restock script, optional auto power off). Fully backwards compatible: existing configs keep working (only the look changes). Docs: [docs/macchina-caffe.md](docs/macchina-caffe.md).

## 2026-11-18 — 1.23.0: TV card EPG and apps, blind control, separate purifier entities, settings fixes (#24, #25, discussions #20-#22)

- **Air purifier card, separate entities** (discussion #25): new optional `power_entity` (`switch` / `input_boolean` / `fan`; a `sensor` still means power in W), `speed_entity` (`number` / `input_number` slider using the entity's min, max and step, `select` / `input_select` chips, or `fan` percentage) and `mode_entity` (`select` / `input_select` chips or `fan` presets). The right service is called for each domain (`switch.turn_on/off`, `number.set_value`, `input_number.set_value`, `select.select_option`, `input_select.select_option`, `fan.set_percentage`, `fan.set_preset_mode`). Without them the card behaves as before. Visual editor and it/en/nl texts; guide in [docs/purificatore.md](docs/purificatore.md).
- **TV card, live TV vs app vs HDMI** (#24): `media_content_type: channel` is always live TV; with `media_content_type: app` and a technical `app_id` (e.g. `org.tizen.netflix-app`) the panel shows the `source` name (Netflix) instead of the id; checked against the SamsungTV Smart attributes (`TV/HDMI`, `channel` / `video` / `app`). Guide in [docs/tv.md](docs/tv.md).
- **Appliance card, blind / cover control** (Facebook question): new option `controls.cover_entity` adds Open / Stop / Close buttons (only the ones the cover supports) and a position slider when `set_cover_position` is supported. Works with `artwork: blind` or any other drawing. Docs in `docs/elettrodomestici.md`.
- **Printer / air purifier / dehumidifier cards** (discussion #21): the drawing now sits on the same soft gradient background as the appliance cards; the printer ⓘ Status window has Connection, Ink / toner level and Automations sections; new ⚙ Settings button with `automation_entity` / `automation_entities` (always on the printer, only when configured on the other two); the visual editor list of ink levels accepts any number of entries (empty new rows are kept while editing).
- **Layout fix** (discussion #22): with the power band hidden (`hide_power`) the card now keeps its bottom padding, so the image is no longer cut at the bottom edge, in both classic and centred layout, on every card.
- **Settings window** (discussion #20): the pills (time, days, numbers, extra switches) of grouped settings rows were clipped to a small circle (values like 60.0 or 03:00 cut); they now size to their content.
- **TV card, EPG (#24)**: new optional settings. `shared_channel_entity` (an `input_text` / `input_number`): the card writes the last channel chosen from the guide or the remote keys there and every device reads it, so all phones show the same channel (recommended with SamsungTV Smart, which has no channel sensor, and for setups that no longer use SmartThings); a channel detected by `channel_entity` / `channel_name_entity` still wins. `epg_dtv_source` + `epg_source_delay`: choosing a channel while an app or another source is active first selects the digital TV source, waits for the change and then sends the channel; nothing is sent when the TV is off. `epg_dtv_aliases`: extra names for the digital TV source (added to the built-in ones). The panel now shows "TV off", a generic message when the TV state is unavailable and, for apps, the title and picture when the media player provides them. Visual editor and it/en/nl texts; guide in [docs/tv.md](docs/tv.md).

## 2026-11-17 — 1.22.0: purifier, dehumidifier, printer and coffee cards, server CPU temperature, UPS runtime fix (#17, #19, #21, #23)

- **New card `shc-purifier-card`** (air purifier, `fan.*`): animated drawing (spinning fan, particles coloured by air quality, clean air going out), on/off, speed slider and preset-mode chips, optional PM2.5, air quality, filter life, humidity, temperature and power, warnings for low filter and high PM2.5. Docs: [docs/purificatore.md](docs/purificatore.md). Requested in #17.
- **New card `shc-dehumidifier-card`** (`humidifier.*`, or a plain switch with separate entities such as Tuya devices): on/off, target humidity -/+, mode and fan-speed chips (`select` entities or the humidifier modes), full-tank warning, current humidity, power and energy. Docs: [docs/deumidificatore.md](docs/deumidificatore.md). Requested in #17.
- **New card `shc-printer-card`** (printers with the standard IPP integration): status (idle / printing / stopped), ink / toner levels as coloured bars (list of entities, colour guessed from the name or set per entry), page counter, low-ink warning. Docs: [docs/stampante.md](docs/stampante.md). Requested in discussion #21.
- **Server card**: optional CPU temperature (`sensors.temperature`): the row, the graph and the details line only appear when the sensor is set (discussion #19). Texts of all new cards in it, en and nl.
- **New card `shc-coffee-card`** (coffee machine on a smart plug): states from the power draw with configurable thresholds (off / standby / heating / brewing / ready), animated drawing, today's coffees estimated from the power peaks (or the counter entity), optional water level, descaling, machine status and energy, optional "ready" highlight. No control buttons. Docs: [docs/macchina-caffe.md](docs/macchina-caffe.md), example automation `packages/coffee_pronta.yaml`. Texts in it, en and nl.
- **UPS card** (#23): the remaining runtime now follows the `unit_of_measurement` of the sensor (`s`, `min`, `h`, `ms`, `d`); before it always assumed seconds, so a NUT sensor in minutes showed "2 min" instead of 87.

## 2026-11-11 — 1.21.1: Alexa WebRadio, sensor id fix (#18)

- **Alexa WebRadio**: the package `packages/alexa_webradio.yaml` and the docs referred to `sensor.template_radio_alexa`, but the template sensor "Radio Alexa" creates `sensor.radio_alexa` on a new install, so the "Multiroom Alexa" automation got empty data and nothing played. Package and docs now use `sensor.radio_alexa`. The card default is `sensor.radio_alexa` and, if that entity does not exist, it falls back to the old `sensor.template_radio_alexa` (existing setups keep working untouched). If you copied the package before, replace `sensor.template_radio_alexa` with your real sensor id in the automation "Multiroom Alexa" (trigger and the two `play_media` templates).
- **Docs** (`docs/alexa.md`): new sections on custom speakers (`speakers`, `option` = entry of `input_select.list_alexa_speaker_multiroom`), adding Amazon Music / Spotify / Deezer playlists (no URL needed) and troubleshooting when nothing plays.

## 2026-11-11 — 1.21.0: speaker card, TV guide warning

- **New card `shc-speaker-card`** (Echo / Alexa and other speakers, any `media_player`): photo of the model (cut-out Wikimedia Commons photos, credits in [CREDITS.md](CREDITS.md); drawings for models without a free photo), animated ring while playing, title, artist and progress bar, volume slider and buttons, power, source, optional power and energy tiles, next alarm / timer / reminder and do-not-disturb / shuffle / repeat found automatically from the same device, quick text-to-speech field, visual editor, it/en/nl. Guide: [docs/altoparlante.md](docs/altoparlante.md).
- **TV card, TV guide (EPG)**: when the guide sensors of all channels with an `id` are `unavailable`/`unknown` (or the sensor of the current channel is missing), the card now shows a clear message (“TV guide not available: check the XMLTV EPG integration”, it/en/nl) instead of silent grey rows. Nothing changes while the guide works.
- **TV card, channel**: the current channel is now also shown when the TV reports `app_id: TV/HDMI` (it was treated as an app and `channel_entity` / `channel_name_entity` were ignored).
- **README**: speaker card in the gallery (animated), gallery table rebuilt with three equal columns so it fits phone screens without side scrolling.

## 2026-11-08 — 1.20.1: console with real photos, new README

- **Appliance card, `artwork: console`**: real cut-out photos (WebP embedded as data URIs) for `ps3`, `ps4`, `ps5` (default), `xbox` and `switch`, with a glow that follows the state (on/off), instead of the 1.20.0 vector drawing. No option changes. Photo credits and licenses in [CREDITS.md](CREDITS.md).
- **README rewritten** (English + Italian): gallery of all cards, Marketplace/manual install, first card, FAQ, support. Long guides moved to `docs/` (`tv.md`, `frigo-tablet.md`, `lingue.md`).

## 2026-11-08 — 1.20.0: water heater card, UPS automations, TV pop-ups, 8 new animated artworks

- **New card `shc-water-heater-card`** (issue #15): water heaters and heat-pump water heaters (`water_heater.*` entities, e.g. Midea Eco Master). Animated drawing, current and target temperature, +/- buttons, operation modes, away mode, power on/off, optional power and energy sensors, charts, visual editor, it/en/nl. **New and so far tested only with simulated states: feedback welcome.** Guide with YAML example: [docs/scaldacqua.md](docs/scaldacqua.md).
- **UPS card: more automations** (discussion #13): new `automation_entities` list (strings or `{entity, name}`), each with its own switch in the settings; works together with the existing `automation_entity`, duplicates ignored. The visual editor can add several.
- **TV card: remote and TV guide in a pop-up** (discussion #9): `remote_mode: popup` and `epg_mode: popup` open the Samsung remote / the EPG guide in a pop-up from the large inline **Remote** and **EPG** buttons, so the card no longer grows. Default `inline` (unchanged). Esc, the close button or a click outside close it; the pop-up is also closed if the card is removed from the page.
- **8 new animated artworks** for the Appliance card (`artwork`): `pellet`, `printer3d`, `battery`, `watermeter`, `pool`, `blind`, `xmastree`, `console`. New options: `level_entity`, `level_attribute`, `level_max`, `level_invert` (level 0-100 that drives printer progress, battery charge, blind position, water flow) and `console_model` (`ps3`, `ps4`, `ps5`, `xbox`, `switch`). Without `level_entity` the level follows the power against `max_power`.
- New texts translated in it, en and nl.

## 2026-11-06 — 1.19.1: Dutch (nl)

- New language: **Dutch (nl)**, all texts of every card and visual editor, contributed by @hartliefHA (PR #14). With Home Assistant in Dutch the cards now appear in Dutch.
- Dates, months and weekdays follow the language too (`nl-NL`), as suggested in PR #14.

## 2026-11-06 — 1.19.0: translations (issue #11), phase 2 = all the other cards

- All remaining cards now follow the language of Home Assistant (`hass.locale.language`, fallback `hass.language`): Energy, NAS, Proxmox, Home Assistant server, FRITZ!Box, UPS, Zigbee, Climate, Heater, Fan, Boiler, Waste collection, Alexa (text, memo, web radio) and Notification Center, including their popups (Settings, Statistics, Charts, Consumption...), warnings and tooltips.
- The **visual editors** of every card (and the Appliance editor, helper creation messages) are translated too; the editor refreshes by itself once the language of Home Assistant is known.
- Dictionaries `it` and `en` (about 900 new keys in `SHC_I18N`); any other language falls back to English. Contributors: copy the `en` block, translate the values.
- With Home Assistant in Italian nothing changes (texts identical to 1.18.x). With English (or any other language) the cards now appear in English.
- Fix: the default Appliance name ("Elettrodomestico" / "Appliance") is now resolved when Home Assistant gives the language, not at configuration time.
- Dates and times in all cards use the Home Assistant language (`it-IT` for Italian, `en-GB` otherwise).
- Never translated: config keys, HA state/attribute values, your own labels and names, proper names (Proxmox, FRITZ!Box, Zigbee2MQTT...), dishwasher program names and preset radio stations.
- The Samsung remote keeps its own it/en strings (unchanged).

## 2026-11-06 — 1.18.0: translations (issue #11), phase 1 = Appliance card

- The Appliance card (`shc-appliance-clone-card`: labels, states, buttons, Settings / Consumption / Statistics / Charts popups, tooltips, chart popup, cost note) now follows the language of Home Assistant (`hass.locale.language`, fallback `hass.language`). Dictionaries: `it` and `en`; any other language falls back to English.
- **Note:** if your Home Assistant is in English (or any language other than Italian) the card now appears in English; with Home Assistant in Italian nothing changes.
- No language menu, no new YAML option, no localStorage: only the HA language is used.
- Dates, times and month/weekday names follow the same rule (Italian format for `it`, English otherwise).
- Config keys, HA state values and your own labels (`state_map`, `period_labels`, `on_label`, ...) are never translated.
- Other cards (Energy, NAS, Proxmox, Zigbee, Climate...) are still Italian: they come in a next phase.
- To add a language (e.g. `nl`): copy the `en` block inside `SHC_I18N` (near `shcT`, top of `smart-home-cards.js`) and translate the values. See README, "Translations".

## 2026-11-06 — 1.17.2: suggerimento "Ultimo ciclo" (issue #12)

- Card Elettrodomestici: senza `cycle_sensor` (e senza `side`) il riquadro "Ultimo ciclo" mostra il suggerimento "Imposta cycle_sensor e cycle_attrs per vedere l'ultimo ciclo" / "Set cycle_sensor and cycle_attrs to show the last cycle" al posto dei trattini. Frigo senza `side` ancora nascosto; configurazioni con `cycle_sensor` o `side` invariate.
- README: nuova sezione su `cycle_sensor` + `cycle_attrs` (end/duration/energy/cost) con esempio forno.
- L'editor visuale non ha i campi cycle_sensor/cycle_attrs (restano in YAML): nessuna modifica.

## 2026-11-03 — 1.17.1: fix #10

- fix #10: Consumi/cost panel now works with energy_stat_entity + cost_entity without auto_stats (auto_stats: false lo spegne; con period_attrs/cycle_sensor/week_rows resta la configurazione avanzata).

## 2026-11-03 — 1.17.0 (da provare): guida TV (EPG) nella card TV

- **Card TV (`artwork: tv`)**: nuove opzioni `epg_channels`, `channel_entity`, `channel_name_entity` (tutte facoltative; senza `epg_channels` la card e' identica a prima).
- Sotto la barra della potenza: riga del canale in onda ("5 · Canale 5", titolo, barra di avanzamento inizio-fine, "Dopo: titolo · ora"). Su HDMI o in un'app mostra il nome della sorgente o dell'app; se il canale non e' noto, "Scegli canale".
- Due pulsanti affiancati **Telecomando** ed **EPG**: si apre un pannello alla volta, un secondo tocco lo richiude. Con `epg_channels` il telecomando (`show_samsung_remote`) si apre da qui.
- Pannello EPG: canali in ordine LCN con titolo, mini barra e "dopo", canale corrente evidenziato in cima, canali senza guida in grigio; scheda "Prima serata" se esistono i sensori `sensor.<id>_program_primetime`. Toccando un canale la TV ci va (`media_player.play_media`, `media_content_type: channel`, SamsungTV Smart).
- Ripiego quando i sensori del canale non sono disponibili: ultimo canale scelto dalla card, salvato nel browser.
- **Loghi emittenti**: piccolo logo (30 px, fondo neutro) nella riga canale e in ogni riga dell'EPG. Sorgente automatica: entita' `image.<id>_icon` dell'integrazione XMLTV EPG (opzione "enable_channel_icons"); in alternativa campo facoltativo `logo` (URL) per canale in `epg_channels`. Nessun logo e' incluso nella card. Senza logo resta il numero.
- **Prima serata**: la scheda compare da sola se esistono i sensori `sensor.<id>_program_primetime` (opzione dell'integrazione, orario a scelta).
- Editor: sezione "Guida TV / EPG" (sensori canale ed elenco canali, una riga per canale).

## 2026-11-03 — 1.16.4 (da provare): costo piu' affidabile, frigo senza "Fine/Durata", telecomando a pulsante

- **Costo (statistiche automatiche)**: Oggi, Mese e Anno ora includono anche l'ora in corso (prima il costo restava indietro fino a un'ora, perche' le statistiche orarie arrivano solo a ora chiusa). Se manca il prezzo, sotto la tabella compare la spiegazione (campo non impostato, entita' inesistente o senza valore numerico) invece di un "—" muto. Il prezzo accetta anche la virgola e puo' essere un `sensor` o un `number`, non solo un `input_number`.
- **Controllo costi su tutte le card**: "Ultimo ciclo > Costo" e le righe periodo non mostrano piu' un falso "0.00 €" quando l'attributo del package e' vuoto (null); accettano la virgola. Clima: "Costo totale stimato" compare solo con un prezzo valido (prima 0,00 €). Energia: i valori `unavailable`/`unknown` sono "—". Caldaia: `gas_price` accetta la virgola.
- **Card NAS**: se il prezzo non e' leggibile mostra "—" invece di "0,00 €".
- **Frigorifero**: nell'editor spariscono Avanzamento programma e Fine prevista; sulla card non compaiono piu' "Fine" e "Durata" dell'ultimo ciclo (senza `cycle_sensor` sparisce tutto il riquadro). Le configurazioni con `side` o `cycle_sensor` restano com'erano.
- **TV**: nuova opzione `samsung_remote_position: button`: il telecomando resta chiuso e si apre dal pulsante `mdi:remote-tv` accanto all'ingranaggio. Predefinito `below` (come prima). Presente anche nell'editor.

## 2026-11-03 — 1.16.3: layout classico/centrato nell'editor di tutti gli elettrodomestici

- **Editor visuale**: la card Elettrodomestici (`custom:shc-appliance-clone-card`) ha ora il campo **Layout** (Classico / Centrato, chiave `layout`, predefinito Classico) per tutti i tipi: frigorifero, forno, friggitrice ad aria, microonde, piastra, piano a induzione, lavatrice, asciugatrice, lavastoviglie, TV e tablet. Prima si poteva scegliere solo il menu `layout_entity` nelle impostazioni avanzate.
- **Impostazioni (ingranaggio)**: se la card ha `layout_entity` ma nessuna sezione "Aspetto" scritta a mano, la riga **Layout** compare da sola (come sul Forno), anche sul frigorifero.
- Resa verificata con ogni layout su frigorifero, microonde, piastra, friggitrice, forno e piano a induzione. Senza `layout` nulla cambia (resta Classico).

## 2026-11-03 — 1.16.2: schermi stretti, immagine nell'editor, ventilatore RF/IR (#8, #3)

- **Telefono (#8)**: nelle card Proxmox, Server Home Assistant, NAS e Fritz!Box il valore non viene piu' troncato ("31/10/20…", "2026.…", "DSM 7.4.1-9008…"): se etichetta e valore non stanno insieme, il valore va a capo sotto l'etichetta. Il titolo va a capo invece di troncarsi e sotto i 480 px i pulsanti dell'intestazione sono un po' piu' piccoli. Su schermi larghi nulla cambia.
- **Nuovo `date_format`** (`full` predefinito, `short`, `auto`): data di avvio corta "31/10 09:41" (con `auto` solo sotto i 480 px) su Proxmox, Server HA e Fritz!Box.
- **Immagine personalizzata (#8)**: il campo "Immagine personalizzata" e' ora nell'editor visuale anche di Proxmox, Server Home Assistant, Fritz!Box ed Elettrodomestici (come NAS e UPS). Sugli elettrodomestici disegnati in vettoriale la tua immagine sostituisce il disegno.
- **Ventilatore (#3)**: nuova opzione `power_script_state` sulla card ventilatore (entita' che dice se e' acceso): con ventilatori RF/IR (Broadlink) il tasto diventa verde, le pale girano e `power_script_off` parte. Senza, la card ricorda l'ultimo comando inviato. Esempio completo in `docs/ventilatore.md`.

## 2026-11-02 — HACS default store

- Added to the HACS default store (hacs/default#11212): ora si installa cercando "Smart Home Cards" in HACS, senza repository personalizzato. Nessuna nuova versione.

## 2026-11-02 — 1.16.1: escape HTML dei valori provenienti da entita' e configurazione

- **Sicurezza**: nomi di sorgenti (`source_list` / `samsung_sources`), modalita' immagine/audio, nomi e colori delle app (`samsung_apps`) del telecomando Samsung, unita' di misura e colori delle serie nel popup grafico e la soglia della card Zigbee passano ora da `esc()` prima di finire in `innerHTML`. Un nome contenente markup viene mostrato come testo; il servizio chiamato riceve sempre il nome originale (l'attributo e' decodificato dal browser).
- Nessun cambiamento di funzione.

## 2026-11-01 — 1.16.0: telecomando Samsung sotto la card TV

- **Nuovo**: opzione `show_samsung_remote: true` (predefinita `false`) sulla card Elettrodomestici con `artwork: tv`: sotto la card compare lo stesso telecomando in stile Samsung di `samsung-tv-remote-card` (tasti, D-pad, volume/canali, tasti colorati, app, sorgenti, immagine/audio, Art Mode), integrato nel bundle (una sola risorsa, nessun conflitto se `samsung-tv-remote-card` e' installata: elemento interno `shc-samsung-remote`).
- Opzioni facoltative: `samsung_entity`, `samsung_remote_entity`, `samsung_turn_on_script`, `samsung_layout`, `samsung_apps`, `samsung_sources`, `samsung_show_picture|sound|art|ambient`. Editor visuale: spunta "Mostra il telecomando Samsung sotto la card" con i campi TV ed entita' remote.
- Requisiti: integrazione SamsungTV Smart (HACS) per tasti, app, immagine/audio e Art Mode; con la sola integrazione core funzionano i comandi `media_player` standard.
- Senza l'opzione la card TV resta identica a prima (verificato: nessun elemento aggiunto, nessun errore in console).
- Documentazione in README e `docs/elettrodomestici.md`, con screenshot.

## 2026-11-01 — 1.15.1: pulsante script piu' chiaro, ventilatore con script, immagine personalizzata, Volume 2 a scomparsa (#3, #7)

- **Pulsante di accensione con script** (elettrodomestici): resta acceso (verde) quando l'apparecchio e' acceso. Lo stato viene da `power_script_state` (nuovo, facoltativo), altrimenti dal consumo; con i telecomandi IR/RF senza feedback la card ricorda l'ultimo comando inviato, cosi' `power_script_off` parte davvero quando l'apparecchio e' acceso. Prima il tocco lanciava sempre lo script di accensione se il consumo era sotto la soglia di standby.
- **Ventilatore**: `power_script` / `power_script_off` anche sulla card ventilatore (il tasto power avvia lo script al posto del servizio `fan`).
- **Immagine personalizzata**: opzione `image` nelle card NAS, UPS, Fritz!Box, Server, Proxmox ed Elettrodomestici (percorso `/local/...` o URL). Con due UPS puoi usare due foto diverse.
- **NAS**: la riga Volume 2 compare solo se `sensors.vol2` e' configurato.
- Tutto facoltativo: senza le nuove opzioni le card restano come prima.

## 2026-10-31 — 1.15.0: quattro nuovi elettrodomestici e accensione con script (#3)

- **Nuovi disegni** nella card elettrodomestici: `airfryer` (friggitrice ad aria), `microwave` (microonde), `griddle` (piastra / bistecchiera), `induction` (piano a induzione), con animazione "in funzione" e icona nell'intestazione. Presenti nella lista dei tipi dell'editor.
- **Piano a induzione**: opzione `zones_entity` (numero di zone accese, oppure elenco come `1,3`): le zone non attive restano spente. Senza, si accendono tutte insieme.
- **Accensione con script** per tutti gli elettrodomestici: `power_script` (script, scena, pulsante... oppure azione diretta come `remote.send_command`) e `power_script_off` facoltativo. Pensata per apparecchi IR/RF (Broadlink). Pulsante nella testata, solo se impostato; campi anche nell'editor.
- Tutto è facoltativo e spento di default: le card esistenti restano identiche (verificato confrontando il markup prima e dopo su Lavatrice, Asciugatrice, Lavastoviglie, Frigo, Tablet, Forno e TV).
- Documentazione ed esempi YAML in `docs/elettrodomestici.md`; galleria nel README.

## 2026-10-31 — 1.14.2: stato della presa sulla card (#3)

- **Nuovo (#3)**: opzione `show_socket_state: true` (predefinita `false`) sulla card elettrodomestici: nella testata compare l'indicatore della presa `power_cut_entity` (verde "Presa ON", grigio "Presa OFF", "Presa non disponibile"); un tocco apre la scheda dell'interruttore. Funziona anche con `allow_power_cut` spento.
- Editor visuale: spunta "Mostra sulla card lo stato della presa", vicino a quella di "Togli corrente".
- Senza l'opzione la card resta identica a prima.

## 2026-10-31 — 1.14.1: climatizzatore, ventola e pulsanti (#4, #5, #6)

- **Fix (#4)**: i nomi delle velocità della ventola sono riconosciuti senza distinguere maiuscole e minuscole (`Auto`, `auto`, `Silence`...); aggiunto `silence` → "Silenzioso". Il click invia sempre il valore reale di `fan_modes`.
- **Fix (#4)**: l'automazione della ventola nel package `clima.yaml` usa il valore reale di `fan_modes`, quindi funziona sia con Daikin Onecta (`auto`) sia con la Daikin AC core (`Auto`).
- **Nuovo (#6)**: il pulsante **Consumi** compare solo se c'è almeno uno tra `power_entity`, `energy_entity` o `consumption.*`; il pulsante **Programmazione** solo se gli helper di `schedule` esistono in Home Assistant.
- **Nuovo (#6)**: opzioni `hide_consumi` e `hide_schedule` per nascondere i pulsanti a mano.
- **Nuovo (#5)**: opzione `fan_auto_in_schedule`: toglie la pillola "Ventola automatica" dalla card e mette l'interruttore nel popup Programmazione (che si apre anche senza helper di programmazione).
- Editor visuale: aggiunte le tre opzioni. Tutte sono spente di default.
- Nota aggiornamento: se usavi la card senza sensori di consumo o senza helper di programmazione, i due pulsanti ora non compaiono più (prima aprivano un popup vuoto).

## 2026-10-30 (2) — 1.14.0: Tablet a muro e "Togli corrente" facoltativo

- **Elettrodomestici, nuovo disegno `tablet`**: tablet a muro con lo schermo che si illumina quando lo stato è "running"; nell'editor visuale compare come "Tablet a muro".
- **`side.rows`**: nuove icone `sun`, `user`, `home` e nuovo formato `ratio` (con `max`, es. 60 su 255).
- **Nuove opzioni**: `hide_consumi: true` (nasconde il pulsante Consumi per dispositivi senza energia) e `bar_color` (colore fisso della barra principale, es. batteria verde).
- **Opzione "Togli corrente" (solo per chi la vuole)**: `power_cut_entity` (uno `switch.*`) e `allow_power_cut` (predefinito `false`). Nell'editor c'è la sezione "Togli corrente (facoltativo)"; la spunta resta attiva solo dopo una conferma "Sei sicuro?" e ogni spegnimento chiede di nuovo conferma. Non viene mai offerta per il disegno `fridge` né per entità frigo/freezer. Non è attiva in nessun esempio.
- Le modifiche sono solo aggiuntive: le altre card non cambiano.
- README: nuove sezioni Frigo e Tablet a muro con immagine ed esempio YAML.

## 2026-10-30 — 1.13.0: Frigorifero e Samsung con LocalThings

- **Elettrodomestici, nuovo disegno `fridge`**: frigorifero (anche come icona piccola). Per un frigo non smart basta la presa con misura dei Watt.
- **Elettrodomestici, nuova opzione `side`**: al posto del riquadro "Ultimo ciclo" un pannello tuo con fino a 4 righe (`label`, `icon`, `entity`, `format`: `onoff`, `hours`, `count`, `percent`, `kwh`, `since`). Vale per qualunque disegno. Nell'editor visuale c'è anche "Frigorifero" tra i tipi.
- **Niente interruttore on/off sul frigo, di proposito**: così un tocco sbagliato non può togliere corrente al cibo. Spiegato nella guida.
- **Package `frigo.yaml`**: compressore acceso dedotto dai Watt (con attese anti-picco) e contatori di oggi (tempo acceso, avvii).
- **Elettrodomestici Samsung con LocalThings** (asciugatrice e simili): pulsanti Avvia/Pausa/Stop (`controls.start_button`, `pause_button`, `running_entity`...), `select` extra, formati `minutes`/`hms`, `zero_label`, `hide_values`, avvisi `warn_entities` con `not_states` e `{state}` nell'etichetta.
- Guida [docs/elettrodomestici.md](docs/elettrodomestici.md): nuove sezioni "Frigorifero non smart" e "Samsung con LocalThings".

## 2026-10-28 (2) — 1.12.1: banda della potenza solo se c'è il sensore

- **Elettrodomestici**: la banda "Potenza attuale" non compare più se manca il sensore in Watt (`power_entity` vuoto o entità che non esiste): niente più barra ferma a 0 W. Nuova opzione `hide_power: true` (anche nell'editor) per toglierla comunque. `power_entity` non è più obbligatorio se c'è `live.state_entity`: chi ha un elettrodomestico smart senza presa con misura usa solo lo stato.
- **Climatizzatore**: stessa logica, opzione `hide_power` anche nell'editor (sezione Consumi).
- **Fix Climatizzatore, Stufetta, Ventilatore, Caldaia**: le righe senza sensore configurato (umidità, esterna, pressione...) restavano visibili con "—" invece di sparire.
- **README**: immagini e link con indirizzi completi, così anche la pagina della card dentro HACS mostra la galleria come su GitHub.

## 2026-10-28 — 1.12.0: Climatizzatore, pulsante "Ventola automatica"

- **Climatizzatore**: nuovo campo `fan_auto_entity` (anche nell'editor visuale). Sulla card compare il pulsante **Ventola automatica / Ventola manuale** che apre il popup Ventola, dove un interruttore accende o spegne l'automazione. Scegliere a mano una velocità spegne l'automatica da sola. Nuovo campo facoltativo `fan_auto_hint` per il testo di spiegazione.
- **Package `clima.yaml`**: aggiunti `input_boolean.clima_salone_ventola_automatica` e l'automazione che porta la ventola su auto, 3 o 2 a seconda di quanto manca alla temperatura impostata (cambia la ventola solo quando serve).
- Guida [docs/clima.md](docs/clima.md) aggiornata.

## 2026-10-28 — 1.11.3: card Proxmox, logo giusto e campi mancanti nell'editor

- **Fix Proxmox**: senza `artwork` la card mostrava il logo di Home Assistant al posto di quello di Proxmox; ora il predefinito è `proxmox` (anche quando la card viene aggiunta dal selettore). Segnalato nella issue #2.
- **Editor Proxmox**: aggiunti i campi che mancavano nella sezione Sistema: stato del nodo, contenitori attivi, VM attive, ultimo avvio, RAM usata, RAM libera e disco local-lvm. Prima si potevano impostare solo da YAML.
- Guida [docs/proxmox.md](docs/proxmox.md) aggiornata.

## 2026-10-26 (2) — 1.11.2: galleria animata nel README, due fix

- **README**: nuova sezione "Tutte le card a colpo d'occhio" con tutte le 17 card; elettrodomestici, climatizzatore, stufetta, ventilatore, caldaia e rete Zigbee sono GIF animate, accese e in funzione.
- **Fix Caldaia**: quando l'acqua calda era in uso, la card scriveva "In uso" sopra tutta la card e la svuotava (la classe di stato aveva lo stesso nome della riga Acqua).
- **Fix Stufetta, Ventilatore, Caldaia** con "Nascondi se scollegata": quando il dispositivo tornava online, il badge di stato in alto restava vuoto fino al ricaricamento della pagina.

## 2026-10-26 — Alexa: scegli su quali dispositivi annunciare, card per card

- **Energia, Elettrodomestici, FritzBox**: nell'ingranaggio ci sono 4 nuovi interruttori **↳ Alexa Salone, Bagno, Cameretta, Camera**. Ogni card annuncia solo sulle Alexa accese, anche più di una (es. Energia su salone e bagno, Lavatrice solo in salone). Niente più elenco di dispositivi da scrivere nel package.
- Script condiviso `notifica_vocale_alexa`: nuovo campo facoltativo `flag_dispositivi`. Guida: [docs/centro-notifiche.md](docs/centro-notifiche.md#scegliere-su-quali-alexa-annunciare).
- **Energia, avviso soglia**: Alexa lo dice **una volta sola** (volume 0,5) e poi aspetta almeno 5 minuti, invece di ripeterlo ogni 10 secondi finché il consumo resta alto.
- Nessuna modifica al file JS delle card: aggiornare i package e le `settings_sections`.

## 2026-10-25 (9) — 1.11.1: barre staccate anche su Climatizzatore e Stufetta

- **Climatizzatore e Stufetta**: la barra dell'umidità è staccata di qualche pixel da quella della temperatura, come nella Caldaia: si legge meglio (opzione `bar_gap: false` per attaccarle).
- **Climatizzatore**: l'aria animata segue la **potenza** della presa: rallenta e sbiadisce quando l'inverter modula, e sotto `idle_power` (60 W) la card mostra "In pausa". Utile con le integrazioni che non dicono se il compressore è fermo (es. Daikin Onecta).
- Guide: specificato che le immagini dei dispositivi sono animate (si muovono come una GIF e cambiano colore in base a temperatura, stato e livello).

## 2026-10-25 (8) — 1.11.0: comandi a distanza per gli elettrodomestici, scale più fitte

- **Elettrodomestici, comandi a distanza** (nuovo campo `controls`, facoltativo): riquadro **Comandi** sotto il riepilogo con Avvia, Stop (doppio tocco per sicurezza), Accendi/Spegni e il popup **Programmi** con programmi, opzioni e avvio ritardato (Subito…8 h). Pensato per Home Connect (esempio reale: lavastoviglie Bosch, nomi dei programmi in italiano); con `machine_select` anche Avvia/Pausa/Riprendi/Stop per gli elettrodomestici SmartThings che li accettano. Se il controllo remoto è spento sulla macchina, i pulsanti si disattivano e la card spiega cosa fare. Guida: [docs/elettrodomestici.md](docs/elettrodomestici.md), sezione "Comandi a distanza".
- **Climatizzatore, Stufetta, Caldaia**: la scala della temperatura ha un numero **per ogni grado** (nuova opzione `scale_step` per tornare a 2 o più). Il Ventilatore resta com'era.
- **Caldaia**: la barra della pressione è **staccata** di qualche pixel da quella della temperatura e ha un numero **ogni 0,25 bar** (nuova opzione `pressure_scale_step`).
- Schermate aggiornate di Climatizzatore, Stufetta e Caldaia.

## 2026-10-25 (7) — 1.10.0: Stufetta, Ventilatore, Caldaia e caloriferi

- **Nuova card 🔥 Stufetta** (`shc-heater-card`): stufetta animata con onde di calore per livello (H1/H2/H3), gauge dritta con temperatura e umidità della stanza e cursore della soglia, pulsanti per livelli, solo ventilazione e oscillazione, popup gestione automatica, impostazioni e stato. Esempio reale: Dreo 314S (DR-HSH004S), ma va bene qualsiasi stufetta `climate.`. Package [`packages/stufetta.yaml`](packages/stufetta.yaml): ogni accensione parte in H3, alla soglia della stanza scende a H1/H2. Guida: [docs/stufetta.md](docs/stufetta.md).
- **Nuova card 🌀 Ventilatore** (`shc-fan-card`): pale animate con velocità reale, testa che oscilla, nebbia e luce colorata; velocità con − e +, modalità, oscillazione, nebbia; popup programmazione (una tantum, giorno/notte, timer), nebbia e luce, stato e manutenzione (serbatoio, ore di pulizia). Esempio reale: Dreo DR-HEC005S con nebulizzatore, ma va bene qualsiasi ventilatore `fan.`. Package [`packages/ventilatore.yaml`](packages/ventilatore.yaml). Guida: [docs/ventilatore.md](docs/ventilatore.md).
- **Nuova card 🔥 Caldaia e caloriferi** (`shc-boiler-card`): caldaia animata collegata a un calorifero (fiamma, mandata/ritorno, acqua calda), gauge dritta con temperatura di casa e impostata (anche da spenta) e **barra della pressione impianto** con lancetta; − e + anche a caldaia spenta; modalità, programmi P1/P2/P3, camino; **consumi gas** oggi/settimana/mese/anno e storico per giorni, settimane, mesi e anni, divisi riscaldamento e acqua calda, dalle statistiche a lungo termine. Esempio reale: Baxi Luna Classic con Remeha Home, ma va bene qualsiasi caldaia o termostato `climate.`. Package [`packages/caldaia_remeha.yaml`](packages/caldaia_remeha.yaml) (gas stimato, avvisi pressione e caldaia offline; i sensori del gas non tornano a 0 quando la caldaia è offline, così le statistiche non contano doppio). Guida: [docs/caldaia.md](docs/caldaia.md).
- **Nascondi se scollegata** (stufetta, ventilatore, caldaia): casella nell'editor e interruttore nel popup ℹ️. Quando il dispositivo non risponde la card diventa una striscia bassa "… offline"; toccandola si riapre la card o si toglie l'opzione. La scelta fatta dal popup viene salvata nella dashboard.
- Editor visuale: nuovo tipo di campo sì/no (casella).

## 2026-10-25 (6) — 1.9.1: Climatizzatore con split animato e gauge dritta

- **Card ❄️ Climatizzatore**: in alto lo **split che soffia aria**, animato come il cestello di lavatrice e lavastoviglie. Aria blu in raffrescamento, arancio in riscaldamento, azzurra in deumidifica, grigia in ventilazione; tenue quando la stanza è in temperatura, ferma e grigia da spento. Sul display la temperatura impostata.
- **Gauge dritta** al posto di quella rotonda: scala della temperatura sopra con lancetta della stanza e **lancetta rossa della temperatura impostata** (anche a clima spento), barra dell'umidità 2 px sotto con la sua scala e lancetta. Lancette bianche con contorno nero, leggibili su ogni colore.
- **− e + funzionano anche a clima spento**: imposti la temperatura prima di accenderlo.
- Tolta la barra "Umidità stanza" in fondo (è già nella gauge dritta).
- Nuove opzioni `hero` (`immagine` o `gauge` per la gauge rotonda di prima, ora con lancette a contorno nero), `segments` e `humidity_segments`. Non serve più gauge-card-pro.
- Guida aggiornata con schermate chiaro/scuro, riscaldamento e spento: [docs/clima.md](docs/clima.md).

## 2026-10-25 (5) — 1.9.0: nuova card Climatizzatore

- **Nuova card ❄️ Climatizzatore** (`shc-climate-card`), layout centrato di default. Al posto della foto c'è la **gauge** (gauge-card-pro, oppure la gauge standard di HA se non è installata) con temperatura stanza, temperatura impostata e umidità.
- Comandi diretti: accendi/spegni (riaccende nell'ultima modalità), − e + con più tocchi raccolti in un solo comando, un pulsante per ogni modalità supportata, alette oscillanti.
- Riquadro Clima: stanza, impostata, umidità, esterna, potenza, consumo di oggi. Barre potenza e umidità.
- **⚙️ Programmazione** accensione/spegnimento una tantum, con pillola sulla card quando è attiva. **📊 Consumi** freddo/caldo per giorno, settimana, mese, anno. **🌀 Ventola e alette** con preset. **ℹ️ Stato e diagnostica** con sensori di errore che fanno scattare l'avviso.
- Nuovo package [`packages/clima.yaml`](packages/clima.yaml) (sintassi aggiornata `triggers:`/`actions:`). Editor visuale incluso.
- Guida: [docs/clima.md](docs/clima.md).

## 2026-10-25 (4) — 1.8.3: ordine elenco Zigbee

- Elenco Dispositivi della card Rete Zigbee: di nuovo prima gli offline, poi in ordine alfabetico.

## 2026-10-25 (3) — 1.8.2: abbinamento con conto alla rovescia e ripetitore scelto

- **Card Rete Zigbee, ⚙️ Abbinamenti**: conto alla rovescia grande con barra del tempo che resta (anche nel badge della card), pulsante Ferma abbinamento.
- **Abbina tramite**: si può forzare l'abbinamento da un ripetitore preciso o dal solo coordinatore, come nell'interfaccia di Zigbee2MQTT.
- Elenco Dispositivi in **ordine alfabetico** (gli offline restano evidenziati in rosso e filtrabili).
- Package: nuovo `sensor.zigbee_abbinamento_fine` (MQTT, da `bridge/info`). Nuove opzioni card `pairing_end_entity` e `base_topic`.

## 2026-10-25 (2) — 1.8.1: fix card Rete Zigbee

- **Fix**: il pulsante "Apri" dell'interfaccia Zigbee2MQTT portava alla dashboard principale. Il percorso giusto è quello del pannello nel menu laterale (es. `/45df7312_zigbee2mqtt`): le versioni recenti di Home Assistant non hanno più `/hassio/ingress/...`. Esempio e guida corretti.
- La colonna a destra non ripete più l'LQI medio, già mostrato nella barra "Segnale medio".

## 2026-10-25 — 1.8.0: nuova card Rete Zigbee

- **Nuova card 📡 Rete Zigbee** (`shc-zigbee-card`) per Zigbee2MQTT, stessa grafica della card FritzBox. Simbolo Zigbee animato: verde con onde radio se tutto è online, rosso che trema se qualcosa è offline. A destra LQI medio, LQI minimo con il nome del dispositivo, dispositivi a rete e a batteria; la riga "Batt. bassa" compare solo sotto soglia.
- **⚙️ Abbinamenti**: permit join, ultimi dispositivi abbinati, versione e stato del bridge, livello di log, apertura dell'interfaccia Zigbee2MQTT, riavvio con conferma.
- **📊 Dispositivi**: elenco con foto (cartella locale, altrimenti dal sito di Zigbee2MQTT), filtri, ricerca, tacche del segnale, batteria, "offline da". Scheda del singolo dispositivo con esclusione da conteggio e avvisi.
- **🔋 Segnale e batterie**: classifiche dal più debole e dalla più scarica.
- **🔔 Notifiche**: avvisi offline/nuovi dispositivi/batteria bassa, soglie, fascia oraria con riepilogo all'apertura, già avvisati, esclusi, notifica di prova.
- **📈 Grafici**: dispositivi online, LQI medio, LQI minimo.
- Nuovo package [`packages/centro_controllo_zigbee.yaml`](packages/centro_controllo_zigbee.yaml): sopravvive a riavvii e ricaricamenti senza avvisi doppi. Editor visuale incluso.
- Guida: [docs/zigbee.md](docs/zigbee.md).

## 2026-10-20 — 1.7.0: card Alexa configurabili senza toccare il JS

- **Alexa Memo e Alexa WebRadio**: speaker, stazioni, script aggiungi/rimuovi e giorni della sveglia non sono più scritti dentro `smart-home-cards.js`. Sono nuove opzioni della card: `devices` (Memo), `speakers`, `stations`, `image_path`, `add_script`, `remove_script`, `alarm_days` (WebRadio). Prima andavano modificati nel file JS, e ogni aggiornamento HACS cancellava le modifiche.
- I valori di prima restano come **default**: chi usa i miei package non deve cambiare niente, la card appare identica.
- **Editor visuale**: gli elenchi (speaker, stazioni, giorni) si modificano con Aggiungi/Rimuovi, ogni elenco si apre con "mostra/modifica".
- Uno speaker senza `name` prende il friendly name dell'entità.
- I chip degli speaker della WebRadio lanciano gli script con `script.turn_on`, come la card Alexa Annuncio Testo.
- **README e guida installazione**: per HACS si parte dalla ricerca diretta di "Smart Home Cards"; il repository personalizzato resta come alternativa.
- **Guida Elettrodomestici**: esempio completo di `week_rows` (sezione "Ultimi 7 giorni") e controllo delle statistiche per `energy_stat_entity`.
- Guida aggiornata: [docs/alexa.md](docs/alexa.md#speaker-stazioni-e-sveglia-personalizzati).

## 2026-09-26 (2) — Fix grafici: etichette a 4 cifre tagliate su tutte le card

- **Fix**: nel popup Grafici, quando un valore arrivava a 4 cifre (es. "2623"), l'etichetta sull'asse veniva tagliata — il margine era stato allargato solo per la card Energia (che mostra spesso Watt a 4 cifre), le altre 8 card con grafico (Elettrodomestici, Server HA, NAS, UPS, Proxmox) avevano ancora il margine vecchio. Ora tutte usano lo stesso margine più largo. Verificato dal vivo sul grafico CPU/RAM della card NAS, nessuna rottura visiva.

## 2026-09-26 — Nuova card Alexa WebRadio

- **Nuova card 📻 Alexa WebRadio** (`shc-alexa-webradio-card`): stazioni TuneIn e playlist Spotify/Amazon Music/Deezer su Alexa multiroom, in griglie con logo piccolo (non a schermo intero) raggruppate per servizio. Volume, chip per aggiungere/rimuovere gli speaker dal gruppo, e due pulsanti dedicati per **Sveglia programmata** (due orari, giorni della settimana) e **Volume ridotto automatico** allo spegnimento, entrambi in popup senza uscire dalla card.
- **Editor visuale** incluso fin dal primo rilascio (nessun giro extra come per le prime due card Alexa).
- Nuovo package: [`packages/alexa_webradio.yaml`](packages/alexa_webradio.yaml) — ripulito dal tag di versione legacy `[V1.8]` e dalla sintassi `service:` (ora `action:`), stessa logica del package originale.
- Guida aggiornata: [docs/alexa.md](docs/alexa.md).

## 2026-09-25 — Fix ingranaggio vuoto, guida installazione più chiara

- **Fix**: l'icona ⚙️ Impostazioni, su una card senza `settings_sections`/`actions` configurati (il caso di chi installa via HACS e usa solo l'editor visuale), si apriva mostrando un popup vuoto — facile scambiarlo per "non fa niente". Ora mostra "Nessuna impostazione configurata" su tutte le card che ne erano prive (Elettrodomestici, FritzBox, Server HA, NAS, Energia, Differenziata, Proxmox — la UPS lo aveva già).
- **Guida installazione** (`docs/installazione.md`): aggiunta una checklist esplicita, per punti, di cosa resta comunque da fare a mano dopo l'installazione via HACS (foto prodotto, package reale, blocco `settings_sections`/`actions`, layout) — prima queste info erano solo accennate ed era facile perdersele, pensando che la card fosse rotta invece che semplicemente non ancora configurata. Aggiornato anche l'elenco delle guide (mancavano Differenziata, Centro Notifiche, Alexa) e corretto un link a un repo vecchio per Energia Casa.
- Ogni guida di card ripete ora lo stesso avviso nella propria sezione "🖊️ Editor visuale": l'editor a campi non può scrivere `settings_sections`/`actions`, va sempre incollato a mano dal blocco YAML della guida.

## 2026-09-24 — Nuove card Alexa: Annuncio Testo e Memo

- **Nuova card 🔊 Alexa Annuncio Testo** (`shc-alexa-text-card`): scrivi un messaggio, scegli lo speaker (o il gruppo multiroom) e il volume, e lo riproduci con un tap su Alexa. Guida: [docs/alexa.md](docs/alexa.md).
- **Nuova card 🔊 Alexa Memo** (`shc-alexa-memo-card`): fino a **4 promemoria vocali indipendenti**, ciascuno con proprio testo, intervallo di date + orario (oppure singola data/ora se non ripetuto) e dispositivi Alexa scelti con chip multi-selezione nell'editor visuale. Campo **Persona** opzionale: se all'orario previsto la persona non è in casa, l'annuncio resta "in sospeso" e viene fatto pochi minuti dopo il suo rientro. Uno stepper sulla card Memo 1 sblocca progressivamente Memo 3 e 4.
- Entrambe riusano il motore vocale condiviso di `centro_notifiche_alexa.yaml`, lo stesso già usato da Raccolta Differenziata e dalle altre card.
- **Editor visuale** per entrambe (mancava al primo rilascio): "Aggiungi card" ora propone i campi giusti invece di lasciarti scrivere lo YAML a mano.
- Nuovi package: [`packages/alexa_text.yaml`](packages/alexa_text.yaml) (rinominato da `alexa_google_text.yaml`, "Google" era solo un residuo di naming legacy), [`packages/memo_alexa.yaml`](packages/memo_alexa.yaml).
- Card **NAS Synology**: aggiunto il campo **Stato di sicurezza** all'editor visuale — era già gestito dalla card e documentato, ma non selezionabile senza scrivere YAML a mano.
- Schermate reali (tema scuro) per entrambe le card Alexa, i loro editor e il popup "Come funziona" del memo.

## 2026-09-21 (sera) — Grafici, Statistiche e differenziata

- **Nuovo pulsante 📈 Grafici** su tutte le card: finestra con il grafico storico in **24 h · 7 gg · 30 gg · da … a** (date a scelta), che si adatta a PC e smartphone, con linea guida, minimo/media/massimo e curve sovrapposte dove serve. Guida: [docs/grafici.md](docs/grafici.md).
- I grafici usano la **cronologia reale** fino a 8 giorni (per la potenza si tiene il **picco**: 2 100 W restano 2 100 W, non una media di 400 W) e le statistiche a lungo termine oltre; linea a gradini come lo stato reale.
- Toccando le barre delle card (CPU, batteria, carico, circuiti…) si apre lo stesso grafico, non più solo le ultime 6 ore.
- Card **Elettrodomestici**: nel popup **Statistiche** (barrette) tornano tutti i consumi: per periodo (oggi, ieri, mese, anno…), ultimi 7 giorni e i due istogrammi (mese e anno).
- Card **FritzBox**: la campanella degli aggiornamenti è l'ultimo pulsante a destra; le due barre live hanno il fondoscala uguale alla **portante agganciata + 2%** (download con il download, upload con l'upload).
- Card **Raccolta differenziata**: nuovo pulsante **Tipi di raccolta** (l'ultimo a destra) per scrivere a mano i tipi di rifiuto del proprio comune; Impostazioni in finestra nativa. Guida, package e schermate nel repo dedicato [ha_garbage](https://github.com/Simonz82/ha_garbage).
- Tutte le schermate della guida sono rifatte (classico/centrato, chiaro/scuro).

## 2026-09-21 — Layout classico / centrato

- Ogni card si può mostrare in **due layout**: *classico* (foto a sinistra) o *centrato* (foto al centro in alto, informazioni su due colonne, poi le barre). La scelta è la prima riga **Layout** delle Impostazioni di ogni card. Nuova guida: [docs/layout.md](docs/layout.md), con le schermate di tutte le card nei due layout e nei due temi.
- Nuovo package [`packages/layout_schede.yaml`](packages/layout_schede.yaml) con un menu (`input_select`) per card; nuovi parametri della card `layout_entity` e `layout`.
- Le righe `input_select` dei popup nativi sono ora un vero **menu a tendina** (prima aprivano la finestra dell'entità).
- Card **Energia Casa**: divisione 40/60 nel layout centrato; in "Top consumo" si accorcia il nome del dispositivo e mai i watt; grafico delle barre più alto con etichette dell'asse non tagliate.
- Card **UPS**: la riga del layout sta in una sezione "Aspetto" a parte.
- Rimossi dal codice e dalle descrizioni i riferimenti a un'altra famiglia grafica: le card sono semplicemente "card per Home Assistant".

## 2026-09-17 — Prima pubblicazione

- Pubblicate le 7 card: Elettrodomestici, Energia Casa, FritzBox, Server Home Assistant, NAS Synology, Proxmox, UPS.
- Guida di installazione passo-passo, guida al mini-linguaggio del popup Impostazioni (`settings_sections`), guida al pattern di notifiche personalizzate push/Alexa.
- Documentazione campo per campo per ogni card, con esempi YAML completi.
