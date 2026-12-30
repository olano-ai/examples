# Contract terms over time with Graphiti

[Graphiti](https://github.com/getzep/graphiti) (Apache-2.0, by Zep) is an
open-source knowledge graph for AI agents that keeps dates on every fact: when
it started to apply and, once something replaces it, when it stopped. You run
its MCP server yourself in Docker, and an Olano agent connects to it over HTTP.
In this example the account agent of a made-up coffee supplier, Rowan Street
Coffee, files a customer's contract and two amendments, one conversation each.
Asked later about two disputed invoices, it answers with the fee and payment
deadline that applied in each month, and lists the terms in force today.

![Timeline of Fennimore Studio's fee, payment deadline, notice period and repair time, with the replaced values in grey and the current ones in blue](terms-over-time.png)

## What you need

- Olano on your own machine. The sample ran on a self-hosted install from
  source (Olano 1.2.2; see About the sample).
- A model for the agent. The sample used `openai:gpt-6-luna`, with the OpenAI
  key set as `OPENAI_API_KEY`; no other model was tried.
- Docker on the same machine, with about 12 GB of disk for the Graphiti image
  (Docker reported 11.4 GB for 2.0.0). It includes the FalkorDB graph database.
- An OpenAI key for Graphiti itself, which uses a language model to turn text
  into facts and an embedding model to search them. The sample passed the same
  key, and Graphiti used its defaults, `gpt-6-luna` and
  `text-embedding-3-small`.
- No Zep account.

## Steps

1. **Start Graphiti.** Keep the port on your own machine (`127.0.0.1`): the
   server has no password.

   ```bash
   docker run -d --name graphiti \
     -p 127.0.0.1:8000:8000 \
     -e OPENAI_API_KEY \
     -e GRAPHITI_TELEMETRY_ENABLED=false \
     -e BROWSER=0 \
     -v graphiti-data:/var/lib/falkordb/data \
     zepai/knowledge-graph-mcp:2.0.0
   ```

   It is ready when `curl http://localhost:8000/health` answers
   `{"status":"healthy","service":"graphiti-mcp"}`.

   The dashboard run described in [About the sample](#about-the-sample) used
   this command, plus the settings the sample machine needs for its web proxy.
   The conversations saved here came from an earlier run with the host's network
   (`--network host`) instead of the `-p` line, and without `BROWSER=0`.

2. **Create the agent.** On the **Agents** page, create an agent from scratch
   named `rowan`, choose the model, and on its **Overview** tab paste
   [system-prompt.txt](system-prompt.txt) into **System prompt**. It saves when
   you click outside the box. The prompt does most of the work here;
   [Good to know](#good-to-know) says why it is worded the way it is.

3. **Keep contract terms out of Olano's own memory.** Olano loads its own
   memory into every conversation, so a term saved there would be answered
   without Graphiti. On the **Tools** tab (or with `disabled_tools`, as in
   agent.json5), switch off `memory_save`, `memory_append_daily`,
   `memory_compact`, `graph_add_entity`, `graph_add_relationship`, `notes_add`
   and `user_profile_save`. The sample also switched off `web_search`, which the
   agent had tried to use in an earlier run. On the **Overview** tab, under
   **Memory**, switch off **Self-learning**.

4. **Add Graphiti on the agent's MCP tab.** Choose **Add MCP server**, then
   **JSON**, paste [mcp-server.json](mcp-server.json) and press **Connect**. When
   it says **Connection ready**, press **Save server**, then **Reload agent**.
   The card then reads **3/13 tools enabled**. The server offers 13 tools;
   the entry keeps `add_memory`, `search_memory_facts` and `get_episodes`, and
   switches off the rest, `clear_graph` and `delete_episode` included.

5. **File the three documents, each in a new chat.** The messages are in
   [conversations.md](conversations.md); the first is:

   > Please file this contract.
   >
   > SERVICE AGREEMENT. Rowan Street Coffee and Fennimore Studio. Signed 18 February 2025, effective 1 March 2025.
   > 1. Fee: $1,200 per month for two machines and beans.
   > 2. Payment: invoices are due within 30 days.
   > 3. Notice: either side may end the agreement with 60 days' written notice.
   > 4. Service: a broken machine is repaired within 2 working days.

   Amendment 1 raises the fee to $1,650 and the payment deadline to 45 days from
   1 October 2025. Amendment 2 sets the fee to $1,540 and the notice period to 90
   days from 1 July 2026. For an amendment the agent first looks up the value in
   force, then files the new one. Wait about 15 seconds between documents:
   Graphiti works in the background, and took 5 to 9 seconds for each.

6. **Ask, in another new chat:**

   > Fennimore Studio is disputing two old invoices, one from August 2025 and one from January 2026. For each, what monthly fee and payment deadline applied at the time? And what are all of their terms today?

   The agent searched the graph four times, read the filed documents once for
   their names, and replied (the start of it; the rest is in
   [conversations.md](conversations.md)):

   > | Invoice period | Monthly fee applied | Payment deadline |
   > |---|---:|---|
   > | **August 2025** | **$1,200/month** for two machines and beans | **Within 30 days** |
   > | **January 2026** | **$1,650/month** for three machines and beans | **Within 45 days** |
   >
   > **Today’s terms** (effective July 1, 2026):
   >
   > - **Monthly fee:** $1,540 for a 12-month commitment.
   > - **Invoice payment:** Within 45 days.
   > - **Ending the agreement:** Either Fennimore Studio or Rowan Street Coffee may end it with 90 days’ written notice.
   > - **Machine repairs:** Rowan Street Coffee repairs a broken machine within 2 working days.

   The values are right. The "effective July 1, 2026" in the heading is not
   right for all of them: the payment deadline dates from 1 October 2025 and the
   repair time from 1 March 2025.

The replies above are from separate one-off runs of the agent in
[agent.json5](agent.json5). Clicking through these steps in the dashboard and
sending the same four messages in its chat gave the same values, in different
words.

## Good to know

- **Save before you stop the container, or you lose data.** In image 2.0.0 the
  database is not shut down cleanly with the container, and by default it writes
  to disk only every so often (after an hour if little has changed). In a test,
  a graph made just before `docker restart` was gone afterwards; with this
  command first, it was still there:

  ```bash
  docker exec graphiti redis-cli SAVE
  ```

- **Graphiti closes an old term only when the text says it was replaced.** A
  language model makes that decision. With an earlier prompt that filed only the
  new value ("pays $1,650 from 1 October 2025"), four test runs out of four left
  every old term open. Hence "replacing the previous monthly fee of $1,200" in
  the prompt.
- **It can also close the new term by mistake.** With "This replaces..." but no
  further instruction, two runs out of three gave the newest fee and notice
  period an end date equal to their start date. The
  `custom_extraction_instructions` text in the prompt is there to prevent that.
- **How steady the final prompt was.** Four customers with the same documents
  were filed with it, Fennimore Studio among them. In all four, every
  replaced fee, payment and notice term was closed on the right date, and the
  answer was right. One graph also kept two leftover fragments of the first fee
  ("a monthly fee of $1,200 for beans") marked as current. Check the graph
  before you rely on it for money.
- **An agent can invent the old value.** In an earlier version the agent, asked
  to name what an amendment replaced, wrote $1,400, which was in no document.
  The prompt now makes it look the value up first and forbids guessing.
- **The server is a reference implementation.** Its README says not to use it in
  production: no authentication, no authorization, and any caller can read or
  delete everything. `group_id` separates customers but does not protect them.
- **Contract text goes to OpenAI twice here,** once through the agent and once
  through Graphiti. Fennimore Studio is made up; check your own rules before you
  file real contracts.
- **Not legal advice.** The agent reports what was filed. It does not read
  clauses that interact, and nobody checked it against long, real contracts.
- **Tokens.** The four conversations used 49,401, 77,158, 103,189 and 95,404
  tokens on the agent's side. Graphiti's own model calls come on top and were
  not measured.
- **Olano's own memory graph** (`graph_add_entity`, `graph_add_relationship`)
  links people, projects and things, without start and end dates. Use Graphiti
  when the question is what was true at some point in time.
- **Olano Cloud.** On a managed deployment, `localhost` is the deployment
  itself, so Graphiti would need an address the deployment can reach, and a
  password in front of it. Not tested.

## About the sample

- Run on 2026-12-30 with Olano 1.2.2 from source (`main` at `18e50c9`), with
  SQLite for its conversation state. Model `openai:gpt-6-luna`.
- Graphiti MCP server 2.0.0 with graphiti-core 1.0.1, Apache-2.0, as the Docker
  image `zepai/knowledge-graph-mcp:2.0.0` (digest
  `sha256:011f86e008f869f9e579cf5ec2162c40122bd2917f95bce8ac7f6d5e6def05a4`).
- Rowan Street Coffee, Fennimore Studio and their contract are made up.
- Files: [conversations.md](conversations.md) (the four runs, with every tool
  call), [what-graphiti-stored.md](what-graphiti-stored.md) (the ten facts and
  their dates) and [terms-over-time.png](terms-over-time.png) (drawn for this
  example from those dates; Graphiti does not make this picture).
- **What was and was not tested.** Run for real: Graphiti in Docker, Olano
  connecting to it with this server entry, three filing conversations and one
  question, the stored facts read back from the database, the same documents
  filed for three more made-up customers, and the restart test. Then once more
  from start to finish with the Docker command in step 1 and a new agent made in
  the dashboard, steps 2 to 6 clicked and typed in a browser: every replaced
  term was closed on the right date, the answers were right, and the facts were
  still there after a save and a restart. Not tested: contracts uploaded as
  files, Neo4j instead of FalkorDB, other models, and an Olano Cloud deployment.
