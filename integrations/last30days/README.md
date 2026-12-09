# What was said this month, with the last30days skill

[last30days](https://github.com/mvanhorn/last30days-skill) is a community Agent
Skill (MIT) that researches a topic over the last 30 days. It searches public
places where people talk (the skill lists Reddit, Hacker News, YouTube, GitHub,
Polymarket and the web among its sources), reads what it finds, including video
transcripts, and hands the agent ranked evidence: every item with its date, its
source, its link and a score, plus a note on what it could not reach. An Olano
agent that has the skill turns that into a short brief, in the dashboard or on
any chat channel, and can repeat it on a schedule.

Why it is useful:

- **It is current.** A model answers from what it learned when it was trained.
  The skill reads what was published in the last 30 days, on the day you ask.
- **It is checkable.** Every point comes with a date and a link, so you can open
  the source instead of taking the answer on trust.
- **It says how strong the evidence is.** A plain search returns links. This
  ranks them, counts them, and prints warnings such as "Recent evidence is
  thin: only 8 of 18 dated items are from the last 7 days", so the agent can
  tell you how far to trust its own brief.
- **It remembers.** Each run is saved; a later run on a related topic shows
  what you researched before.

Three ways to use it, all in the sample below: what customers are being told
about a product (coffee subscriptions), what is happening in a market before a
pricing decision (coffee bean prices), and a weekly brief on a schedule.

## What you need

- An Olano deployment and its AgentFather agent. The skill installer used in
  step 1 is on Olano's `main` branch (install from source to get it; it is not
  in a packaged release yet).
- An agent with a shell in its sandbox, with Python 3 (the sandbox has it).
- `yt-dlp` in that sandbox for the YouTube source (`pip install yt-dlp`).
- Optional keys, by name, in the agent's vault: `PERPLEXITY_API_KEY` for the
  web source used in the sample (paid, and switched on with
  `INCLUDE_SOURCES=perplexity`). The skill's own
  [configuration guide](https://github.com/mvanhorn/last30days-skill/blob/main/CONFIGURATION.md)
  lists every source and the key each one takes; Reddit, Hacker News, GitHub,
  Polymarket and YouTube need none.
- The skill is third-party and is not bundled with Olano. It stays in its own
  repository under its own license, and its scripts run in the agent's sandbox.

## Steps

1. **Install the skill.** In a chat with AgentFather:

   > Install the last30days skill from github.com/mvanhorn/last30days-skill

   AgentFather reads the repository, reports the skill and its license (MIT),
   and asks you to approve. The install copies 209 files (about 20 MB) and
   records the repository and commit.

2. **Restart the agent** that will use it, so it discovers the skill.

3. **Ask a question in plain words.**

   > What are people saying about coffee subscriptions in the last 30 days?

   The agent reads the skill, writes a small plan file (which sources, which
   search words; [coffee-subscriptions-plan.json](coffee-subscriptions-plan.json)
   is the one from the sample) and runs the skill's script:

   ```bash
   python3 ~/.olano/skills/last30days/scripts/last30days.py "specialty coffee subscriptions" \
     --plan research/coffee-subscriptions-plan.json \
     --search youtube,github,perplexity --emit md --save-dir research
   ```

   A run takes about a minute and a half. The agent then writes the brief from
   the evidence. Ask it to keep the dates and links, and to say how thin the
   evidence is.

4. **Ask a second kind of question**, for example a market one:

   > And what is happening with coffee bean prices?

   ([coffee-bean-prices-plan.json](coffee-bean-prices-plan.json), with
   `--search youtube,perplexity`.)

5. **Make it weekly.**

   > Send me both as a short brief every Monday at 8.

   The agent saves a scheduled task; it appears on the Scheduler tab, where you
   can change or pause it.

## Good to know

- **Sources depend on where the agent runs.** Some sites refuse requests from
  data-centre addresses or ask for a sign-in. The skill reports this instead of
  hiding it ("A failed source is not evidence of no discussion"), and its
  `doctor` command says what to fix. In the sample, YouTube was partly refused
  and the output says so.
- **Leave `--search` out** to let the skill use every source it can reach. The
  sample names the sources because the machine it ran on could reach only
  those.
- **The evidence is internet text.** The skill marks it as untrusted, and Olano
  agents treat tool output as data, not instructions. Still, read the links
  before acting on a brief.
- The paid web source bills your own key on every run. A weekly schedule with
  two questions is two runs a week.
- Small topics return small evidence. The coffee subscription run found videos
  with 129 views in total; the honest brief says that.

## About the sample

- Run on 2026-12-09 with last30days v4.9.0 (commit `7b4eb89`), installed with
  the installer on Olano `main` (after 1.1.1).
- [coffee-subscriptions-output.md](coffee-subscriptions-output.md): 6 YouTube
  videos (3 with transcripts) and 12 web results, in 84 seconds.
- [coffee-bean-prices-output.md](coffee-bean-prices-output.md): 8 YouTube
  videos (5 with transcripts) and 12 web results, in 87 seconds.
- Both files are trimmed: the quoted evidence text and transcript highlights
  are left out; titles, dates, sources, links, statistics and coverage notes
  are as printed.
- **What was and was not tested.** The install (step 1) and both research runs
  (the commands in steps 3 and 4, with these plan files) were run for real. The
  runs were made by hand, on a machine that could reach YouTube, GitHub and the
  Perplexity API but not Reddit, Hacker News or Polymarket, so those sources
  are untested here. An agent choosing its own plan with a live model, and the
  weekly task firing (step 5; saving the task was tested), were not run end to
  end.
