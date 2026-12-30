# MCP servers

An MCP server connected to an Olano agent. Say how it is added (its address, or the command for a local one), whether it needs an account or key, which of its tools matter, and what to ask the agent once it is connected.

| Example | Server | What it shows |
|---|---|---|
| [chrome-devtools](chrome-devtools) | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp), on your machine, over HTTP through `mcp-proxy` | A web agent measures a slow, broken page, fixes the code and measures it again |
| [context7](context7) | [Context7](https://github.com/upstash/context7), hosted, over HTTP, no account needed | A developer agent reads a library's current documentation before writing code, compared with the same agent without it |
| [graphiti](graphiti) | [Graphiti](https://github.com/getzep/graphiti), self-hosted in Docker, over HTTP | An account agent tracks how a customer's contract terms change, and answers what applied on a past date |
| [hindsight](hindsight) | [Hindsight](https://github.com/hindsightai/hindsight), self-hosted in Docker, over HTTP | A clinic front desk remembers a patient's plan and preferences from one conversation to the next |
| [scrapling](scrapling) | [Scrapling](https://github.com/D4Vinci/Scrapling), a local (stdio) server started with `uvx` | An agent compares competitors' prices, including a page built by JavaScript and one that hides instructions for AI assistants |

Add yours: see [CONTRIBUTING.md](../CONTRIBUTING.md).
