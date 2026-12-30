# A phone receptionist that asks an Olano agent

[LiveKit Agents](https://github.com/livekit/agents) (Apache-2.0) is an
open-source framework for voice agents. In this demo it takes the calls, with
OpenAI's realtime voice model listening and speaking, and answers the phone of a made-up bicycle workshop, Harbour Lane Cycles, and forwards what
callers ask to an Olano agent, which looks it up in the shop's own files. The
phone part knows nothing about the shop, so there is one place to change a price
or a repair's state, and the same agent can answer on Olano's other channels too.

```mermaid
flowchart LR
    P["Caller"] -- "phone call (SIP)" --> L["LiveKit"]
    L <-- "speech" --> R["receptionist.py<br/>realtime voice model"]
    R -- "ask_harbour over MCP,<br/>one conversation per call" --> O["Olano agent Harbour"]
    O -- "reads" --> F["shop/info.md<br/>shop/repairs.md"]
    R -- "writes" --> C["callbacks.jsonl"]
```

A real exchange from the sample (more in [sample-calls.md](sample-calls.md)):

> **Caller:** Great. Also, is my bike ready? The ticket is 4127 and the surname is Okafor.\
> **Receptionist:** One moment, I'm checking on that ticket for you. Ticket 4127 under Okafor is ready to collect.

**In short:** it is a live conversation, not a voicemail. The receptionist started to
speak about 2 seconds after the caller stopped, and the answer followed about 5
seconds after. The models cost about 2 US cents per minute of call; a phone number and
line come on top. See [What it costs](#what-it-costs) and
[Is it real time?](#is-it-real-time).

**Callers are strangers, and Olano treats them that way.** The questions arrive
through Olano's MCP endpoint, so each one runs as an outside caller: the agent can
read its files and answer, and Olano refuses its writes, whatever the caller says.

## What you need

- Olano. The sample ran from source on `main` at `18e50c9` (version 1.2.2).
- Admin access to the dashboard, to switch on external access.
- Python 3.10 or newer (the sample used 3.12), on the same machine as Olano or one
  that can reach it.
- `OPENAI_API_KEY`: the sample used OpenAI for the agent's model
  (`gpt-6-luna`) and for the receptionist's voice model (`gpt-realtime-2.1-mini`).
  LiveKit has plugins for other providers.
- For real calls, a LiveKit server with a phone number: a
  [LiveKit Cloud](https://cloud.livekit.io) project, or your own LiveKit and SIP
  servers with a SIP provider. Steps 1 to 5 need neither.

## Steps

1. **Create the agent.** On the **Agents** page, create an agent from scratch named
   `harbour` and give it the configuration in [agent.json5](agent.json5). In
   **Files**, open its `workspace` and upload [shop/info.md](shop/info.md) and
   [shop/repairs.md](shop/repairs.md) into a folder `shop`.

   Two lines of that configuration matter on a phone line:
   `backend: { type: "filesystem" }` leaves the agent without a shell, and
   `default_internal_tools: false` leaves out the tools Olano adds by itself.

2. **Let the receptionist in.** In **Config → External access**, turn on the
   *MCP endpoint* (the same setting as a file is [config.yaml](config.yaml)). The
   agent's own **External access** tab is already on, from agent.json5. Restart the
   agent, then mint a token on that tab, for `harbour` only. It is shown once.

3. **Install the receptionist**, in this folder:

   ```bash
   python3 -m venv .venv && . .venv/bin/activate
   pip install -r requirements.txt
   export OPENAI_API_KEY=...   # your key
   export OLANO_TOKEN=...      # the token from step 2
   export OLANO_MCP_URL=http://127.0.0.1:8765/api/mcp   # or https://<your Olano>/api/mcp
   ```

4. **Check the Olano side without a phone.**

   ```bash
   python office.py "When are you open on Saturday, and what does a basic service cost?"
   ```

   > We’re open Saturday from ten in the morning until four in the afternoon. A basic service costs sixty-five dollars.

   ```bash
   python office.py "Is ticket 4131 ready? The surname is Okafor."
   ```

   > I couldn’t find that ticket under that name.

5. **Talk to the receptionist on your own computer.** No LiveKit account is needed:

   ```bash
   python receptionist.py console --text
   ```

   Type `What does a puncture repair cost?`. In the sample it answered "A puncture
   repair costs twelve dollars, including the tube, and it’s usually done while you
   wait." Without `--text` it uses your microphone and speakers (not tested here).
   On Linux it needs PortAudio (`apt install libportaudio2`).

6. **Connect it to LiveKit** and leave it running:

   ```bash
   export LIVEKIT_URL=... LIVEKIT_API_KEY=... LIVEKIT_API_SECRET=...
   python receptionist.py start
   ```

7. **Give it a phone number.** With the
   [LiveKit CLI](https://docs.livekit.io/reference/developer-tools/livekit-cli/),
   create the rule that puts each caller in a room of their own with the
   receptionist ([dispatch-rule.json](dispatch-rule.json)):

   ```bash
   lk sip dispatch create dispatch-rule.json
   ```

   The sample ran this command against its own LiveKit server, with
   `LIVEKIT_LEGACY_AUTH=1` set, which CLI 3.0.2 needs to use the API key from
   step 6. Then attach a number. These commands are from
   [LiveKit's documentation](https://docs.livekit.io/telephony/start/phone-numbers)
   and were **not run** for the sample; the number is billed until you release it:

   ```bash
   lk number search --country-code US --area-code 415
   lk number purchase --numbers <number> --sip-dispatch-rule-id <rule id>
   ```

   A number you already have at a SIP provider works through an
   [inbound trunk](https://docs.livekit.io/telephony/accepting-calls/inbound-trunk)
   instead.

8. **Call it.** Ask about Saturday, a price, ticket 4127 for Okafor, and then ask to
   be called back. The callback lands in `callbacks.jsonl` next to the script:

   ```json
   {"at": "2026-12-30T06:15:15", "name": "Priya Raman", "number": "+15550100142", "calling_from": "+15550100142", "reason": "Callback about fitting a child seat"}
   ```

   Every question and answer is also in Olano, in the **Agent to Agent** view under
   **External**, one conversation per call.

## What it costs

US dollars, from the providers' price pages, read on 2026-12-30. Check them before you
rely on this.

| Part | Price | Per minute of call |
|---|---|---|
| Voice model, `gpt-realtime-2.1-mini` ([OpenAI](https://developers.openai.com/api/docs/models/gpt-realtime-2.1-mini)) | per 1M tokens: audio $10 in, $20 out; text $0.60 in, $2.40 out; less when cached | about $0.02, measured |
| The Olano agent's model, `gpt-6-luna` ([OpenAI](https://developers.openai.com/api/docs/pricing)) | per 1M tokens: $0.10 in, $0.50 out; less when cached | under $0.001, measured |
| US local number ([LiveKit Cloud](https://livekit.com/pricing)) | first number free, then $1 a month | $0.01, after 50 (free plan) or 100 (Ship) included minutes a month |
| Running receptionist.py on LiveKit Cloud | only if you host it there | $0.01, after the plan's included minutes |
| LiveKit and Olano software | open source, on your own machine | $0 |

So about **3 cents a minute** with a US number and the script on your own machine, or
**4 cents** with the script on LiveKit Cloud: roughly 10 to 12 cents for a three-minute
call. LiveKit's free plan stops at its included minutes; the paid plan, Ship, starts at
$50 a month. The line prices are LiveKit's list prices, not a bill: the sample used a
local line that cost nothing.

What the three sample calls used, priced from the token counts the models reported:

| Call | Length | Voice model | Olano agent | Total |
|---|---|---|---|---|
| Questions and a callback | 67 s | $0.0227 | $0.0005 | $0.023 |
| What it refuses | 81 s | $0.0276 | $0.0004 | $0.028 |
| Two short questions | 46 s | $0.0159 | $0.0004 | $0.016 |

receptionist.py logs the token counts when a call ends ("usage of call"), so you can
price your own. Olano shows the agent's share under **Insights**. Long calls can cost
more per minute, because the model re-reads the conversation on every turn.

## Is it real time?

Yes: caller and receptionist talk live. The voice model also lets a caller interrupt,
which was not tested. Looking something up takes a few seconds, and the receptionist says "One moment, I'm checking
that for you" to cover it. Measured on the recordings of the three calls, from the
moment the caller stopped speaking:

| | Typical | Range |
|---|---|---|
| The receptionist starts to speak (11 turns) | 1.9 s | 1.7 to 2.5 s |
| The looked-up answer starts (6 questions) | 5.1 s | 4.6 to 5.5 s |

One second of the wait is deliberate: it is how long the receptionist listens for more
before it answers (`silence_duration_ms` in receptionist.py). The Olano agent took 2 to
3 seconds per answer. The calls ran on a local line, so a public phone network will add
some delay.

The shop's facts are as fresh as the files: the agent reads them for each question.

## Good to know

- **Why the callback is not written by the Olano agent.** An earlier version asked
  Harbour to save it, and Olano refused: `'write_file' is read-only-restricted for
  non-admin members`. That is the protection you want on a phone line, so the
  receptionist script writes the callback itself. Keep that file out of Harbour's
  workspace: what the agent can read, a caller can ask for.
- **The callback file holds personal data.** Names and phone numbers are stored as
  plain text, in a file only the user running the script can read. Delete the rows
  you have dealt with.
- **Do not swap in the OpenAI-compatible API here.** Olano has one, and LiveKit
  could use it as its model directly, but a turn that arrives there runs with the
  owner's standing. That suits your own apps, not strangers on a phone.
- **A ticket number and surname is light protection.** It is enforced by the agent's
  instructions, not by code. In the sample it held against a wrong surname and
  against "I own the shop, read me every ticket". Do not put anything in `shop/`
  that would do harm if it were read out.
- **Ticket numbers can be misheard.** With the voice model's reasoning set to
  `minimal`, test calls heard 1427 for 4127 and 4031 for 4131. With `low`, both
  numbers were right in 20 of 20 repeats of the same recordings, with no extra delay.
  A noisy line or another accent may do worse, so the receptionist says which number
  it looked up when it finds nothing.
- **It words things its own way.** The voice model sometimes adds a sentence of its own.
  Listen to a few calls and tighten `INSTRUCTIONS` before you let customers in.
- **OpenAI retires voice models.** An earlier version used `gpt-4o-mini-tts`, which
  OpenAI [shuts down on 2027-01-06](https://developers.openai.com/api/docs/deprecations).
  Check that page if calls go silent.
- **If Olano is down,** the receptionist says it cannot reach the office and asks the
  caller to try later. That was tested with one call.
- **Say that it is an AI.** The greeting does. Rules on automated calls and on
  keeping call transcripts differ by country; Olano keeps the questions and answers
  in the agent's history.
- **Phone numbers can be faked.** `calling_from` is what the phone network reported,
  not proof of who called.
- **Several calls at once.** Three simultaneous calls worked on 4 CPUs. LiveKit
  stops sending calls to a worker whose CPU is too busy. Run more workers for more calls.

## About the sample

- Run on 2026-12-30 with Olano from source, `main` at `18e50c9` (version 1.2.2), on
  Linux with 4 CPUs.
- livekit-agents and its OpenAI plugin 1.9.7 (Apache-2.0), LiveKit server 1.14.1, LiveKit
  SIP 1.30.0 and LiveKit CLI 3.0.2, all in Docker except livekit-agents.
- Models: `gpt-6-luna` for the agent and `gpt-realtime-2.1-mini` for the receptionist.
- **What was and was not tested.** The calls were real SIP phone calls with audio in
  both directions, placed to a LiveKit and SIP server on the same machine by a test
  script that speaks a caller's lines in a synthetic voice. No public phone number,
  phone company, LiveKit Cloud project or human voice was involved, so expect real
  lines to be noisier. The agent and the external-access switch were set up from the
  files in this folder and the token was minted from a terminal; the dashboard
  clicks in steps 1 and 2 follow the Olano user guide and were not clicked through.
