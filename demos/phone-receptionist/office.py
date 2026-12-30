"""Send one question to an Olano agent over Olano's MCP endpoint.

Used by receptionist.py on every question, and from a terminal to check the
Olano side before a phone is involved:

    python office.py "When are you open on Saturday?"
"""

import asyncio
import os
import sys

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

OLANO_MCP_URL = os.getenv("OLANO_MCP_URL", "http://127.0.0.1:8765/api/mcp")
OLANO_TOOL = os.getenv("OLANO_TOOL", "ask_harbour")


async def ask(message: str, thread_id: str) -> str:
    """Return the agent's reply. The same thread_id continues one conversation."""
    headers = {"Authorization": f"Bearer {os.environ['OLANO_TOKEN']}"}
    async with httpx2.AsyncClient(headers=headers, timeout=60) as http:
        async with Client(streamable_http_client(OLANO_MCP_URL, http_client=http)) as olano:
            result = await olano.call_tool(
                OLANO_TOOL, {"message": message, "thread_id": thread_id}
            )
    text = "\n".join(part.text for part in result.content if part.type == "text")
    if result.is_error:
        raise RuntimeError(text)
    return text


if __name__ == "__main__":
    print(asyncio.run(ask(sys.argv[1], thread_id="terminal")))
