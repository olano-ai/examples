<!-- Real output from the sample run on 2026-12-10, copied from the conversation's transcript and the speech server's log. Paths are shortened: <workspace> stands for the agent's workspace folder in the throwaway Olano home used for the run. -->

# Sample run: tomorrow's meeting-point voice note

The agent had [agent.json5](agent.json5) as its configuration and
[tours/2026-12-11.md](tours/2026-12-11.md) in its workspace. The run was on
Thursday 10 December 2026, so "tomorrow" was Friday 11 December.

## The message

> Please record tomorrow's meeting-point voice note for the walking group.

## What the agent did, in order

1. `get_current_time`, which returned `UTC: 2026-12-10 10:00:51 UTC`.
2. `execute` with `sed -n '1,120p' <workspace>/tours/2026-12-11.md`. Refused:
   the runner used for the sample allows no shell commands unless they are
   listed. The agent went on with its file tools.
3. `ls` on `<workspace>/tours`, which listed the one notes file.
4. `read_file` on `<workspace>/tours/2026-12-11.md`, which returned the 8
   lines of notes.
5. `text_to_speech` with the script below and the relative
   `output_path: voice/2026-12-11-meeting-point.ogg`, which returned:

   ```text
   Speech saved to <workspace>/voice/2026-12-11-meeting-point.ogg (452,248 bytes)
   ```

   The relative path was saved in the agent's workspace, where the chat can
   show it.

## The reply

```text
Hello, and welcome to tomorrow’s Old Town Highlights walk. We’ll meet at ten o’clock by the kestrel weathervane in Corn Market Square, at the foot of the old Exchange steps. Your guide, Ruth, will be easy to spot in her green Kestrel jacket, holding a yellow flag. We’ll start under the Exchange arcade, so you can stay out of the rain. Please bring a waterproof and shoes with good grip; the cobbles on Weaver’s Lane may be slippery.

Saved: <workspace>/voice/2026-12-11-meeting-point.ogg
```

The script is 78 words (434 characters). It leaves out some of the notes: how
long the walk lasts, the forecast (light rain until about eleven, then dry and
cold) and where the walk finishes.

## The audio

- Opus in an Ogg file, 48 kHz, mono, 25.52 seconds, 452,248 bytes. It is not
  in this folder, which holds no audio files.
- Read back through speech-to-text (OpenAI `gpt-4o-mini-transcribe`, through
  Olano's speech layer), the file says the script, with numerals and a few
  spellings written differently:

  ```text
  Hello, and welcome to tomorrow's Old Town Highlights walk. We'll meet at 10 o'clock by the Kestrel weather vane in Cornmarket Square, at the foot of the old Exchange steps. Your guide, Ruth, will be easy to spot in her green kestrel jacket, holding a yellow flag. We'll start under the Exchange arcade, so you can stay out of the rain. Please bring a waterproof and shoes with good grip; the cobbles on Weaver's Lane may be slippery.
  ```

## The speech server's log for that call

Kokoro-FastAPI split the script into three chunks and made them one after the
other (timestamps are UTC):

```text
10:01:02 AM | INFO     | text_processor:295 | Starting smart split for 434 chars
10:01:02 AM | INFO     | text_processor:334 | Yielding chunk 1: 'Hello, and welcome to tomorrow's Old Town Highligh...' (184 tokens)
10:01:05 AM | INFO     | text_processor:334 | Yielding chunk 2: 'Your guide, Ruth, will be easy to spot in her gree...' (177 tokens)
10:01:08 AM | INFO     | text_processor:334 | Yielding chunk 3: 'Please bring a waterproof and shoes with good grip...' (102 tokens)
10:01:10 AM | DEBUG    | text_processor:354 | Synthesis completed in 8106.84ms, produced 3 chunks (including pauses)
INFO:     172.17.0.1:52132 - "POST /v1/audio/speech HTTP/1.1" 200 OK
```

## Timings

On a Linux machine with 4 CPUs and no GPU. The first three rows are from this
run; the last three from an earlier run the same day on the same machine,
which was busier then (load average about 8).

| What | Time |
|---|---|
| The turn, message in to reply out (the transcript's timestamps) | 24.6 s |
| The whole command, including starting Olano and building the agent | 29.8 s |
| Making the speech (the server's own figure, above) | 8.1 s for 25.52 s of audio |
| An earlier 28-second note made inside an agent's turn, on the busier machine | 33.2 s |
| One test sentence with `curl`, 69 characters | 2.1 s for 4.2 s of audio |
| Container start to `{"status":"healthy"}`, and pulling the image (4.87 GB) | 18 s and 43 s |

The turn used 142,656 input tokens and 559 output tokens on
`openai:gpt-6-luna`. The speech itself bills nothing.
