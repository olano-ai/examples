# Voice notes made on your own machine, with Kokoro

[Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) is a small open-weight
text-to-speech model (Apache-2.0).
[Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) (Apache-2.0) serves
it behind the same speech API that OpenAI uses, as a CPU Docker image with the
model already inside. Olano's **Config → Speech** section has a **Custom
(self-hosted)** provider that sends speech requests to any server with that
API. Point it at the container and your agents get the `text_to_speech` tool,
with the voice made on your own machine. In the sample, the agent of a made-up
walking-tour company reads tomorrow's tour notes and records a 25-second
meeting-point voice note for the walkers.

Why it is useful:

- **No speech account and no per-reply bill.** The speech step runs in a
  container you start; only the agent's chat model is billed as usual.
- **The speech step stays on your machine.** The text to speak goes to the
  container, not to a speech provider. (The agent's chat model still sees the
  conversation, as usual.)
- **Nothing to install into Olano.** One settings section and one container.

## What you need

- Olano. The sample ran from source on `main` at `adcbe49`, after 1.1.1. One
  thing it relies on is newer than 1.1.1 and not in a release yet:
  `text_to_speech` saves a relative file name such as
  `voice/2026-12-11-meeting-point.ogg` in the agent's workspace (from commit
  `c65ddcc`). On 1.1.1, see "Good to know"; the speech settings themselves are
  unchanged since 1.1.1.
- Admin access to the dashboard: Config is admin only.
- Docker on the machine the Olano runtime runs on (see "Good to know" if Olano
  itself runs in Docker), and about 5 GB of disk: the image is 4.87 GB with the
  model inside. No GPU is needed.
- A chat model for the agent. The sample used `openai:gpt-6-luna`, with
  `OPENAI_API_KEY` set.
- Kokoro-FastAPI and the Kokoro model are third-party and are not bundled with
  Olano. They run in their own container under their own licenses.

## Steps

1. **Start the speech server.**

   ```bash
   docker run -d --name kestrel-kokoro -p 127.0.0.1:8880:8880 -e HF_HUB_OFFLINE=1 \
     ghcr.io/remsky/kokoro-fastapi-cpu:v0.10.0
   ```

   On 2026-12-10 that tag was the image
   `ghcr.io/remsky/kokoro-fastapi-cpu@sha256:f54c5960c2b9387f6349080a9944f8bc7e8cdb98a4ef9238cb0b0f9ff9795f44`;
   use that name instead of the tag to get exactly the same image. The server
   is ready when this answers `{"status":"healthy"}` (18 seconds in the
   sample):

   ```bash
   curl http://127.0.0.1:8880/health
   ```

   To hear it before Olano is involved:

   ```bash
   curl -sS -o hello.ogg -X POST http://127.0.0.1:8880/v1/audio/speech \
     -H 'Content-Type: application/json' \
     -d '{"model":"tts-1","input":"Good evening from Kestrel Walking Tours. This is a test of the voice.","voice":"af_heart","response_format":"opus"}'
   ```

   In the sample this returned 4.2 seconds of audio in 2.1 seconds.

2. **Point Olano's speech at it.** Open Config from the account menu (your name
   at the bottom-left of the sidebar, under **Administration**) and go to
   **Speech**. Set **Text-to-speech (voice replies)** to **Custom
   (self-hosted)**, fill in these fields, and press **Save**:

   | Field | Value |
   |---|---|
   | Endpoint URL | `http://localhost:8880/v1/audio/speech` (the full path: Olano posts to exactly this address) |
   | Model | `kokoro` |
   | Voice | `af_heart` |
   | Audio format | Opus / Ogg (voice bubbles) |
   | API key credential | leave it blank: the server needs no key |

   Leave **Speech-to-text (voice notes)** as it is: Kokoro speaks but does not
   transcribe. The play button beside **Voice** reads a short sample with these
   settings before you save. The same settings as a `config.yaml` block are in
   [speech-config.yaml](speech-config.yaml).

3. **Create the agent.** Press **New agent**, choose **Start from scratch**,
   name it Kestrel and create it. On its **Overview** tab, paste the system
   prompt from [agent.json5](agent.json5) (or paste the whole file into the
   **Config** tab, if the raw editor is enabled). An agent that existed before
   step 2 needs a **Restart**: the `text_to_speech` tool is added when an agent
   starts.

   Point 3 of that prompt names the file, `voice/<YYYY-MM-DD>-meeting-point.ogg`,
   which is saved in the agent's workspace, where the chat can show it.

4. **Give it the tour notes.** In **Files**, open the agent's `workspace`,
   create a folder `tours` and upload [tours/2026-12-11.md](tours/2026-12-11.md)
   into it, renamed to tomorrow's date (`YYYY-MM-DD.md`). Edit the notes for
   your own walk.

