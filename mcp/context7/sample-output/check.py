"""Call convert_length on a running server.py: 12 inches in centimetres."""

import asyncio

from mcp import Client


async def main() -> None:
    async with Client("http://127.0.0.1:8977/mcp") as client:
        result = await client.call_tool(
            "convert_length", {"value": 12, "from_unit": "in", "to_unit": "cm"}
        )
        print(result.content[0].text)


asyncio.run(main())
