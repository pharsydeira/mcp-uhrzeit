English | [Deutsch](README.de.md)

# mcp-uhrzeit

A small [MCP](https://modelcontextprotocol.io) server that gives AI assistants like Claude the **current time** in any time zone ("Uhrzeit" is German for "time of day").

Language models don't know the current time on their own. With this server they can look it up reliably, including daylight saving time.

## Features

The server provides one tool:

| Tool | Parameter | Description |
|------|-----------|-------------|
| `aktuelle_uhrzeit` (current time) | `zeitzone` (time zone; optional, default: `Europe/Berlin`) | Returns weekday, date and time in the given [IANA time zone](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). |

Example output (the server answers in German; this reads "Tuesday, 15 Dec 2026, 14:32:07"):

```
Dienstag, 15.12.2026, 14:32:07 Uhr (CET, Europe/Berlin)
```

For an unknown time zone (e.g. `Mars/Olympus`) the tool returns a clear error message (in German), so the assistant can correct the call.

## Requirements

- Python 3.10 or newer
- An MCP-capable client, e.g. [Claude Code](https://claude.com/claude-code) or Claude Desktop

## Installation

```bash
git clone https://github.com/pharsydeira/mcp-uhrzeit.git
cd mcp-uhrzeit
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

The `tzdata` package ships the time zone data. This is needed especially on Windows, where the system has no IANA time zone database.

## Adding it to Claude Code

Run this in the project folder, using the path to the virtual environment's Python:

```bash
# Windows
claude mcp add uhrzeit -- C:\path\to\mcp-uhrzeit\.venv\Scripts\python.exe C:\path\to\mcp-uhrzeit\server.py

# macOS / Linux
claude mcp add uhrzeit -- /path/to/mcp-uhrzeit/.venv/bin/python /path/to/mcp-uhrzeit/server.py
```

Run `claude mcp list` to check that the server is connected.

## Adding it to Claude Desktop

Add the following to `claude_desktop_config.json` (under *Settings → Developer → Edit Config*):

```json
{
  "mcpServers": {
    "uhrzeit": {
      "command": "C:\\path\\to\\mcp-uhrzeit\\.venv\\Scripts\\python.exe",
      "args": ["C:\\path\\to\\mcp-uhrzeit\\server.py"]
    }
  }
}
```

On macOS/Linux, use `.venv/bin/python` instead. Then restart Claude Desktop.

## Usage

Just ask the assistant in natural language, for example:

- "What time is it?"
- "What time is it in Tokyo right now?"
- "What day of the week is it in New York?"

The assistant picks the right time zone itself (Tokyo → `Asia/Tokyo`) and calls the tool.

## Notes for developers

The server communicates over **stdio**, so the protocol runs over standard output. Don't use `print()` in the server code, as it would break the communication. For debugging, write to `stderr` or use the `logging` module.

To try it without a client, use the [MCP Inspector](https://github.com/modelcontextprotocol/inspector):

```bash
npx @modelcontextprotocol/inspector .venv/bin/python server.py
```

## License

This project is licensed under the [MIT License](LICENSE).
