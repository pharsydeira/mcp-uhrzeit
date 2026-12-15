[English](README.md) | Deutsch

# mcp-uhrzeit

Ein kleiner [MCP](https://modelcontextprotocol.io)-Server, der KI-Assistenten wie Claude die **aktuelle Uhrzeit** in einer beliebigen Zeitzone liefert.

Sprachmodelle kennen die aktuelle Uhrzeit nicht von sich aus. Mit diesem Server können sie sie zuverlässig abfragen, mit korrekter Sommer- und Winterzeit.

## Funktionsumfang

Der Server stellt ein Tool bereit:

| Tool | Parameter | Beschreibung |
|------|-----------|--------------|
| `aktuelle_uhrzeit` | `zeitzone` (optional, Standard: `Europe/Berlin`) | Gibt Wochentag, Datum und Uhrzeit in der angegebenen [IANA-Zeitzone](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) zurück. |

Beispielausgabe:

```
Dienstag, 15.12.2026, 14:32:07 Uhr (CET, Europe/Berlin)
```

Bei einer unbekannten Zeitzone (z. B. `Mars/Olympus`) gibt das Tool eine verständliche Fehlermeldung zurück, damit der Assistent den Aufruf korrigieren kann.

## Voraussetzungen

- Python 3.10 oder neuer
- Ein MCP-fähiger Client, z. B. [Claude Code](https://claude.com/claude-code) oder Claude Desktop

## Installation

```bash
git clone https://github.com/pharsydeira/mcp-uhrzeit.git
cd mcp-uhrzeit
python -m venv .venv
```

Virtuelle Umgebung aktivieren:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Abhängigkeiten installieren:

```bash
pip install -r requirements.txt
```

Das Paket `tzdata` liefert die Zeitzonendaten mit. Das ist vor allem unter Windows nötig, wo das System keine IANA-Zeitzonendatenbank mitbringt.

## Einbinden in Claude Code

Im Projektordner ausführen und dabei den Pfad zum Python der virtuellen Umgebung angeben:

```bash
# Windows
claude mcp add uhrzeit -- C:\pfad\zu\mcp-uhrzeit\.venv\Scripts\python.exe C:\pfad\zu\mcp-uhrzeit\server.py

# macOS / Linux
claude mcp add uhrzeit -- /pfad/zu/mcp-uhrzeit/.venv/bin/python /pfad/zu/mcp-uhrzeit/server.py
```

Mit `claude mcp list` kannst du prüfen, ob der Server verbunden ist.

## Einbinden in Claude Desktop

In der Datei `claude_desktop_config.json` (unter *Einstellungen → Entwickler → Konfiguration bearbeiten*) ergänzen:

```json
{
  "mcpServers": {
    "uhrzeit": {
      "command": "C:\\pfad\\zu\\mcp-uhrzeit\\.venv\\Scripts\\python.exe",
      "args": ["C:\\pfad\\zu\\mcp-uhrzeit\\server.py"]
    }
  }
}
```

Unter macOS/Linux entsprechend `.venv/bin/python` verwenden. Danach Claude Desktop neu starten.

## Benutzung

Frag den Assistenten einfach in natürlicher Sprache, zum Beispiel:

- „Wie spät ist es gerade?“
- „Wie viel Uhr ist es jetzt in Tokio?“
- „Welcher Wochentag ist heute in New York?“

Der Assistent wählt die passende Zeitzone selbst (Tokio → `Asia/Tokyo`) und ruft das Tool auf.

## Hinweise für Entwickler

Der Server kommuniziert über **stdio**, das Protokoll läuft also über die Standardausgabe. Deshalb darf im Servercode kein `print()` verwendet werden, weil das die Kommunikation stören würde. Zum Debuggen in `stderr` schreiben oder das `logging`-Modul verwenden.

Zum Ausprobieren ohne Client eignet sich der [MCP Inspector](https://github.com/modelcontextprotocol/inspector):

```bash
npx @modelcontextprotocol/inspector .venv/bin/python server.py
```

## Lizenz

Dieses Projekt steht unter der [MIT-Lizenz](LICENSE).
