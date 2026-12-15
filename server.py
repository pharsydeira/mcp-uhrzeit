"""A simple MCP server that returns the current time in a given time zone."""

from datetime import datetime
from typing import Annotated
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

WOCHENTAGE = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
]

mcp = MCPServer("uhrzeit")


@mcp.tool()
def aktuelle_uhrzeit(
    zeitzone: Annotated[
        str,
        Field(
            description=(
                "IANA time zone of the requested place, e.g. 'Asia/Tokyo' or "
                "'America/New_York'. If a city has no time zone of its own, pass the "
                "one that applies to it (Munich -> 'Europe/Berlin'). "
                "Omit if no place is given."
            )
        ),
    ] = "Europe/Berlin",
) -> str:
    """Returns the current date and time in a time zone (default: Germany)."""
    try:
        # ZoneInfo handles daylight saving time automatically.
        zone = ZoneInfo(zeitzone)
    except (ZoneInfoNotFoundError, ValueError, OSError):
        # The message goes to Claude, which can use it to correct the call.
        raise ToolError(
            f"Unknown time zone: {zeitzone!r}. "
            "Expected an IANA name like 'Europe/Berlin' or 'Asia/Tokyo'."
        ) from None

    jetzt = datetime.now(zone)
    # %Z yields the time zone abbreviation, e.g. CET (winter) or CEST (summer).
    return (
        f"{WOCHENTAGE[jetzt.weekday()]}, {jetzt:%Y-%m-%d, %H:%M:%S} "
        f"({jetzt:%Z}, {zeitzone})"
    )


if __name__ == "__main__":
    # Important: with stdio the protocol runs over standard output,
    # so do not use print() in this server.
    mcp.run()
