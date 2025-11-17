# HomeAssistant Translation Example

Eine einfache Custom Integration für Home Assistant zur Untersuchung von Translation-Optionen.

## Übersicht

Diese Integration demonstriert, wie Übersetzungen (Translations) in Home Assistant Custom Integrations funktionieren. Sie enthält:

- **Number Sensor** - Ein Dummy-Number-Sensor
- **Sensor** - Ein Dummy-Sensor
- **Climate** - Ein Dummy-Climate-Gerät

Alle Entitäten und Geräte werden in Deutsch und Englisch übersetzt.

## Installation

1. Kopiere den `guido_test` Ordner in dein `custom_components` Verzeichnis:
   ```
   custom_components/guido_test/
   ```

2. Starte Home Assistant neu

3. Gehe zu **Einstellungen** → **Geräte & Dienste** → **Integration hinzufügen**

4. Suche nach **"Guido Test"** und füge die Integration hinzu

## Übersetzungen

Die Integration unterstützt folgende Sprachen:
- **Deutsch (de)** - `translations/de.json`
- **Englisch (en)** - `translations/en.json`
- **Fallback (strings)** - `translations/strings.json`

### Übersetzungsstruktur

Die Übersetzungsdateien folgen der Home Assistant Struktur:

```json
{
  "entity": {
    "sensor": {
      "test_sensor": {
        "name": "Test Sensor"
      }
    }
  },
  "device": {
    "guido_test_device": {
      "name": "Guido Test Device"
    }
  }
}
```

## Features

- ✅ Vollständige Übersetzungsunterstützung für Entitäten und Geräte
- ✅ Fallback-Mechanismus bei fehlenden Übersetzungen
- ✅ Logging zur Debugging von Translation-Problemen
- ✅ Drei verschiedene Plattformen (Number, Sensor, Climate)

## Debugging

Die Integration loggt detaillierte Informationen über Translation-Keys und die aktuelle Systemsprache. Um diese Logs zu sehen:

1. Füge in `configuration.yaml` hinzu:
   ```yaml
   logger:
     logs:
       custom_components.guido_test: info
   ```

2. Starte Home Assistant neu

3. Die Logs erscheinen in `home-assistant.log` oder in der UI unter **Einstellungen** → **System** → **Protokolle**

## Struktur

```
custom_components/guido_test/
├── __init__.py
├── manifest.json
├── config_flow.py
├── const.py
├── number.py
├── sensor.py
├── climate.py
└── translations/
    ├── de.json
    ├── en.json
    └── strings.json
```

## Lizenz

Dieses Projekt dient als Beispiel und Lernressource für Home Assistant Custom Integrations.

