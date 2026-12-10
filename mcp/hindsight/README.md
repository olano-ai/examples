# Patient memory across conversations with Hindsight

[Hindsight](https://github.com/hindsightai/hindsight) (MIT, formerly
`vectorize-io/hindsight`) is an open-source memory server for AI agents. You
run it yourself in Docker. It keeps what an agent tells it in a database inside
the container, uses a language model to turn it into separate facts, and finds
them again later with search and a local reranker. Every memory bank also has
its own MCP endpoint, so an Olano agent can use Hindsight as a remote (HTTP) MCP
server; this example keeps three of its tools: `retain` (save), `recall`
(search) and `reflect` (answer from memory). In this example the front-desk assistant of a made-up
physiotherapy clinic, Copperleaf Physio, learns a patient's treatment plan and
preferences in one conversation and uses them in the next, although each
conversation starts with no history. Hindsight's own web page shows what was
stored.

## What you need

- Olano on your own machine. The sample ran on a self-hosted install from
  source (Olano `main` after 1.1.1; see About the sample).
- A model for the agent. The sample used `openai:gpt-6-luna`, with the OpenAI
  key set as `OPENAI_API_KEY`; no other model was tried.
- Docker on the same machine, with about 7 GB of disk for the Hindsight image
  (Docker reported 6.84 GB for 1.3.1; Hindsight's docs give about 4.5 GB on
  disk and 2.2 GB to download for this full image). It runs on CPU: the image
  includes the embedding and reranking models.
- A key for the language model Hindsight itself uses to extract facts, passed
  as `HINDSIGHT_API_LLM_API_KEY`. The sample passed the same OpenAI key, and
  Hindsight used its default OpenAI model, `gpt-5-nano`.
- No Hindsight account.

## Steps

1. **Start Hindsight.** This is the command from Hindsight's installation
   docs with five changes: the version is pinned to 1.3.1, it runs in the
   background (`-d` instead of `-it --pull always`), the key is passed by name,
   the ports are kept on your own machine (`127.0.0.1`), and Hugging Face
   downloads are turned off:

   ```bash
   export HINDSIGHT_API_LLM_API_KEY="$OPENAI_API_KEY"
   docker run -d --name hindsight --restart unless-stopped \
     --shm-size=1g --stop-timeout 75 \
     -p 127.0.0.1:8888:8888 -p 127.0.0.1:9999:9999 \
     -e HINDSIGHT_API_LLM_API_KEY \
     -e HF_HUB_OFFLINE=1 \
     -v hindsight-data:/home/hindsight/.pg0 \
     ghcr.io/vectorize-io/hindsight:1.3.1
   ```

   `HF_HUB_OFFLINE=1` is safe because the models are already in the image.
   Hindsight's README uses the name
   `images.hindsight.ai/hindsight:latest`; its docs say that name serves the
   same images as `ghcr.io/vectorize-io/hindsight`. When
   `curl http://localhost:8888/health` answers `"status":"healthy"`, it is
   ready (in the sample, on the first check, at least 35 seconds after the
   start). Its web page is at `http://localhost:9999`.

   The sample ran this image with the same `--shm-size`, `--stop-timeout`,
   key, `HF_HUB_OFFLINE` and volume settings, but without `--restart`, and with
   the host's network (`--network host`) and the sample machine's web proxy
   instead of the `-p` lines. The command exactly as written above was not run.

2. **Create the agent.** On the **Agents** page, create an agent from scratch
   named `copperleaf`, choose the model, and on its **Overview** tab paste the
   `system_prompt` text from [agent.json5](agent.json5). The prompt tells the
   agent to `recall` by the patient's name before answering, to `retain` what
   matters at the next visit with the patient's full name in it, and never to
   save payment details.

3. **Keep patient details out of Olano's own memory.** Olano loads `MEMORY.md`
   and today's and yesterday's daily logs into every conversation, so a fact
   saved there would reach the next conversation without Hindsight. On the
   **Tools** tab (or with `disabled_tools`, as in agent.json5), switch off
   `memory_save`, `memory_append_daily`, `memory_compact`, `graph_add_entity`,
   `graph_add_relationship` and `notes_add`. The sample also set
   `memory: { self_learning: false }`; self-learning runs only for an agent
   with Cortex on, which is off by default. [agent.json5](agent.json5) is the
   sample agent's whole configuration, steps 2 to 4 together.

4. **Add Hindsight on the agent's MCP tab.** Choose **Add MCP server**, then
   **JSON**, paste [mcp-server.json](mcp-server.json), then **Test connection**
   and **Save server**, and press **Reload agent**. The entry connects to the
   bank `copperleaf-front-desk` over HTTP:

   ```
   http://localhost:8888/mcp/copperleaf-front-desk/
   ```

   That endpoint offers 36 tools; the entry switches off all but `retain`,
   `recall` and `reflect`.

5. **First conversation.** In the agent's chat:

   > Hi, this is Dana Whitlock. I've just started the six-week knee rehab plan with Sam after my ACL surgery, two sessions a week. Early appointments suit me best, before 8:30 am, because I start work at 9. And please text me reminders rather than email. Could you book my sessions for next week?

   In the sample the agent called `recall` (nothing yet: the bank did not
   exist), then `retain` with the plan, the times and the reminder preference,
   and answered that it had noted them and could not see the calendar
   ([conversation-1.md](conversation-1.md)).

6. **Wait a minute.** `retain` returns at once and Hindsight processes the
   memory in the background: 36 seconds in the sample. Open
   `http://localhost:9999`, choose the bank `copperleaf-front-desk`, and the
   memories are there ([what-hindsight-stored.md](what-hindsight-stored.md)).

