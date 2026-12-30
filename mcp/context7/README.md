# Code for the library version you have, with Context7

[Context7](https://github.com/upstash/context7) (MIT, by Upstash) is a hosted
MCP server that returns current documentation for programming libraries, for
the version you name. A model knows a library as it was when the model was
trained. In this example a made-up studio, Fernwick Tools, asks its developer
agent for a small script on version 2.3.0 of the `mcp` Python package, which
renamed its main class. The same model wrote a script that starts and answers
in 3 of 3 runs with Context7, and in 0 of 3 without it.

## What you need

- Olano. Context7 is already in its MCP directory.
- A model for the agent. The sample used `openai:gpt-6-luna`, with the OpenAI
  key set as `OPENAI_API_KEY`; no other model was tried.
- No Context7 account or key for public libraries, within its monthly allowance
  for keyless use.
- [uv](https://docs.astral.sh/uv/), only to run the script the agent writes.

## Steps

1. **Create the agent.** On the **Agents** page, create an agent named
   `fernwick`, choose the model, and paste the `system_prompt` text from
   [agent.json5](agent.json5). It tells the agent to look a library up before
   writing code with it, and to send Context7 no code of yours.

2. **Add Context7.** On the agent's **MCP** tab choose **Add MCP server**,
   search for `context7`, pick it and press **Connect**. Two tools appear.
   Press **Save server**, then **Reload agent**.

   ![Context7 connected to an agent, with its two tools](connect-context7.png)

3. **Ask in the chat:**

   > Write server.py: an MCP server using the official Python SDK, the mcp package version 2.3.0, with one tool, convert_length(value, from_unit, to_unit), for mm, cm, m and in. Serve it over streamable HTTP on port 8977. Reply with the whole file in one code block.

   The agent finds the library (`/modelcontextprotocol/python-sdk`), reads its
   2.3.0 documentation, and answers with the file.

4. **Run it.** Save the reply as `server.py`, then:

   ```bash
   uv run --with mcp==2.3.0 server.py
   ```

   and in a second terminal, from this folder:

   ```bash
   uv run --with mcp==2.3.0 sample-output/check.py
   ```

   It prints 12 inches in centimetres: `30.48`.

## With and without Context7

The same request went to a second agent with the same model, the same first
paragraph of instructions, and no Context7.

| | With Context7 | Without |
|---|---|---|
| Script started and converted 12 in to cm | 3 of 3 runs | 0 of 3 runs |
| First import it wrote | `MCPServer` | `from mcp.server.fastmcp import FastMCP` |
| Calls to Context7 per run | 3 or 4 | none |
| Tokens per run | 104,544 to 129,980 | 23,337 to 23,643 |

All three scripts written without it stopped at the import:

```
ModuleNotFoundError: No module named 'mcp.server.fastmcp'. This is mcp 2.x, where FastMCP was renamed to MCPServer (from mcp.server.mcpserver import MCPServer) and other APIs changed; ...
```

One script from each side, unedited:
[with](sample-output/server-with-context7.py),
[without](sample-output/server-without-context7.py).

## Good to know

- **It costs more tokens.** About five times as many here, because the
  documentation goes to the model. It pays off on libraries that changed
  recently; for a stable one the agent may not need it.
- **This task was picked because the library changed.** `mcp` 2.x renamed a
  class the model still remembered. Expect a smaller difference, or none, on
  a library the model knows well.
- **Your questions leave your machine.** Library names and questions go to
  Context7, a third-party service. The instructions tell the agent to send no
  code, file contents, customer names or keys. That is an instruction, not a
  block.
- **More lookups.** Context7's documentation gives a free account 1,000 calls a
  month (read on 2026-12-30). To use yours, add `https://mcp.context7.com/mcp/oauth`
  as a custom server and choose OAuth, or keep the same address and add the
  header `Authorization: Bearer ${vault:CONTEXT7_API_KEY}` with the key in
  Olano's vault. Neither was tried for this sample.
- **Read the script before you expose it.** The sample scripts listen on every
  network interface (`host="0.0.0.0"`), which the request did not ask for.
  Use `127.0.0.1` to keep one on your own machine.

## About the sample

- Run on 2026-12-30 with Olano from source, `main` at `18e50c9`. Model
  `openai:gpt-6-luna`.
- Context7's hosted server, which reported version 4.9.21, used without a key.
  `mcp` 2.3.0 from PyPI, on Python 3.13.
- Fernwick Tools is made up.
- **What was and was not tested.** Run for real: six agent runs, three on each
  side, and all six scripts started and called with the check in step 4 (on
  other port numbers, so they could run side by side). In the dashboard:
  finding Context7, **Connect** and the two tools. Not tested: **Save server**
  and **Reload agent** (the agents were created from their configuration files
  and the messages sent as one-off runs, not typed in the dashboard chat), a
  Context7 account or key, other models, and an Olano Cloud deployment.
