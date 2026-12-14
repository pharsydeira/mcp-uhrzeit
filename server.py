"""Ein einfacher MCP-Server, der die aktuelle Uhrzeit in einer Zeitzone liefert."""

from datetime import datetime
from typing import Annotated
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

WOCHENTAGE = [
    "Montag", "Dienstag", "Mittwoch", "Donnerstag",
    "Freitag", "Samstag", "Sonntag",
]

mcp = MCPServer("uhrzeit")


@mcp.tool()
def aktuelle_uhrzeit(
    zeitzone: Annotated[
        str,
        Field(
            description=(
                "IANA-Zeitzone des gesuchten Ortes, z. B. 'Asia/Tokyo' oder "
                "'America/New_York'. Hat eine Stadt keine eigene Zeitzone, die "
                "zuständige angeben (München -> 'Europe/Berlin'). "
                "Ohne Ortsangabe weglassen."
            )
        ),
    ] = "Europe/Berlin",
) -> str:
    """Gibt das aktuelle Datum und die Uhrzeit in einer Zeitzone zurück (Standard: Deutschland)."""
    try:
        # ZoneInfo berücksichtigt Sommer- und Winterzeit automatisch.
        zone = ZoneInfo(zeitzone)
    except (ZoneInfoNotFoundError, ValueError, OSError):
        # Die Meldung geht an Claude, das den Aufruf damit korrigieren kann.
        raise ToolError(
            f"Unbekannte Zeitzone: {zeitzone!r}. "
            "Erwartet wird ein IANA-Name wie 'Europe/Berlin' oder 'Asia/Tokyo'."
        ) from None

    jetzt = datetime.now(zone)
    # %Z ergibt das Kürzel der Zeitzone, z. B. CET (Winter) oder CEST (Sommer).
    return (
        f"{WOCHENTAGE[jetzt.weekday()]}, {jetzt:%d.%m.%Y, %H:%M:%S} Uhr "
        f"({jetzt:%Z}, {zeitzone})"
    )


if __name__ == "__main__":
    # Wichtig: Bei stdio läuft das Protokoll über die Standardausgabe,
    # deshalb hier im Server kein print() verwenden.
    mcp.run()
