# smart-home-cards

**Home Assistant Lovelace cards: beautiful, complete, one file. / Card Lovelace belle e complete per Home Assistant, in un solo file.**

[![HACS Default](https://img.shields.io/badge/HACS-Default-41BDF5.svg)](https://github.com/hacs/default)
[![Release](https://img.shields.io/github/v/release/Simonz82/smart-home-cards)](https://github.com/Simonz82/smart-home-cards/releases/latest)
[![License: MIT](https://img.shields.io/github/license/Simonz82/smart-home-cards)](LICENSE)
[![Validate](https://github.com/Simonz82/smart-home-cards/actions/workflows/validate.yml/badge.svg)](https://github.com/Simonz82/smart-home-cards/actions/workflows/validate.yml)

[![Open in Marketplace (HACS)](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Simonz82&repository=smart-home-cards&category=plugin)

**[🇬🇧 English](#english) · [🇮🇹 Italiano](#italiano)**

> English first because the project is used worldwide (HACS, Dutch and English users); the Italian version below is complete and identical in content. / Inglese per primo perché il progetto è usato in tutto il mondo; la versione italiana qui sotto è completa e identica nei contenuti.

---

<a id="english"></a>
## 🇬🇧 English

### What is it?
Beautiful, complete Lovelace cards for Home Assistant. One JavaScript file, 20 cards, a built-in visual editor (no YAML needed), a settings pop-up and a statistics pop-up on every card. Works on desktop and phone.

Tap a card to open its guide.

<table width="100%">
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/lavatrice.gif" width="100%" alt="🧺 Washing machine"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🧺 Washing machine</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/asciugatrice.gif" width="100%" alt="🧺 Dryer"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🧺 Dryer</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/lavastoviglie.gif" width="100%" alt="🍽️ Dishwasher"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🍽️ Dishwasher</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/forno.gif" width="100%" alt="🍗 Oven"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🍗 Oven</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/frigo.gif" width="100%" alt="🧊 Fridge"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md">🧊 Fridge</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/friggitrice.gif" width="100%" alt="🍟 Air fryer"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">🍟 Air fryer</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/microonde.gif" width="100%" alt="📡 Microwave"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">📡 Microwave</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/piastra.gif" width="100%" alt="🥩 Griddle"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">🥩 Griddle</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/induzione.gif" width="100%" alt="🍳 Induction hob"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">🍳 Induction hob</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/pellet.gif" width="100%" alt="🔥 Pellet stove"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🔥 Pellet stove</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/stampante3d.gif" width="100%" alt="🖨️ 3D printer"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🖨️ 3D printer</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/batteria.gif" width="100%" alt="🔋 Battery"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🔋 Battery</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/contatore-acqua.gif" width="100%" alt="💧 Water meter"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">💧 Water meter</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/piscina.gif" width="100%" alt="🏊 Pool pump"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🏊 Pool pump</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tapparella.gif" width="100%" alt="🪟 Roller blind"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🪟 Roller blind</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/albero-natale.gif" width="100%" alt="🎄 Christmas tree"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🎄 Christmas tree</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/console.gif" width="100%" alt="🎮 Game console"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🎮 Game console</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tablet.gif" width="100%" alt="📱 Wall tablet"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md">📱 Wall tablet</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/energia.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/energia.gif" width="100%" alt="⚡ Home Energy"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/energia.md">⚡ Home Energy</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/clima.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/clima.gif" width="100%" alt="❄️ Air conditioner"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/clima.md">❄️ Air conditioner</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stufetta.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/stufetta.gif" width="100%" alt="🔥 Heater"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stufetta.md">🔥 Heater</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ventilatore.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/ventilatore.gif" width="100%" alt="🌀 Fan"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ventilatore.md">🌀 Fan</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/caldaia.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/caldaia.gif" width="100%" alt="🔥 Boiler and radiators"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/caldaia.md">🔥 Boiler and radiators</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scaldacqua.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/scaldacqua.gif" width="100%" alt="🚿 Water heater"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scaldacqua.md">🚿 Water heater</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/fritzbox.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/fritz.gif" width="100%" alt="📶 FRITZ!Box"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/fritzbox.md">📶 FRITZ!Box</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/zigbee.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/zigbee.gif" width="100%" alt="📡 Zigbee network"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/zigbee.md">📡 Zigbee network</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/homeassistant-server.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/server.gif" width="100%" alt="🖥️ Home Assistant server"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/homeassistant-server.md">🖥️ Home Assistant server</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/nas-synology.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/nas.gif" width="100%" alt="💾 Synology NAS"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/nas-synology.md">💾 Synology NAS</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/proxmox.gif" width="100%" alt="🖧 Proxmox"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md">🖧 Proxmox</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ups.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/ups.gif" width="100%" alt="🔋 UPS"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ups.md">🔋 UPS</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/differenziata.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/differenziata.gif" width="100%" alt="♻️ Waste collection"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/differenziata.md">♻️ Waste collection</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/centro-notifiche.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/notifiche.gif" width="100%" alt="🔔 Notification center"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/centro-notifiche.md">🔔 Notification center</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/alexa-testo.gif" width="100%" alt="🔊 Alexa text announce"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md">🔊 Alexa text announce</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/alexa-memo.gif" width="100%" alt="🔊 Alexa memo"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md">🔊 Alexa memo</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/alexa-webradio.gif" width="100%" alt="📻 Alexa web radio"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md">📻 Alexa web radio</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/altoparlante.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/altoparlante.gif" width="100%" alt="🔊 Speaker (Echo / Alexa)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/altoparlante.md">🔊 Speaker (Echo / Alexa)</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tv.gif" width="100%" alt="📺 TV"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">📺 TV</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tv-telecomando.gif" width="100%" alt="📺 TV + Samsung remote"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md">📺 TV + Samsung remote</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tv-epg.gif" width="100%" alt="📺 TV + TV guide (EPG)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md">📺 TV + TV guide (EPG)</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/macchina-caffe.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/macchina-caffe.gif" width="100%" alt="☕ Coffee machine"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/macchina-caffe.md">☕ Coffee machine</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/purificatore.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/purificatore.gif" width="100%" alt="🌀 Air purifier"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/purificatore.md">🌀 Air purifier</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/deumidificatore.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/deumidificatore.gif" width="100%" alt="💧 Dehumidifier"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/deumidificatore.md">💧 Dehumidifier</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stampante.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/stampante.gif" width="100%" alt="🖨️ Printer"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stampante.md">🖨️ Printer</a></b></sub></td>
    <td width="33%"></td>
    <td width="33%"></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/auto-parcheggiata.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/parcheggio.gif" width="100%" alt="🅿️ Parked car"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/auto-parcheggiata.md">🅿️ Parked car</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scuola-nuvola.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/scuola.gif" width="100%" alt="🎒 School register (Nuvola)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scuola-nuvola.md">🎒 School register (Nuvola)</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/github-sentinella.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/github.gif" width="100%" alt="🐙 GitHub sentinel: issues, PRs and discussions waiting"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/github-sentinella.md">🐙 GitHub sentinel: issues, PRs and discussions waiting</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/router.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/router.gif" width="100%" alt="🌐 Router / Gateway (any brand)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/router.md">🌐 Router / Gateway (any brand)</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/acqua.gif" width="100%" alt="💧 Water usage (one sensor: hour to year, flow, chart, leak alert)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md">💧 Water usage (one sensor: hour to year, flow, chart, leak alert)</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/robot-aspirapolvere.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/robot-aspirapolvere.gif" width="100%" alt="🤖 Robot vacuum"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/robot-aspirapolvere.md">🤖 Robot vacuum</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tende-da-sole.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tende-da-sole.gif" width="100%" alt="🪟 Sun awning"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tende-da-sole.md">🪟 Sun awning</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md#storico-anni-e-mesi-passati-dalla-1480-discussione-32"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/storico-acqua.gif" width="100%" alt="💧 Water history: past years and months"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md#storico-anni-e-mesi-passati-dalla-1480-discussione-32">💧 Water history: past years and months</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/pc-gaming.gif" width="100%" alt="🖥️ Gaming PC"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🖥️ Gaming PC</a></b></sub></td>
  </tr>
</table>

<sub>All previews are animated and show the cards switched on, with sample data.</sub>

**What's new?** See the [CHANGELOG](CHANGELOG.md) and the [releases](https://github.com/Simonz82/smart-home-cards/releases).

### Install
**With the Marketplace (recommended).** From Home Assistant 2026.11 HACS is the built-in **Marketplace** (before that, it is the HACS menu).
1. Press the **Open in Marketplace (HACS)** button above, or open **Settings > Marketplace** and search for **Smart Home Cards**.
2. Press **Download**. Updates then arrive by themselves.
3. Reload the browser page (Ctrl+F5).

**By hand.**
1. Download [`smart-home-cards.js`](smart-home-cards.js) and copy it to `/config/www/`.
2. Go to **Settings > Dashboards > (three dots) > Resources > Add resource**. URL `/local/smart-home-cards.js`, type **JavaScript module**.
3. Reload the browser page (Ctrl+F5).

Full step-by-step guide: [docs/installazione.md](https://github.com/Simonz82/smart-home-cards/blob/main/docs/installazione.md) (Italian).

### First card
Open a dashboard, press **Edit > Add card**, search for the card by name and fill in the fields. Or, in YAML:

```yaml
type: custom:shc-appliance-clone-card
name: Washing machine
artwork: washer
power_entity: sensor.washing_machine_power   # your own power sensor, in watts
threshold_run: 5                             # above this = "running"
```

Replace the entity with yours. Every card has a guide with all options, examples and ready-made packages.

### Guides, one per card
- [Appliances (washer, dryer, dishwasher, oven, TV, fridge and more)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md)
- [Home Energy](https://github.com/Simonz82/smart-home-cards/blob/main/docs/energia.md)
- [Air conditioner](https://github.com/Simonz82/smart-home-cards/blob/main/docs/clima.md) - optional max fan speed and room target separate from the split setpoint (1.43.0), vane sensor icon (1.44.0, blinds icon 1.45.0)
- [Heater](https://github.com/Simonz82/smart-home-cards/blob/main/docs/stufetta.md)
- [Fan](https://github.com/Simonz82/smart-home-cards/blob/main/docs/ventilatore.md)
- [Boiler and radiators](https://github.com/Simonz82/smart-home-cards/blob/main/docs/caldaia.md)
- [Water heater](https://github.com/Simonz82/smart-home-cards/blob/main/docs/scaldacqua.md)
- [FRITZ!Box](https://github.com/Simonz82/smart-home-cards/blob/main/docs/fritzbox.md)
- [Zigbee network](https://github.com/Simonz82/smart-home-cards/blob/main/docs/zigbee.md)
- [Home Assistant server](https://github.com/Simonz82/smart-home-cards/blob/main/docs/homeassistant-server.md)
- [Synology NAS](https://github.com/Simonz82/smart-home-cards/blob/main/docs/nas-synology.md)
- [Proxmox](https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md)
- [VM / CT buttons (Proxmox) and Docker button (Synology)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/vm-ct-docker.md)
- [Proxmox: several disks (one bar each on the front since 1.46.0), backup and load in the Statistics popup](https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md#-uno-o-più-dischi-backup-e-carico-popup-statistiche-dalla-1270)
- [UPS](https://github.com/Simonz82/smart-home-cards/blob/main/docs/ups.md)
- [Waste collection](https://github.com/Simonz82/smart-home-cards/blob/main/docs/differenziata.md)
- [Notification center](https://github.com/Simonz82/smart-home-cards/blob/main/docs/centro-notifiche.md)
- [Alexa (text, memo, web radio)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md)
- [Speaker (Echo / Alexa and other speakers)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/altoparlante.md)
- [Coffee machine (smart plug: states, capsule stock with low alert, maintenance)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/macchina-caffe.md)
- [Air purifier (fan: speed, modes, PM2.5, filter)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/purificatore.md)
- [Dehumidifier (humidity, target, mode, fan, full tank)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/deumidificatore.md)
- [Printer (IPP: status, ink / toner levels with colours, pages)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/stampante.md)
- [Router / Gateway, any brand (UniFi, FRITZ!Box, TP-Link, OpenWrt, GL.iNet...): finds the router and its entities by itself; system sensors (temperature, CPU, RAM, fan, VPN clients, ports), switches and a Speedtest pop-up](https://github.com/Simonz82/smart-home-cards/blob/main/docs/router.md)
- [Parked car, up to 3 cars per family, one card each (map, address, distance, "Take me to the car", automatic save on Bluetooth, Android Auto or CarPlay disconnect)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/auto-parcheggiata.md)
- [School register (Nuvola): grades, homework, lessons, events, absences, notes, messages and payments, photo, notifications, refresh frequency and school calendar](https://github.com/Simonz82/smart-home-cards/blob/main/docs/scuola-nuvola.md) — works with the Nuvola Registro integration by [@Gapman1980](https://github.com/Gapman1980) (not included here)
- [GitHub sentinel: switch, hours, list of issues, pull requests and discussions waiting, "Check now" button](https://github.com/Simonz82/smart-home-cards/blob/main/docs/github-sentinella.md) — includes the Python script that feeds it (`scripts/github_sentinella.py`, no token inside) and a guide on how to create your own GitHub token
- [Water usage, one sensor (hour, day, week, month, year, total, flow, daily chart, past years and months history, leak alert, night usage, cost) + pulse-meter package](https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md)
- [Robot vacuum (any vacuum.* entity: animated robot, battery, start / pause / stop / dock / find, suction power, area and time, brush and filter wear, map)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/robot-aspirapolvere.md)
- [Sun awning (any cover.* entity: animated awning or roller blind, open / stop / close, position and tilt sliders when supported, status, optional wind and sun readings)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/tende-da-sole.md)
- [Common options: `automation_entities` and `image_scale` on many cards](https://github.com/Simonz82/smart-home-cards/blob/main/docs/opzioni-comuni.md)

Example, coffee machine on a smart plug (states from the power draw, thresholds in W, capsule stock counted in Home Assistant by `packages/coffee_capsule.yaml`):

```yaml
type: custom:shc-coffee-card
entity: switch.coffee_machine
power_entity: sensor.coffee_machine_power
standby_w: 10
active_w: 300
ready_alert: true
capsules_entity: input_number.coffee_capsules      # remaining capsules (-1 per coffee)
capsules_threshold: input_number.coffee_alert_at   # alert once below this
capsules_pack: input_number.coffee_pack_size       # "I restocked" adds one pack
layout: classico   # photo on the left, "Today" on the right (default: centrato); also on shc-speaker-card
```

Also: [layouts](https://github.com/Simonz82/smart-home-cards/blob/main/docs/layout.md), [charts](https://github.com/Simonz82/smart-home-cards/blob/main/docs/grafici.md), [custom notifications: push, Telegram and Alexa, you choose the channel](https://github.com/Simonz82/smart-home-cards/blob/main/docs/notifiche-personalizzate.md), [TV guide and remote](https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md).

### Languages
All cards and their editors follow the language of Home Assistant: **Italian, English, Dutch** (thanks to @hartliefHA). Any other language shows English. Nothing to configure. Want to add a language? See [docs/lingue.md](https://github.com/Simonz82/smart-home-cards/blob/main/docs/lingue.md).

### FAQ and common problems
- **The card shows "Custom element doesn't exist".** The resource is missing. Add `/local/smart-home-cards.js` (manual) or check that the download finished (Marketplace). Then reload.
- **I installed or updated it but nothing changes.** Clear the browser cache or press **Ctrl+F5**. On the phone app: Settings > Companion app > Troubleshooting > Reset frontend cache.
- **Product photos (router, NAS, UPS) are empty.** Copy the [`foto-pkg/`](foto-pkg) folder to `/config/www/foto-pkg/` (see the install guide).
- **The card is empty or shows dashes.** Check that the entities you wrote exist and have a value.
- **Settings pop-up says "No settings configured".** Normal: add `settings_sections` from the card guide.

### Support
- Found a bug or want a feature? Open an [Issue](https://github.com/Simonz82/smart-home-cards/issues/new/choose).
- Questions or ideas? Use the [Discussions](https://github.com/Simonz82/smart-home-cards/discussions).
- Pull requests are welcome.

### License
[MIT](LICENSE): free to use, change and share. The console photos keep their own licenses (some CC BY-SA / CC BY): see [CREDITS.md](CREDITS.md).

The radio station logos in [`radio-logos/`](radio-logos) belong to their respective owners and are used only to identify the stations; removal on request (open an Issue).

---

<a id="italiano"></a>
## 🇮🇹 Italiano

### Che cos'è?
Card Lovelace belle e complete per Home Assistant. Un solo file JavaScript, 20 card, editor visuale integrato (niente YAML obbligatorio), popup Impostazioni e Statistiche su ogni card. Funziona su PC e cellulare.

Tocca una card per aprire la sua guida.

<table width="100%">
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/lavatrice.gif" width="100%" alt="🧺 Lavatrice"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🧺 Lavatrice</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/asciugatrice.gif" width="100%" alt="🧺 Asciugatrice"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🧺 Asciugatrice</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/lavastoviglie.gif" width="100%" alt="🍽️ Lavastoviglie"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🍽️ Lavastoviglie</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/forno.gif" width="100%" alt="🍗 Forno"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">🍗 Forno</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/frigo.gif" width="100%" alt="🧊 Frigo"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md">🧊 Frigo</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/friggitrice.gif" width="100%" alt="🍟 Friggitrice ad aria"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">🍟 Friggitrice ad aria</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/microonde.gif" width="100%" alt="📡 Microonde"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">📡 Microonde</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/piastra.gif" width="100%" alt="🥩 Piastra"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">🥩 Piastra</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/induzione.gif" width="100%" alt="🍳 Piano a induzione"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-friggitrice-microonde-piastra-e-piano-a-induzione">🍳 Piano a induzione</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/pellet.gif" width="100%" alt="🔥 Stufa a pellet"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🔥 Stufa a pellet</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/stampante3d.gif" width="100%" alt="🖨️ Stampante 3D"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🖨️ Stampante 3D</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/batteria.gif" width="100%" alt="🔋 Batteria"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🔋 Batteria</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/contatore-acqua.gif" width="100%" alt="💧 Contatore acqua"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">💧 Contatore acqua</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/piscina.gif" width="100%" alt="🏊 Pompa piscina"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🏊 Pompa piscina</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tapparella.gif" width="100%" alt="🪟 Tapparella"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🪟 Tapparella</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/albero-natale.gif" width="100%" alt="🎄 Albero di Natale"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🎄 Albero di Natale</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/console.gif" width="100%" alt="🎮 Console"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🎮 Console</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tablet.gif" width="100%" alt="📱 Tablet a muro"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/frigo-tablet.md">📱 Tablet a muro</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/energia.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/energia.gif" width="100%" alt="⚡ Energia Casa"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/energia.md">⚡ Energia Casa</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/clima.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/clima.gif" width="100%" alt="❄️ Climatizzatore"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/clima.md">❄️ Climatizzatore</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stufetta.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/stufetta.gif" width="100%" alt="🔥 Stufetta"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stufetta.md">🔥 Stufetta</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ventilatore.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/ventilatore.gif" width="100%" alt="🌀 Ventilatore"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ventilatore.md">🌀 Ventilatore</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/caldaia.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/caldaia.gif" width="100%" alt="🔥 Caldaia e caloriferi"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/caldaia.md">🔥 Caldaia e caloriferi</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scaldacqua.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/scaldacqua.gif" width="100%" alt="🚿 Scaldacqua"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scaldacqua.md">🚿 Scaldacqua</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/fritzbox.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/fritz.gif" width="100%" alt="📶 FritzBox"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/fritzbox.md">📶 FritzBox</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/zigbee.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/zigbee.gif" width="100%" alt="📡 Rete Zigbee"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/zigbee.md">📡 Rete Zigbee</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/homeassistant-server.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/server.gif" width="100%" alt="🖥️ Server Home Assistant"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/homeassistant-server.md">🖥️ Server Home Assistant</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/nas-synology.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/nas.gif" width="100%" alt="💾 NAS Synology"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/nas-synology.md">💾 NAS Synology</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/proxmox.gif" width="100%" alt="🖧 Proxmox"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md">🖧 Proxmox</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ups.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/ups.gif" width="100%" alt="🔋 UPS"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/ups.md">🔋 UPS</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/differenziata.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/differenziata.gif" width="100%" alt="♻️ Raccolta differenziata"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/differenziata.md">♻️ Raccolta differenziata</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/centro-notifiche.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/notifiche.gif" width="100%" alt="🔔 Centro notifiche"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/centro-notifiche.md">🔔 Centro notifiche</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/alexa-testo.gif" width="100%" alt="🔊 Alexa annuncio testo"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md">🔊 Alexa annuncio testo</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/alexa-memo.gif" width="100%" alt="🔊 Alexa memo"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md">🔊 Alexa memo</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/alexa-webradio.gif" width="100%" alt="📻 Alexa WebRadio"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md">📻 Alexa WebRadio</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/altoparlante.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/altoparlante.gif" width="100%" alt="🔊 Altoparlante (Echo / Alexa)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/altoparlante.md">🔊 Altoparlante (Echo / Alexa)</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tv.gif" width="100%" alt="📺 TV"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md">📺 TV</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tv-telecomando.gif" width="100%" alt="📺 TV + telecomando Samsung"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md">📺 TV + telecomando Samsung</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tv-epg.gif" width="100%" alt="📺 TV + guida TV (EPG)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md">📺 TV + guida TV (EPG)</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/macchina-caffe.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/macchina-caffe.gif" width="100%" alt="☕ Macchina del caffè"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/macchina-caffe.md">☕ Macchina del caffè</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/purificatore.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/purificatore.gif" width="100%" alt="🌀 Purificatore d'aria"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/purificatore.md">🌀 Purificatore d'aria</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/deumidificatore.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/deumidificatore.gif" width="100%" alt="💧 Deumidificatore"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/deumidificatore.md">💧 Deumidificatore</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stampante.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/stampante.gif" width="100%" alt="🖨️ Stampante"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/stampante.md">🖨️ Stampante</a></b></sub></td>
    <td width="33%"></td>
    <td width="33%"></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/auto-parcheggiata.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/parcheggio.gif" width="100%" alt="🅿️ Auto parcheggiata"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/auto-parcheggiata.md">🅿️ Auto parcheggiata</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scuola-nuvola.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/scuola.gif" width="100%" alt="🎒 Registro scuola (Nuvola)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/scuola-nuvola.md">🎒 Registro scuola (Nuvola)</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/github-sentinella.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/github.gif" width="100%" alt="🐙 Sentinella GitHub: issue, PR e discussioni in attesa"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/github-sentinella.md">🐙 Sentinella GitHub: issue, PR e discussioni in attesa</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/router.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/router.gif" width="100%" alt="🌐 Router / Gateway (qualsiasi marca)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/router.md">🌐 Router / Gateway (qualsiasi marca)</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/acqua.gif" width="100%" alt="💧 Consumi acqua (un solo sensore: da ora ad anno, portata, grafico, avviso perdita)"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md">💧 Consumi acqua (un solo sensore: da ora ad anno, portata, grafico, avviso perdita)</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/robot-aspirapolvere.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/robot-aspirapolvere.gif" width="100%" alt="🤖 Robot aspirapolvere"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/robot-aspirapolvere.md">🤖 Robot aspirapolvere</a></b></sub></td>
  </tr>
  <tr>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tende-da-sole.md"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/tende-da-sole.gif" width="100%" alt="🪟 Tende da sole"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/tende-da-sole.md">🪟 Tende da sole</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md#storico-anni-e-mesi-passati-dalla-1480-discussione-32"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/storico-acqua.gif" width="100%" alt="💧 Storico acqua: anni e mesi passati"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md#storico-anni-e-mesi-passati-dalla-1480-discussione-32">💧 Storico acqua: anni e mesi passati</a></b></sub></td>
    <td align="center" valign="top" width="33%"><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200"><img src="https://raw.githubusercontent.com/Simonz82/smart-home-cards/main/docs/screenshot/galleria/pc-gaming.gif" width="100%" alt="🖥️ PC gaming"></a><br><sub><b><a href="https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md#-nuovi-disegni-animati-1200">🖥️ PC gaming</a></b></sub></td>
  </tr>
</table>

<sub>Tutte le anteprime sono animate e mostrano le card accese, con dati di esempio.</sub>

**Cosa c'è di nuovo?** Guarda il [CHANGELOG](CHANGELOG.md) e le [release](https://github.com/Simonz82/smart-home-cards/releases).

### Installazione
**Con il Marketplace (consigliato).** Da Home Assistant 2026.11 HACS è il **Marketplace** integrato (prima era il menu HACS).
1. Premi il pulsante **Open in Marketplace (HACS)** qui sopra, oppure apri **Impostazioni > Marketplace** e cerca **Smart Home Cards**.
2. Premi **Scarica**. Gli aggiornamenti arrivano da soli.
3. Ricarica la pagina del browser (Ctrl+F5).

**A mano.**
1. Scarica [`smart-home-cards.js`](smart-home-cards.js) e copialo in `/config/www/`.
2. Vai in **Impostazioni > Dashboard > (tre puntini) > Risorse > Aggiungi risorsa**. URL `/local/smart-home-cards.js`, tipo **Modulo JavaScript**.
3. Ricarica la pagina del browser (Ctrl+F5).

Guida completa passo passo: [docs/installazione.md](https://github.com/Simonz82/smart-home-cards/blob/main/docs/installazione.md).

### La prima card
Apri una dashboard, premi **Modifica > Aggiungi card**, cerca la card per nome e compila i campi. Oppure, in YAML:

```yaml
type: custom:shc-appliance-clone-card
name: Lavatrice
artwork: washer
power_entity: sensor.lavatrice_potenza   # il tuo sensore di potenza, in watt
threshold_run: 5                         # sopra questi watt = "in funzione"
```

Sostituisci l'entità con la tua. Ogni card ha una guida con tutte le opzioni, esempi e package pronti.

### Le guide, una per card
- [Elettrodomestici (lavatrice, asciugatrice, lavastoviglie, forno, TV, frigo e altri)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/elettrodomestici.md)
- [Energia Casa](https://github.com/Simonz82/smart-home-cards/blob/main/docs/energia.md)
- [Climatizzatore](https://github.com/Simonz82/smart-home-cards/blob/main/docs/clima.md) - facoltativi: velocità massima ventola e obiettivo stanza separato dal setpoint dello split (1.43.0), icona sensore alette (1.44.0, icona veneziana 1.45.0)
- [Stufetta](https://github.com/Simonz82/smart-home-cards/blob/main/docs/stufetta.md)
- [Ventilatore](https://github.com/Simonz82/smart-home-cards/blob/main/docs/ventilatore.md)
- [Caldaia e caloriferi](https://github.com/Simonz82/smart-home-cards/blob/main/docs/caldaia.md)
- [Scaldacqua](https://github.com/Simonz82/smart-home-cards/blob/main/docs/scaldacqua.md)
- [FritzBox](https://github.com/Simonz82/smart-home-cards/blob/main/docs/fritzbox.md)
- [Rete Zigbee](https://github.com/Simonz82/smart-home-cards/blob/main/docs/zigbee.md)
- [Server Home Assistant](https://github.com/Simonz82/smart-home-cards/blob/main/docs/homeassistant-server.md)
- [NAS Synology](https://github.com/Simonz82/smart-home-cards/blob/main/docs/nas-synology.md)
- [Proxmox](https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md)
- [Pulsanti VM/CT (Proxmox) e Docker (Synology)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/vm-ct-docker.md)
- [Proxmox: più dischi (una barra ciascuno sul fronte dalla 1.46.0), backup e carico nel popup Statistiche](https://github.com/Simonz82/smart-home-cards/blob/main/docs/proxmox.md#-uno-o-più-dischi-backup-e-carico-popup-statistiche-dalla-1270)
- [UPS](https://github.com/Simonz82/smart-home-cards/blob/main/docs/ups.md)
- [Raccolta differenziata](https://github.com/Simonz82/smart-home-cards/blob/main/docs/differenziata.md)
- [Centro notifiche](https://github.com/Simonz82/smart-home-cards/blob/main/docs/centro-notifiche.md)
- [Alexa (testo, memo, webradio)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/alexa.md)
- [Altoparlante (Echo / Alexa e altri altoparlanti)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/altoparlante.md)
- [Macchina del caffè (presa smart: stati, scorta capsule con avviso, manutenzione)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/macchina-caffe.md)
- [Purificatore d'aria (fan: velocità, modalità, PM2.5, filtro)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/purificatore.md)
- [Deumidificatore (umidità, obiettivo, modalità, ventola, serbatoio pieno)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/deumidificatore.md)
- [Stampante (IPP: stato, livelli inchiostro / toner con i colori, pagine)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/stampante.md)
- [Router / Gateway, qualsiasi marca (UniFi, FRITZ!Box, TP-Link, OpenWrt, GL.iNet...): trova da sola il router e le sue entità; sensori di sistema (temperatura, CPU, RAM, ventola, client VPN, porte), interruttori e pop-up Speedtest](https://github.com/Simonz82/smart-home-cards/blob/main/docs/router.md)
- [Auto parcheggiata, fino a 3 auto per famiglia, una card per auto (mappa, indirizzo, distanza, "Portami all'auto", salvataggio automatico allo scollegamento di Bluetooth, Android Auto o CarPlay)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/auto-parcheggiata.md)
- [Registro scuola (Nuvola): voti, compiti, lezioni, eventi, assenze, note, comunicazioni e pagamenti, foto, notifiche, frequenza di aggiornamento e calendario scolastico](https://github.com/Simonz82/smart-home-cards/blob/main/docs/scuola-nuvola.md) — funziona con l'integrazione Nuvola Registro di [@Gapman1980](https://github.com/Gapman1980) (non inclusa)
- [Sentinella GitHub: interruttore, orari, elenco di issue, pull request e discussioni in attesa, tasto "Controlla ora"](https://github.com/Simonz82/smart-home-cards/blob/main/docs/github-sentinella.md) — include lo script Python che la alimenta (`scripts/github_sentinella.py`, nessun token dentro) e la guida per creare il tuo token GitHub
- [Consumi acqua, un solo sensore (ora, giorno, settimana, mese, anno, totale, portata, grafico, storico di anni e mesi passati, avviso perdita, notte con limite litri, costo) + package per contatore a impulsi](https://github.com/Simonz82/smart-home-cards/blob/main/docs/acqua.md)
- [Robot aspirapolvere (qualsiasi entità vacuum.*: robot animato, batteria, avvia / pausa / stop / base / trova, potenza di aspirazione, area e durata, usura spazzole e filtro, mappa)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/robot-aspirapolvere.md)
- [Tende da sole (qualsiasi entità cover.*: tenda o tapparella animata, apri / stop / chiudi, cursori di posizione e inclinazione se supportati, stato, vento e sole facoltativi)](https://github.com/Simonz82/smart-home-cards/blob/main/docs/tende-da-sole.md)
- [Opzioni comuni: `automation_entities` e `image_scale` su molte card](https://github.com/Simonz82/smart-home-cards/blob/main/docs/opzioni-comuni.md)

Esempio, macchina del caffè su presa smart (stati dalla potenza, soglie in W, scorta capsule contata in Home Assistant da `packages/coffee_capsule.yaml`):

```yaml
type: custom:shc-coffee-card
entity: switch.macchina_caffe
power_entity: sensor.macchina_caffe_potenza
standby_w: 10
active_w: 300
ready_alert: true
capsules_entity: input_number.macchina_caffe_capsule      # capsule rimanenti (-1 a ogni caffè)
capsules_threshold: input_number.macchina_caffe_soglia    # avviso sotto questa soglia
capsules_pack: input_number.macchina_caffe_confezione     # "Ho ricaricato" somma una confezione
layout: classico   # foto a sinistra, "Oggi" a destra (predefinito: centrato); vale anche per shc-speaker-card
```

Anche: [layout](https://github.com/Simonz82/smart-home-cards/blob/main/docs/layout.md), [grafici](https://github.com/Simonz82/smart-home-cards/blob/main/docs/grafici.md), [notifiche personalizzate: push, Telegram e Alexa, scegli tu il canale](https://github.com/Simonz82/smart-home-cards/blob/main/docs/notifiche-personalizzate.md), [guida TV e telecomando](https://github.com/Simonz82/smart-home-cards/blob/main/docs/tv.md).

### Lingue
Tutte le card e i loro editor seguono la lingua di Home Assistant: **italiano, inglese, olandese** (grazie a @hartliefHA). Con altre lingue si vede l'inglese. Non c'è niente da impostare. Vuoi aggiungere una lingua? Vedi [docs/lingue.md](https://github.com/Simonz82/smart-home-cards/blob/main/docs/lingue.md).

### Domande frequenti e problemi comuni
- **La card dice "Custom element doesn't exist".** Manca la risorsa. Aggiungi `/local/smart-home-cards.js` (a mano) oppure controlla che il download sia finito (Marketplace). Poi ricarica.
- **Ho installato o aggiornato ma non cambia niente.** Svuota la cache del browser o premi **Ctrl+F5**. Nell'app del telefono: Impostazioni > App Companion > Risoluzione problemi > Reimposta cache del frontend.
- **Le foto prodotto (router, NAS, UPS) sono vuote.** Copia la cartella [`foto-pkg/`](foto-pkg) in `/config/www/foto-pkg/` (vedi la guida di installazione).
- **La card è vuota o mostra dei trattini.** Controlla che le entità scritte esistano e abbiano un valore.
- **Il popup Impostazioni dice "Nessuna impostazione configurata".** È normale: aggiungi `settings_sections` dalla guida della card.

### Supporto
- Hai trovato un errore o vuoi una funzione? Apri una [Issue](https://github.com/Simonz82/smart-home-cards/issues/new/choose).
- Domande o idee? Usa le [Discussioni](https://github.com/Simonz82/smart-home-cards/discussions).
- Le Pull Request sono benvenute.

### Licenza
[MIT](LICENSE): usale, modificale, condividile liberamente. Se vuoi, cita la fonte. Le foto delle console restano sotto la loro licenza (alcune CC BY-SA / CC BY): vedi [CREDITS.md](CREDITS.md).

I loghi delle radio in [`radio-logos/`](radio-logos) appartengono ai rispettivi proprietari e sono usati solo per identificare le stazioni; su richiesta vengono rimossi (apri una Issue).

---

## ☕ Support the project / Vuoi darmi una mano?

*EN: this project is completely free and not meant to make money. If you want to help with costs and time, here is how.*

Il contenuto di questa pagina è completamente gratuito e lo scopo non è certamente fare soldi. Se vuoi darmi una mano per le spese e il tempo perso, ecco alcuni modi:

| | |
|---|---|
| [![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/C0C713VTGJ) | Offrimi un caffè su Ko-fi |
| [![PayPal](https://github.com/Simonz82/shared-assets/blob/main/paypal.svg)](https://www.paypal.com/paypalme/simongmail) | Una donazione libera su PayPal |
| [![Amazon](https://github.com/Simonz82/shared-assets/blob/main/Amazon_logo.png)](https://amzn.to/3XWWTgz) | Fai i tuoi acquisti Amazon partendo da questo link |

**Canali Telegram:**

| | |
|---|---|
| [![Home_Assistant_News](https://github.com/Simonz82/shared-assets/blob/main/home_assistant_news.jpg)](https://t.me/Home_Assistant_News) | Notizie dedicate a Home Assistant |
| [![Offerte Domotica](https://github.com/Simonz82/shared-assets/blob/main/offerte_domotica.jpg)](https://t.me/offerte_domotica_ita) | Offerte sui prodotti di domotica |