5. **Ask for the voice note.** In a chat with Kestrel:

   > Please record tomorrow's meeting-point voice note for the walking group.

   The agent checks the date, reads that day's notes, writes a script of 60 to
   90 words, calls `text_to_speech` and replies with the script and a `Saved:`
   line naming the new file in `voice/`. A file named on a `Saved:` line in the
   reply shows in the chat, and audio plays inline. In the sample the turn took
   25 seconds, 8 of them making the speech; the reply, the tool calls and the
   timings are in [sample-run.md](sample-run.md).

## Good to know

- **On 1.1.1, ask for an absolute path inside the workspace.** Up to 1.1.1,
  `text_to_speech` saves a relative `output_path` relative to the runtime's own
  working folder, not the agent's workspace. An earlier run of this sample on
  `cddf7af` (before the change) passed the relative path, the tool reported
  success, and the file was written outside the workspace, where the chat
  cannot show it. On 1.1.1, change point 3 of the prompt to ask for an
  absolute path inside the agent's workspace; from `c65ddcc` on, the relative
  path works as it is.
- **Name a Kokoro voice.** With **Voice** left blank (and no voice named by
  the agent in its call), Olano asks for `alloy`, and Kokoro-FastAPI v0.10.0
  maps that OpenAI name to `am_adam`, which the server's own voice list grades
  F+. `af_heart`, the server's default, is graded A.
  `curl http://127.0.0.1:8880/v1/audio/voices` lists all 72 voices with their
  grades, and the server has a web player at `http://localhost:8880/web/`.
- **Speed depends on free CPU.** On the 4-CPU machine used, the sample's
  25-second note took 8 seconds. Earlier the same day, with the machine shared
  with other work, one 4-second sentence took 2.1 seconds and a 28-second note
  took 33 seconds inside an agent's turn (41 seconds when repeated on a busier
  machine). On a small CPU box, expect anything from a third of the note's
  length to longer than it plays, depending on what else the box is doing.
- **Kokoro does not transcribe.** Kokoro-FastAPI has no speech-to-text endpoint
  (`/v1/audio/transcriptions` answers 404), so voice notes people send your
  agents need another **Speech-to-text** provider in the same section, or it
  stays off. That was not tested here.
- **`localhost` is the machine the Olano runtime runs on.** The Olano runtime
  makes the speech request itself. In the sample it ran directly on the same
  machine as the container. If your Olano runtime runs in Docker, `localhost`
  is its own container: use an address that container can reach instead (not
  tested here).
- **Keep the port private.** The server takes requests without a key, which is
  why the `docker run` above publishes it on `127.0.0.1` only.
- **No internet needed at run time.** The weights are in the image (the log
  says "Model files already exist and are valid"), and `HF_HUB_OFFLINE=1` stops
  the server checking Hugging Face when it starts.
- `kokoro`, `tts-1`, `tts-1-hd` and `gpt-4o-mini-tts` all pick the same Kokoro
  v1.0 model on this server.
- Olano sends at most the first 4,096 characters of a text to the speech
  server; a voice note is far shorter.
- **Opus / Ogg** is the format the Speech section labels "voice bubbles", for
  messaging channels. Channels were not tested here.

## About the sample

- Run on 2026-12-10 with Olano from source: `main` at `adcbe49` (after 1.1.1;
  the checkout was a working branch with the same files), on Linux with 4 CPUs
  and no GPU.
- Kokoro-FastAPI v0.10.0 (commit `f2a5270`), CPU image
  `ghcr.io/remsky/kokoro-fastapi-cpu:v0.10.0`, digest
  `sha256:f54c5960c2b9387f6349080a9944f8bc7e8cdb98a4ef9238cb0b0f9ff9795f44`
  (built 2026-11-08), which carries the Kokoro-82M v1.0 weights
  (`kokoro-v1_0.pth`, 327 MB). Kokoro-FastAPI is Apache-2.0, except the
  inference code adapted from StyleTTS2, which is MIT (as its README says); the
  Kokoro-82M weights are Apache-2.0.
- The agent's model was `openai:gpt-6-luna`.
- [sample-run.md](sample-run.md) holds the message, the tool calls, the reply,
  the server log for the speech and the timings. The voice note itself is not
  in this folder, which holds no audio: it is an Opus file in Ogg, 48 kHz mono,
  25.52 seconds and 452,248 bytes, and read back through speech-to-text it says
  the script.
- **What was and was not tested.** The speech server (step 1, all three commands),
  the speech settings and one agent turn (step 5) were run for real. The
  settings were written as the `config.yaml` block in
  [speech-config.yaml](speech-config.yaml), the agent as the
  [agent.json5](agent.json5) file in a throwaway Olano home with the notes
  file in its workspace, and the message was sent from a terminal on the Olano
  source checkout, not from the dashboard. The dashboard steps (the Speech
  form and its voice preview, New agent, Files, and the audio player in chat)
  follow the Olano user guide and were not clicked through. Two earlier runs
  the same day on `cddf7af`, before Olano saved relative paths in the
  workspace, are where the 1.1.1 advice in "Good to know" comes from; the
  sample is a third run on `adcbe49`, with the prompt as it is in this
  folder. Messaging channels, voice replies to incoming voice notes and the
  GPU image were not tested.
