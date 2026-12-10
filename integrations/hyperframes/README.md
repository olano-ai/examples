# Promo videos from a short brief, with HyperFrames

[HyperFrames](https://github.com/heygen-com/hyperframes) is HeyGen's
open-source video framework (Apache-2.0). A video is an HTML page: timed
elements and a GSAP animation timeline. Its command-line tool checks the page
for problems a viewer would see, takes review snapshots and renders the page to
MP4 with a headless Chromium and FFmpeg. The project ships its own Agent Skills,
so an Olano agent with a shell can take a few lines of brief in a chat and hand
back a rendered video: a seasonal offer, a new opening time or a price change
for a small shop, without a video editor. The render runs on the agent's own
machine; in the sample the only paid service was the model.

![Four frames of the sample video](contact-sheet.webp)

*Frames at 1.5, 4, 7 and 10.5 seconds of the 12-second, 1080x1920 MP4 the
agent rendered for a made-up bike repair shop, extracted with FFmpeg. The video
itself is not in this folder.*

## What you need

- An Olano deployment and its AgentFather agent. The skill installer used in
  step 1 is on Olano's `main` branch (install from source to get it; it is not
  in a packaged release yet).
- An agent with a shell that has Node.js 22.19 or newer (the version
  HyperFrames' README asks for) with npm, FFmpeg, and a Chromium for the
  renderer. The skill runs the CLI with `npx`, so npm must be able to download
  the `hyperframes` package.
- For the browser, the sample set `HYPERFRAMES_BROWSER_PATH` to Playwright's
  Chromium headless shell in the environment the Olano runtime started with,
  and the agent's shell inherited it. Without that variable the CLI downloads
  its own pinned browser on first use; that was not tested here.
- The sample ran on a self-hosted Olano where the agent's shell runs on the
  host (a `local_shell` backend). Olano's sandbox image has Node.js 24 and
  FFmpeg but no Chromium; an agent in the sandbox was not tested.
- A model key, by name. The sample used `openai:gpt-6-luna` with
  `OPENAI_API_KEY`.
- HyperFrames is third-party and is not bundled with Olano. It stays in its own
  repository under its own license.

## Steps

1. **Install the skills.** In a chat with AgentFather:

   > Install the hyperframes and hyperframes-cli skills from github.com/heygen-com/hyperframes at tag v0.10.30 for every agent.

   AgentFather lists the repository at that tag, reports the license
   (Apache-2.0), asks you to approve, and installs the two skills (101 files,
   1.4 MB) with a record of the repository, tag and commit. Naming the tag pins
   the skills to a release. The listing also shows HyperFrames' catalogue
   blocks as if they were skills; you only need these two.

2. **Make the agent.** The sample agent is [agent.json5](agent.json5): a shell
   in its own workspace, the model, and a short system prompt. Two lines of
   that prompt matter. A render took 28 to 35 seconds in the sample, and Olano
   stops a shell command after 30 seconds unless the agent asks for longer, so
   the prompt tells it to give the render a 600-second timeout. And it asks for
   the MP4's path in the reply. Create the agent after step 1, or restart it,
   so it discovers the skills.

3. **Ask for the video in plain words.**

   > Make a 12-second vertical promo video (1080x1920, for Instagram and TikTok) for Ferngate Cycles, our neighbourhood bike repair shop. The offer: a winter tune-up for $49 (usually $65) until 31 January. Brakes adjusted, gears indexed, chain cleaned and oiled, tyres checked, ready the same day. End on "Book at the counter. Ferngate Cycles". Colours: deep green and warm cream. No voiceover and no music. Use HyperFrames, work without stops, skip the usage note, and render the MP4.

   The agent reads the skill and its guide to vertical clips, checks the
   machine with the CLI's `doctor`, makes a project with `init`, writes one
   `index.html` with four timed cards, runs `check`, takes review snapshots and
   renders. In the sample it took 2 minutes 8 seconds from message to reply,
   and the reply named the file on a `Saved:` line. [run.md](run.md) lists
   every command it ran.

4. **Watch it, and ask for fixes in plain words.** In the first render the
   first two cards were on screen together at about 2.4 seconds and the text
   could not be read. HyperFrames' `check` had warned about it
   (`content_overlap`, at all three changes of card), and the agent rendered
   anyway. One more message fixed it:

   > At about 2.4 seconds the first two cards overlap and the text is unreadable; the check warned about it. Fix every check warning that affects what a viewer sees, then render the MP4 again.

   The agent shortened each card so it ends as the next begins, ran `check`
   again (no layout warnings left) and rendered again, 1 minute 16 seconds from
   message to reply.

   ![The same moment before and after the fix](overlap-before-after.webp)

## Good to know

- **The check finds more than the agent acts on.** In the sample the agent
  rendered with eight overlap warnings open and did not open the 38 review
  snapshots it had taken. Asking it to fix every warning a viewer would see
  before it renders (in the message, or in its system prompt) saves a round.
- **Pinning the CLI.** The skill runs the CLI through its own launcher, which
  asks `npx` for HyperFrames 0.10.17 or newer unless it is given
  `--cli-version`. The sample's system prompt asked for `--cli-version 0.10.30`
  and the agent left it out; every command still ran 0.10.30, the newest
  release that day. The project made by `init` pins `hyperframes@0.10.30` in
  its `package.json`.
- **The usage note.** The skill tells the agent to say, before its first
  command, that it will send HyperFrames a usage note (linked to your
  HyperFrames account if you are signed in), and to send it unless you say no;
  after a render it also sends a rating. The sample's message said "skip the
  usage note", and the agent sent neither.
- **Words on screen.** Every price, date and service in the video is from the
  brief. The agent added two lines of its own: "A smoother ride starts here."
  and "Keep winter rolling". If the copy must be exact, say "use only these
  words".
- **More skills in the same repository.** `hyperframes-registry` (ready-made
  blocks and components) and `media-use` (music, sound and footage) are there
  too. The sample installed only the two that a silent video of text needs.
- **A preview server stays up.** `preview --background` starts HyperFrames
  Studio on a local port (3002 in the sample) and leaves it running after the
  turn; the CLI prints the command that stops it. In the sample it was stopped
  by hand afterwards.
- **Approvals.** Under the `safe` and `production` security profiles each
  shell command waits for your approval. The first turn ran six shell
  commands, the second three.

## About the sample

- Run on 2026-12-10 on Olano 1.1.1 plus six commits: the files of `main` at
  `cddf7af`. (The run used the branch that became that commit, at `f9600f6`;
  the two have identical files.) Self-hosted on Linux; the
  agent's shell ran on the host.
- HyperFrames CLI 0.10.30 (npm `hyperframes`); the `hyperframes` and
  `hyperframes-cli` skills from tag `v0.10.30` (commit `8ac3e97`). Node.js
  22.23.5, FFmpeg 6.1.1, Chromium headless shell 158.0.8127.88 (Playwright's
  build), model `openai:gpt-6-luna`.
- [ferngate-promo.html](ferngate-promo.html) is the composition the agent
  wrote, after the fix in step 4, unchanged (one line, as the agent wrote it).
- [contact-sheet.webp](contact-sheet.webp) and
  [overlap-before-after.webp](overlap-before-after.webp) are frames taken from
  the two renders with FFmpeg. The final MP4 is 12.0 seconds, 1080x1920, 30
  fps, H.264, with no audio track, 827 KB.
- [run.md](run.md) is the conversation, trimmed: both messages, every command
  the agent ran, the check and render results and both replies.
- **What was and was not tested.** All four steps ran for real. Step 1 ran as
  a chat with AgentFather in a second, throwaway Olano home; the video agent
  used an identical install of the same commit made a few minutes earlier by
  calling the same installer tool directly. The chats ran as one-shot turns
  from a terminal, which drive the same agent and tools as a dashboard chat;
  there, the install and the shell commands were approved automatically, so
  the approval cards were not seen. The throwaway Olano homes had never been
  through a runtime start, which is what copies Olano's own skills into place,
  so the agents had only the skills from step 1 and AgentFather ran without
  its playbooks. Not tested: an agent in Olano's sandbox,
  letting the CLI download its own browser, and playing the video in the
  dashboard.
