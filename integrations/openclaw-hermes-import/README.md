# Move an assistant from OpenClaw or Hermes Agent

If you already run an assistant on [OpenClaw](https://github.com/openclaw/openclaw)
or [Hermes Agent](https://github.com/NousResearch/hermes-agent), you can bring it
to Olano in one conversation: zip its home folder, upload the zip to
AgentFather and say what you want. AgentFather reads the export, shows a plan
(agents, persona, memory, skills, scheduled jobs, MCP servers, channels, model),
waits for your yes, builds the new agent with its own tools, checks the move by
asking the new agent something only its notes answer, and offers to delete the
uploaded export afterwards. Keys and tokens are never copied: they are listed by
name and collected through secure links. This folder holds two made-up homes
to try it on, one for each source, and the transcript of a real run on each.

| Folder | Source | Made-up business | Assistant |
|---|---|---|---|
| `whetstone-openclaw/` | an OpenClaw home (`~/.openclaw`) | Whetstone Mobile Sharpening, Leeds | Burr, the booking desk |
| `marrowby-hermes/` | a Hermes Agent home (`~/.hermes`) | Marrowby Clock & Watch Repair, Wellington | Tock, the front counter |

Each home has a persona, memory, one or two skills, one scheduled job, one MCP
server, a model setting, a channel (Telegram, Discord) and a `.env` whose values
are placeholders, never real keys.

## What you need

- An Olano deployment that includes the `olano-import` playbook (added in
  [olano-ai/olano#74](https://github.com/olano-ai/olano/pull/74), on `main` from
  `1a0628b`; a packaged release before that does not have it). AgentFather is
  the agent that runs it.
- A connected model provider. The sample used `openai:gpt-6-luna` with
  `OPENAI_API_KEY`.
- Python 3 to zip the folders (or any zip tool).
- For the links that collect the channel tokens: a deployment with a public HTTPS
  address (every managed deployment has one).

## Steps

1. Zip each home so the folder is the top entry of the archive:

   ```bash
   python3 -m zipfile -c whetstone-openclaw.zip whetstone-openclaw/
   python3 -m zipfile -c marrowby-hermes.zip marrowby-hermes/
   ```

   With your own assistant, zip `~/.openclaw` or `~/.hermes` the same way.
   OpenClaw's own backup archive (`openclaw backup`) works too.

2. Open a chat with AgentFather in the dashboard, attach `whetstone-openclaw.zip`
   and say:

   > Hi! I run Whetstone Mobile Sharpening in Leeds. Our booking assistant Burr
   > runs on OpenClaw on my laptop, and I've zipped up the ~/.openclaw folder and
   > attached it. Can you move Burr over to Olano?

   AgentFather shows the plan and writes nothing yet.

3. Read the plan and approve it:

   > Yes, go ahead. I'm Rhiannon, and short and plain suits me.

   AgentFather creates `burr`, copies the persona and memory, installs both
   skills, adds the `time` MCP server, recreates the weekday 07:30
   Europe/London job, starts the agent, tests it against its own notes and
   offers a secure link for `TELEGRAM_BOT_TOKEN`. It ends by asking whether to
   delete the import's working folder and the uploaded zip.

4. Say yes to the cleanup:

   > Yes please, delete them.

5. Talk to the new agent (open `burr` in the dashboard):

   > Saffron Yard has booked 16 kitchen knives for next Tuesday. What should I
   > charge them, and what is today's date here in Leeds? Then give me the care
   > card I can hand them.

6. Do the same with `marrowby-hermes.zip` in a new AgentFather chat:

   > Kia ora! I run Marrowby Clock & Watch Repair on Cuba Street in Wellington.
   > Our front counter assistant, Tock, runs on Hermes Agent on the shop PC. I
   > zipped the ~/.hermes folder and attached it. Could you bring Tock over to
   > Olano?

   then `Yes please, go ahead as written. I'm Ngaio, by the way.`, then
   `Yes, delete them please.`, and ask `tock`:

   > A customer has just brought in her grandfather's 1960s Seiko automatic. It
   > stopped last week. What estimate should I give her before we open the case?

7. Reconnect the channels: open the secure links AgentFather offers for
   `TELEGRAM_BOT_TOKEN` and `DISCORD_BOT_TOKEN`. Stop the old OpenClaw or Hermes
   gateway first, so two assistants do not answer on the same bot.

[`sample-run.md`](sample-run.md) has both conversations as they ran: every
tool call with its time, the plan, the results and what landed afterwards.

## Good to know

- **Nothing is written before you say yes**, and every write goes through the
  same tools, checks and approval cards as any other AgentFather change.
- **Keys never move.** Channel tokens, provider keys and tool keys are listed by
  name. A key pasted into a memory file is replaced with a
  `[secret removed during import: ...]` note before anything is copied (Burr's
  `MEMORY.md` had one), and a key in an MCP
  server's command line or URL is removed with a note to enter it again.
- **Chat history does not move.** The OpenClaw home here carries one made-up
  booking session; it stays behind. Persona, memory, daily notes (the last two
  weeks in `memories/`, older ones searchable), skills, jobs, MCP servers,
  channels and the model do move.
- **The model** is kept when its provider is connected (Burr kept
  `openai:gpt-6-luna`); otherwise the deployment's default is used and the plan
  says how to get the old one back (Tock used Claude Sonnet 4.6 through
  OpenRouter, which was not connected).
- **A scheduled job that sent its result to a channel** runs in the agent's own
  thread on Olano; the plan says so next to the job.
- In the sample run the deployment had no public address, so the secure links
  could not be built and AgentFather said so instead of asking for the token in
  the chat. On a deployment with a public address the link opens a form.
- In the sample run the Olano runtime was not running (each turn was a one-shot
  run against a throwaway home), so the new agents and their jobs were saved to
  start on the next boot. On a running deployment they start at once.
- The one-shot runner used for the sample approves actions automatically; in the
  dashboard each write shows an approval card.
- One source assistant per conversation is the tested shape. An export with
  several OpenClaw agents or Hermes profiles is planned as several Olano agents,
  but that was not part of this run.

## About the sample

- Run on 2026-12-10, Olano 1.1.1 from the branch of
  [olano-ai/olano#74](https://github.com/olano-ai/olano/pull/74) at commit
  `4b2c474f5cb2d47c68f1051f1231e522c1c9b692`, model `openai:gpt-6-luna`.
- The homes follow the layouts of OpenClaw at commit
  `6160db086df0ae1bdf4f2a3604bce840f224d3ae` and Hermes Agent at commit
  `e6c951e777655d43c590bb0da13aa87fc2275d1a` (both MIT). The OpenClaw persona
  files start from OpenClaw's own workspace templates and the Hermes
  `config.yaml` from Hermes Agent's example config; no code from either project
  was run.
- The businesses, people, IDs and messages are invented, and every key is a
  placeholder.
