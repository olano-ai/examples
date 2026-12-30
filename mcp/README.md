# MCP servers

An MCP server connected to an Olano agent. Say how it is added (its address, or the command for a local one), whether it needs an account or key, which of its tools matter, and what to ask the agent once it is connected.

| Example | Server | What it shows |
|---|---|---|
| [chrome-devtools](chrome-devtools) | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp), on your machine, over HTTP through `mcp-proxy` | A web agent measures a slow, broken page, fixes the code and measures it again |
| [hindsight](hindsight) | [Hindsight](https://github.com/hindsightai/hindsight), self-hosted in Docker, over HTTP | A clinic front desk remembers a patient's plan and preferences from one conversation to the next |
| [scrapling](scrapling) | [Scrapling](https://github.com/D4Vinci/Scrapling), a local (stdio) server started with `uvx` | An agent compares competitors' prices, including a page built by JavaScript and one that hides instructions for AI assistants |

Add yours: see [CONTRIBUTING.md](../CONTRIBUTING.md).
