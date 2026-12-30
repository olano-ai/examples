# Find and fix a slow, broken web page with Chrome DevTools

[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)
(BSD-3-Clause, by Google's Chrome DevTools team) gives an agent the tools a web
developer opens with F12: console errors, network requests and performance
traces, from a real Chrome. In this example a made-up kayak rental site,
Wrenfield Kayaks, tells its web agent that the home page is slow and that a
trip is missing from the list. The agent measures the page, finds both causes
in the code, fixes them and measures again: the main image appears after 379 ms
instead of 3,125 ms, and all 12 trips are back.

![The page 0.9 seconds after opening: almost empty before the fix, complete after it](before-after.webp)

## What you need

- Olano on your own machine, running on the same machine as the browser and the
  site. The sample ran from source (`main` at `18e50c9`).
- A model for the agent. The sample used `openai:gpt-6-luna`, with the OpenAI
  key set as `OPENAI_API_KEY`; no other model was tried.
- Google Chrome, Node.js 22.12 or later with `npx`, and
  [uv](https://docs.astral.sh/uv/).
- Python 3, to serve the sample site.
- No account or key for Chrome DevTools MCP.

## Steps

1. **Start Chrome DevTools MCP and leave it running**, in its own terminal and
   as an ordinary user (Chrome does not start as root):

   ```bash
   uvx mcp-proxy==0.15.4 --port 8931 -- \
     npx -y chrome-devtools-mcp@1.17.0 --headless --isolated \
     --no-usage-statistics --no-performance-crux
   ```

   [mcp-proxy](https://github.com/sparfenyuk/mcp-proxy) (MIT) keeps one server,
   and so one browser, open at `http://127.0.0.1:8931/mcp`. "Good to know" says
   why that is needed. If Chrome is not in its usual place, add
   `--executablePath /path/to/chrome`; the sample did.

2. **Create the agent.** Save [agent.json5](agent.json5) as
   `agents/wrenfield/agent.json5` in your Olano home (`~/.olano` unless you set
   another one); that is what the sample did. It can read and edit files and has
   no shell. Its prompt tells it to measure before it changes anything, and to
   report only numbers it read from a trace.

   To add the browser to an agent you already have, open its **MCP** tab, choose
   **Add MCP server**, then **JSON**, and paste [mcp-server.json](mcp-server.json).
   Both files switch off 29 of the server's 38 tools.

3. **Give it the site, and serve it.** Copy [shop](shop) into the agent's
   workspace and start it from there, so the agent's edits show on the next page
   load:

   ```bash
   mkdir -p ~/.olano/agents/wrenfield/workspace/projects
   cp -r shop ~/.olano/agents/wrenfield/workspace/projects/shop
   cd ~/.olano/agents/wrenfield/workspace/projects/shop
   python3 server.py
   ```

   The site is at `http://localhost:8790/`. Every response waits 0.15 seconds,
   to stand in for a real network.

4. **Report the problem**, the way a customer would put it:

   > Customers say our home page takes ages to show anything, and the overnight camp trip is missing from the list. Can you find out why and fix it?

   The agent records a trace, reads the console and the network requests, reads
   the code, makes four small edits and measures again. The sample took 51
   seconds ([sample-run.md](sample-run.md) has the tool results, the edits and
   the reply):

   | | Before | After |
   |---|---:|---:|
   | Main image shown (LCP) | 3,125 ms | 379 ms |
   | Layout shift (CLS) | 0.05 | 0.00 |
   | Console errors | 1 | 0 |
   | Trips listed | 7 of 12 | 12 of 12 |

   - **Slow:** `app.js` fetched the 12 trips one after another and added the main
     image only when the last one had arrived. The trace shows it as 2,749 ms of
     "load delay". The image is now in the HTML and the trips load together.
   - **Missing trip:** one trip has no offer, so `trip.offer.percent` threw an
     error and every trip from that one on was left out. The console names the
     error; the code now accepts a trip without an offer.

## Good to know

- **Why not add it as a local (stdio) server?** Olano starts a stdio server
  again for every tool call, and each start opens a new, empty browser. Tried on
  the same install: `navigate_page` opened the site, and the `list_pages` call
  right after it showed only `about:blank`, with no console messages. Behind
  mcp-proxy the page, its console and its last trace stay available from one
  call to the next.
- **Start step 1 before the agent.** In one run the server was not up yet. The
  agent had no browser tools, named both causes from the code alone, said it
  could not measure and changed nothing.
- **Anyone who can reach port 8931 can drive that browser.** mcp-proxy listens
  on `127.0.0.1` only; keep it that way. `--isolated` gives Chrome a temporary
  profile, so none of your own sign-ins are in it.
- **What it sends to Google.** By default Chrome DevTools MCP reports usage
  statistics and may send traced addresses to Google's CrUX service. The two
  `--no-...` flags in step 1 turn both off.
- **Tokens.** The sample used 499,823 input tokens, added up over all its model
  calls, and 1,503 output tokens. Traces are long and are sent again with each
  later call.
- **Read the edits.** The agent took the smallest fix it saw. It left the unused
  `showHero` function behind, and still makes 12 trip requests although
  `/api/trips` already returns every detail. In two other runs it removed both.
- **Olano Cloud.** Not for this setup: the agent's sandbox there has no Chrome,
  and cannot reach a server on your machine.

## About the sample

- Run on 2026-12-30 with Olano from source, `main` at `18e50c9`. Model
  `openai:gpt-6-luna`.
- chrome-devtools-mcp 1.17.0 and mcp-proxy 0.15.4, started with the command in
  step 1 plus `--executablePath`, on Node.js 22.24.0. Browser: Chrome for
  Testing 159.0.8154.112.
- Three complete runs, all with both problems fixed: LCP 3,131 to 378 ms, 3,133
  to 388 ms, and 3,125 to 379 ms. sample-run.md is the third, the only one that
  began with a freshly started browser. The numbers come from the agent's
  traces. A separate Playwright check of the third run's files measured 3,116
  and 376 ms, and counted 7 and 12 trips; the picture above is from that check.
- Wrenfield Kayaks is made up, and its faults were put there on purpose.
- **Not tested:** the dashboard clicks in step 2 and typing the message in the
  dashboard chat (the agent was created from agent.json5 and the messages were
  sent as one-off runs on the same install), Chrome found without
  `--executablePath`, other models, macOS and Windows.
