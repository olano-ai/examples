# Weekly SEO and AI-search checks, with the claude-seo skills

[claude-seo](https://github.com/AgriciDaniel/claude-seo) (MIT) is a community
set of Agent Skills for auditing a website, written as a plugin for Claude
Code: technical SEO (crawlability, robots.txt, sitemaps), structured data,
images, content quality, local SEO, and "AI search" readiness (whether AI
assistants can read and cite a site, including its `llms.txt`). Olano installs
the skills from GitHub through AgentFather. An agent that has them checks a
site, explains the top fixes in plain words, writes a full report with the
evidence, and can repeat the check every week on the scheduler. In the sample,
the agent of a made-up flower shop audits a small test site that has six
planted problems, then books itself a Monday audit.

Why it is useful:

- **Plain words for a busy owner.** The agent puts the most important fix
  first and says how to check that each fix worked.
- **Evidence, not guesses.** Each finding names the status code, size or page
  it came from, and the report lists what it could not check.
- **It comes back every week.** A scheduled task repeats the audit and writes
  a new dated report, so a broken link or a heavy new image does not sit
  unnoticed.

## What you need

- An Olano deployment and its AgentFather agent. The skill installer used in
  step 2 is on Olano's `main` branch (install from source to get it; it is not
  in a packaged release as of 2026-12-10).
- An agent with a shell that has `curl`. The sample's agent ran on a
  self-hosted Olano with its shell on the same machine as the test site.
- A website that shell can reach. To try it out, the small test site in
  [test-site/](test-site/) and Python 3 to serve it.
- A chat model for the agent. The sample used `openai:gpt-6-luna`, with
  `OPENAI_API_KEY` set.
- The skills are third-party and are not bundled with Olano. They stay in their
  own repository under its MIT license.

## Steps

1. **Create the agent.** Press **New agent**, choose **Start from scratch**,
   name it Juniper and create it. On its **Overview** tab, paste the system
   prompt from [agent.json5](agent.json5) (or paste the whole file into the
   **Config** tab, if the raw editor is enabled). The prompt tells the agent
   that claude-seo's own Python tools are not installed (see "Good to know"),
   so it follows the skills' checklists and fetches the evidence itself with
   `curl`.

2. **Install the skills.** In a chat with AgentFather:

   > Install the claude-seo skills from github.com/AgriciDaniel/claude-seo at tag v2.7.1 for the juniper agent: seo, seo-audit, seo-technical, seo-schema, seo-images, seo-content, seo-geo, seo-agentic, seo-local, seo-sitemap and seo-page.

   AgentFather lists what the repository holds, reports the license (MIT) and
   asks an administrator to approve the install. In the sample it installed the
   11 named skills for that one agent, 51 files and about 355 KB, each
   recording the repository, tag, commit and license it came from. The
   repository holds 40 skill folders, and the installer asks you to name the
   ones you want from a repository with more than one.

3. **Restart Juniper** from its page, so it discovers the new skills.

4. **(Optional) Serve the test site** from a copy of this folder:

   ```bash
   python3 make_hero_image.py test-site/images/hero-peonies.png
   python3 -m http.server 8471 --bind 127.0.0.1 --directory test-site
   ```

   The first command writes the site's 6.5 MB hero image, which is left out of
   this folder because of its size (the script writes the same bytes every
   time). The planted problems: a page with no meta description, no structured
   data anywhere, a link to a page that does not exist, no `llms.txt`, and that
   heavy hero image, which also has no `alt` text.

5. **Ask for the audit.** In a chat with Juniper:

   > Audit my site at http://localhost:8471 and give me the top fixes.

   The agent reads the `seo-audit` skill, fetches the pages, `robots.txt`,
   `sitemap.xml`, `llms.txt`, a missing page and the images with `curl`, writes
   `audits/localhost-<date>/REPORT.md` in its workspace and answers with the
   top fixes. In the sample that took 41 seconds and 10 tool calls. The reply
   is in [sample-reply.md](sample-reply.md) and the report in
   [sample-report.md](sample-report.md); between them they name all six
   planted problems.

6. **Make it weekly.**

   > Please run this audit for me every Monday at 8am UK time.

   The agent saved a scheduled task with the schedule `0 8 * * 1` in
   `Europe/London`; the scheduler tool confirmed "Runs on: Mon". The task is
   listed on the **Scheduler** tab, where you can edit it, pause it, or run it
   once now to test it. To see exactly what it will run:

   > Show me that weekly task exactly as it is saved, including the prompt it will run.

   Both answers, with the tool results, are in
   [sample-schedule.md](sample-schedule.md). When the task runs, its answer is
   kept in the task's run history and in that run's conversation in the chat
   list.

