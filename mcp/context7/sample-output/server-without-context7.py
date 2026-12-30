from mcp.server.fastmcp import FastMCP

mcp = FastMCP("length-converter", host="0.0.0.0", port=8977)

_TO_METERS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "in": 0.0254,
}


@mcp.tool()
def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a length between mm, cm, m, and in."""
    source = from_unit.strip().lower()
    target = to_unit.strip().lower()

    if source not in _TO_METERS:
        raise ValueError(f"Unsupported from_unit {from_unit!r}; use mm, cm, m, or in.")
    if target not in _TO_METERS:
        raise ValueError(f"Unsupported to_unit {to_unit!r}; use mm, cm, m, or in.")

    return value * _TO_METERS[source] / _TO_METERS[target]


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