7. **Second conversation, in a new chat** (so the agent has no history of the
   first):

   > Hi, it's Dana Whitlock again. Can you book my sessions for the week after next?

   The agent called `recall` with "Dana Whitlock", got nine memories back, and
   replied ([conversation-2.md](conversation-2.md)):

   > Hi Dana, I’m Copperleaf front desk. I have your plan down as two sessions a week with Sam, and you prefer early appointments before 8:30.
   >
   > The week after next is **Monday, December 21 through Sunday, December 27**. What two days and early times would suit you? I can pass your preferences along, but our front desk will need to confirm availability.

   (The agent wrote a long dash after "Hi Dana"; it is a comma here because
   this repository does not use that character.)

Steps 2 to 4 were not clicked through in the dashboard for the sample: the
agent was created from [agent.json5](agent.json5) as its configuration file,
and the two messages were sent as separate one-off runs on the same Olano
install rather than typed in the dashboard chat. Each run started a new
conversation, as step 7 asks. The dashboard steps follow the Olano user guide's
MCP servers page.

## Good to know

- **The MCP endpoint has no password by default.** Hindsight's docs say the
  endpoint is open unless you turn on its API-key authentication. Anyone who
  can reach port 8888 can read and change every bank, which is why step 1 keeps
  the ports on `127.0.0.1`. With authentication on, the server entry would
  carry the key in a header, for example
  `headers: { Authorization: "Bearer ${vault:HINDSIGHT_API_KEY}" }`; that was
  not tested.
- **Keep the tool list short.** A bank endpoint on 1.3.1 lists 36 tools,
  including `delete_bank`, `clear_memories` and `delete_document` (Hindsight's
  docs table says 27). The agent here gets three. Hindsight can also restrict
  tools on its side with the bank setting `mcp_enabled_tools` (not tested).
- **Health information leaves the clinic.** Dana is made up. With real
  patients, what the agent retains is stored in Hindsight and sent to
  Hindsight's language model provider (OpenAI in the sample) to extract facts,
  in addition to the agent's own model provider. Check that against the
  clinic's own rules before using real records.
- **A new bank answers "not found" until the first `retain`.** The agent's
  first `recall` returned
  `{"error":"Operation validation failed: Bank 'copperleaf-front-desk' not found","results":[]}`;
  the agent carried on, and `retain` created the bank.
- **`retain` is asynchronous.** A `recall` made before processing ends may not
  find the new memory (not tested). The `sync_retain` tool waits for the
  processing instead; it is switched off in this entry.
- **Olano still keeps the chat transcripts.** Switching off the memory tools
  keeps patient details out of the agent's prompt, not out of Olano: each
  conversation is still recorded in the agent's chat history. Four other
  memory tools were also left on in the sample (`user_profile_save`, which
  writes `USER.md`, and the identity, soul and Cortex guidance preferences);
  the agent did not call them. Switch them off too if Hindsight should be the
  only place patient details are kept.
- **One bank, every patient.** The agent separates patients by name and tags
  (`patient:Dana Whitlock`). Two patients with the same name, or a caller
  giving someone else's name, were not tested; a real front desk needs a better
  identity check than a name.
- **`reflect` was not used.** The agent had it but neither conversation called
  it.
- Hindsight printed a warning that `HINDSIGHT_API_WORKER_ID` was not set. Its
  docs recommend a stable value (for example
  `-e HINDSIGHT_API_WORKER_ID=hindsight-clinic`) so that work in progress
  survives a restart. The sample did not set it.
- **Olano Cloud.** On a managed deployment, `localhost` is the deployment
  itself, so Hindsight would need an address the deployment can reach (and
  authentication). Not tested.

## About the sample

- Run on 2026-12-10 with Olano from source: the files of `main` at `cddf7af`
  (after 1.1.1; the run used the working branch that became that commit, at
  `f9600f6`, with identical files). Model `openai:gpt-6-luna`.
- Hindsight 1.3.1 (tag `v1.3.1`, commit `931ace5`), MIT, as the Docker image
  `ghcr.io/vectorize-io/hindsight:1.3.1` (digest
  `sha256:b664c5365079f9c782f89d1bbe765709534c973bf02bd60c8f1fdcca9625aba3`),
  the full image with embedded Postgres and local models. Its MCP server
  reported itself as `hindsight-mcp-server` 1.3.1. Hindsight's language model:
  `gpt-5-nano` (its default for OpenAI).
- Copperleaf Physio, Dana Whitlock and Sam are made up.
- Files: [conversation-1.md](conversation-1.md) and
  [conversation-2.md](conversation-2.md) (the two runs, with every tool call),
  [recall-result.json](recall-result.json) (the full `recall` result from
  conversation 2), [what-hindsight-stored.md](what-hindsight-stored.md) (the
  bank's contents and timings, read from Hindsight's API) and
  [hindsight-bank.png](hindsight-bank.png) (Hindsight's web page for the bank,
  taken with Playwright).
- **What was and was not tested.** Run for real: Hindsight 1.3.1 in Docker on
  CPU (host networking, see step 1); Olano connecting to the bank's MCP
  endpoint over HTTP with this server entry; two separate conversations, the
  second recalling what the first retained; the bank's contents and processing
  times read back from Hindsight's API; Hindsight's web page; a check that no
  file of the agent's Olano memory mentioned the patient after the first
  conversation. Not tested: the `-p` form of the command in step 1, the
  dashboard clicks in steps 2 to 4 and typing in the dashboard chat (the agent
  was created from agent.json5 and each message was sent as a one-off run on
  the same install), Hindsight's authentication, `reflect`, several patients,
  a `recall` before processing finished, other models, and an Olano Cloud
  deployment.