## Good to know

- **Only the skills' instructions are installed.** Olano's installer copies each
  skill folder: its `SKILL.md` and reference files. claude-seo also ships, as
  part of its Claude Code plugin, Python tools behind a `scripts/claude-seo`
  launcher (with their own setup step), 20 subagents, a crawler, a 0 to 100
  scoring model and PDF, HTML and spreadsheet report builders. None of those is
  installed. That is why the prompt tells the agent to gather the evidence
  itself, and why the sample's report is a lighter audit: Markdown, no score,
  only the pages it fetched, and no speed measurements. The report says which
  checks it could not make. Running the plugin's own tools on Olano was not
  tried.
- **The reply is the top of the report.** In the sample the chat reply named
  four fixes; the report named six, with an evidence table and the order to
  do them in. The missing `alt` text and the missing structured data were only
  in the report.
- **Name a tag, not a commit.** On the Olano commit tested, the installer passes
  the version you name to `git clone --branch`, which accepts branch and tag
  names only. Asking for the commit
  `f317970ffd379e0ace12876190f6d08695323f64` failed with "Remote branch ... not
  found in upstream origin"; the tag `v2.7.1` is that same commit. On Olano's
  `main` from `bd0cfad` (olano PR #66) a full 40-character commit works too,
  and the installer records it; a short commit id is refused.
- **`localhost` is wherever the agent's shell runs.** If your agent's shell runs
  in a sandbox container, `localhost` is that container, not your computer:
  give it your public address instead. That case, and auditing a public site,
  were not tested here.
- **Pick the skills you need.** Many of the 40 are written for paid or
  signed-in services (DataForSEO, Ahrefs, Google Search Console and Analytics,
  Bing Webmaster, PostHog, Shopify and others). The sample installed 11 core
  skills and left those out.
- **These are third-party instructions for an agent with a shell.** Read what a
  skill tells the agent to do before giving it to an agent that holds sensitive
  connections.
- **Each weekly run is a full agent turn.** The sample audit used 369,647 input
  tokens and 2,857 output tokens on `openai:gpt-6-luna`.
- The test site's email address ends in `.example`, a domain reserved for
  examples. The agent flagged it as something to check and said it may only be
  preview data.

## About the sample

- Run on 2026-12-10 with Olano from source: `main` at `cddf7af` (after 1.1.1;
  the checkout was a working branch with the same files). The skill installer
  is on `main` only, not in a packaged release.
- claude-seo v2.7.1 (commit `f317970`, 2026-12-01), MIT. Installed skills:
  `seo`, `seo-audit`, `seo-technical`, `seo-schema`, `seo-images`,
  `seo-content`, `seo-geo`, `seo-agentic`, `seo-local`, `seo-sitemap` and
  `seo-page`.
- The agent's model was `openai:gpt-6-luna`. Timings: install 19 seconds,
  audit 41 seconds, scheduling 13 seconds, reading the task back 10 seconds.
- [sample-reply.md](sample-reply.md): the audit message, the agent's tool
  calls, its reply, and how the findings compare with the planted problems.
  [sample-report.md](sample-report.md): the report file the agent wrote (6.1
  KB), as written apart from one punctuation mark in its title.
  [sample-schedule.md](sample-schedule.md): the two scheduling turns with the
  scheduler tools' results.
- **What was and was not tested.** The install (step 2), the audit (step 5)
  and the scheduling (step 6, both messages) were run for real, in that order,
  with the agent created as the [agent.json5](agent.json5) file in a throwaway
  Olano home and the test site served as in step 4. The messages were sent from
  a terminal on the Olano source checkout, not from the dashboard; that runner
  approves AgentFather's install by itself, so the approval card was not seen,
  and it allows only the shell commands it is given (the agent's `curl`
  commands were allowed; one `python` command was refused and the agent used
  `curl` instead). The dashboard steps (New agent, the approval card, Restart,
  the Scheduler tab) follow the Olano user guide and were not clicked through.
  The weekly task was saved and read back but has not run: no Monday was
  waited for, and its next run (Monday 2026-12-14 08:00 UK time) was worked
  out from its schedule, since the Olano runtime server was not running. A
  public website, a sandboxed agent and claude-seo's own scripts were not
  tested.
