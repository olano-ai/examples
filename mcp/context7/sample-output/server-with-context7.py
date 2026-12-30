from decimal import Decimal, InvalidOperation

from mcp.server import MCPServer


server = MCPServer("length-converter")

_TO_METERS = {
    "mm": Decimal("0.001"),
    "cm": Decimal("0.01"),
    "m": Decimal("1"),
    "in": Decimal("0.0254"),
}


@server.tool()
def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a length between millimeters, centimeters, meters, and inches."""
    source = from_unit.strip().lower()
    target = to_unit.strip().lower()

    if source not in _TO_METERS:
        raise ValueError(f"Unsupported from_unit {from_unit!r}; use mm, cm, m, or in.")
    if target not in _TO_METERS:
        raise ValueError(f"Unsupported to_unit {to_unit!r}; use mm, cm, m, or in.")

    try:
        amount = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("value must be a finite number.") from exc

    if not amount.is_finite():
        raise ValueError("value must be a finite number.")

    converted = amount * _TO_METERS[source] / _TO_METERS[target]
    return float(converted)


if __name__ == "__main__":
    server.run(transport="streamable-http", host="0.0.0.0", port=8977)
