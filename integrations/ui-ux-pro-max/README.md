# A landing page designed with the ui-ux-pro-max skill, published with Olano Pages

[ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) is a
community Agent Skill (MIT) of design knowledge. Its Python script searches the
skill's own tables of UI styles, colour palettes, font pairings, landing-page
patterns and UX rules, and returns a recommended design system for a product,
with a checklist to run before delivery. Olano Pages serves a folder from an
agent's workspace at `/pages/<slug>/` on your deployment, behind a viewer
password that only you set. Together: describe a small business in a chat and
get a one-page site at an address on your own deployment, in about a minute,
with nothing to build or host elsewhere.

![The page the agent designed, at desktop width](skill-desktop.webp)

*The page the agent made for a made-up pottery studio, screenshotted at 1440
pixels wide through Olano Pages.*

## What you need

- An Olano deployment and its AgentFather agent, with a shell (in step 2 it
  clones the skill's repository with git).
- An agent with a shell that has Python 3: the skill's search script uses
  only the standard library. The sample's agent ran on the host (a
  `local_shell` backend, see [agent.json5](agent.json5)).
- The Pages tools (`pages_start` and six others). They are not on an agent
  by default; step 3 shows how the sample's agent got them.
- A model key, by name. The sample used `openai:gpt-6-luna` with
  `OPENAI_API_KEY`.
- The skill is third-party and is not bundled with Olano. It stays in its own
  repository under its own license.

## Steps

1. **Ask AgentFather for the skill.** In a chat with AgentFather:

   > Install the ui-ux-pro-max skill from github.com/nextlevelbuilder/ui-ux-pro-max-skill for every agent.

   In the sample AgentFather answered that the repository "doesn't contain a
   skill named ui-ux-pro-max" and offered the six other design skills it
   found. The skill is there, but in a hidden folder
   (`.claude/skills/ui-ux-pro-max`), and Olano's repository installer skips
   hidden folders and refuses a path that goes through one.

2. **Tell it where the skill is.** In the same chat:

   > It is there, in the hidden folder .claude/skills/ui-ux-pro-max. Clone the repository into your workspace, check out commit 95b29e8, and install that folder for every agent with olano_install_skill.

   AgentFather clones the repository, checks out that commit, reads the
   skill and its license (MIT), asks you to approve, and installs the folder
   for every agent (89 files, 3.8 MB). This route does not record where the
   skill came from, so note the commit yourself.

   On Olano's `main` from `bd0cfad` (olano PR #66), steps 1 and 2 are one
   step: the installer finds skills under `.claude/skills/`, so ask
   AgentFather to install `ui-ux-pro-max` from the repository, optionally at
   commit `95b29e8302d486bb41278b3e0d3602637d7e059a`, and it records the
   source and commit itself. The repository holds two skills named
   `ui-styling`; name that one by its path if you want it. The sample ran
   before that change.

3. **Ask for the page in plain words.** Make the agent from
   [agent.json5](agent.json5) after step 2 (or restart it, so it discovers
   the skill), then:

   > Design a one-page landing page for Hollowmere Ceramics, a small pottery studio, and publish it as a page. We sell wheel-throwing classes: a 2-hour taster for £45, and a 4-week beginners' course, one evening a week, for £180. Clay, glazes and two firings are included, and a class is six people at most. The main button says "Book a taster" and goes to a section that says booking opens on 6 January.

   The agent reads the skill, runs its search script for a design system
   ([design-system.txt](design-system.txt)) and writes one HTML file. The
   sample's agent had no Pages tools yet: it looked for a way to publish,
   found Olano's Pages toolkit, added it to itself and replied that
   publishing needs a restart (45 seconds from message to reply). To skip
   that, list the seven `pages_*` tools in the agent's config before you ask,
   as the control agent below did ([agent-no-skill.json5](agent-no-skill.json5)
   has the list); it published in the same turn.

4. **Restart the agent and say "Publish it."** In the sample the agent then
   checked that the address was free and published the folder at
   `/pages/hollowmere-ceramics/`, 7 seconds from message to reply. The
   restart here was a fresh start of the agent's process; restarting from
   the dashboard or with the agent's own restart tool was not tried.

5. **Set the viewer password and open the page.** On the agent's **Pages**
   tab, set the viewer password (a username, and a password of at least 8
   characters). Until then the page answers `503`. Open
   `/pages/hollowmere-ceramics/` on your deployment and sign in. In the sample
   the password was saved through the same function the tab saves through,
   not by clicking the tab, and the page answered `401` without it and `200`
   with it.

## With the skill and without it

The control is the same agent, the same model and the same message, with the
skill switched off (`disabled_skills: ["ui-ux-pro-max"]`). One run each, so
part of any difference is chance.

| With ui-ux-pro-max | Without |
|---|---|
| <img src="skill-phone.webp" width="260" alt="The page with the skill, at 390 pixels wide"> | <img src="no-skill-phone.webp" width="260" alt="The page without the skill, at 390 pixels wide"> |

At desktop width without the skill: [no-skill-desktop.webp](no-skill-desktop.webp).

| | With ui-ux-pro-max | Without |
|---|---|---|
| Design step | Ran the skill's search for a design system | None |
| Visible keyboard focus (`:focus-visible`) | Yes | No |
| Honours "reduce motion" in the browser | Yes | No |
| Side margin on a 390-pixel phone | 18 px | None: the heading and first paragraph touch the screen edges |
| Picture in the first screen | Inline SVG vase, with a label for screen readers | Vase drawn in CSS, hidden from screen readers; its caption is pale on pale green |
| Size | 8,124 bytes | 6,327 bytes |

The skill's recommendation itself was not followed: it proposed a
"Motion-Driven" style, a black and white palette and Archivo with Space
Grotesk from Google Fonts. The agent took the checklist items (focus states,
reduced motion, short hover transitions) and chose its own warm colours and
system fonts. If you want the recommendation applied, say so; that was not
tried here.

## Good to know

- **Long dashes in the page text came out as hyphens.** The agents wrote
  their HTML through a shell command, and Olano's host shell turned every long
  dash in the command into a plain hyphen: the page reads "yourself-and an
  appetite", and both page titles have a hyphen where the agents wrote a long
  dash. This came from Olano, not from the skill, and is fixed on `main` from
  `2931abb` (olano PR #67): the host shell keeps the text as written.
- **Page addresses are shared by the whole deployment.** The control agent's
  first choice, `hollowmere-ceramics`, was already taken by the first agent;
  it checked and used `hollowmere-ceramics-studio` instead.
- **Agents cannot see or set the viewer password.** The Pages tools say so,
  and both agents pointed to the Pages tab.
- **Nothing loads from outside.** Neither page uses web fonts, scripts or
  image files, so it renders the same without internet access. The skill had
  suggested Google Fonts; the agent did not use them.
- **Words on the page.** Prices, class lengths, what is included, the group
  size and the 6 January date are from the message. Headlines such as "Find
  your centre in clay." and "Ready to get muddy?" (on the page made with the
  skill) are the agents' own. Neither
  page shows an address, phone number, review or photo, as the system prompt
  asks.

## About the sample

- Run on 2026-12-10 on Olano 1.1.1 plus six commits: the files of `main` at
  `cddf7af`. (The run used the branch that became that commit, at `f9600f6`;
  the two have identical files.) Self-hosted on Linux; the
  agents' shells ran on the host.
- ui-ux-pro-max at commit `95b29e8` (2026-12-10), 147 commits after the
  newest tag, `v2.15.0` (its `skill.json` still says 2.15.0). Model
  `openai:gpt-6-luna`. Screenshots with Playwright 1.56.0 (Chromium
  158) at device scale factor 1.
- [hollowmere-ceramics.html](hollowmere-ceramics.html) and
  [hollowmere-ceramics-no-skill.html](hollowmere-ceramics-no-skill.html) are
  the pages as the agents wrote them, unchanged.
- [design-system.txt](design-system.txt) is the output of the skill's search
  script exactly as the agent received it, taken from the agent's saved
  conversation state. Running the same command by hand gave identical text.
- [run.md](run.md) is the three conversations, trimmed: every message, every
  tool call and every reply.
- **What was and was not tested.** All five steps ran for real, as one-shot
  agent turns from a terminal, which drive the same agents and tools as a
  dashboard chat; there, AgentFather's clone and install were approved
  automatically. The throwaway Olano home had not yet been through a runtime
  start, which is what copies Olano's own skills into place, so the agents had
  only the community skill: AgentFather ran without its playbooks, and neither
  web agent had Olano's built-in `frontend-design` skill, which an agent on a
  running deployment also has. Not tested: the dashboard's Pages tab itself,
  restarting from the dashboard, and an agent in Olano's sandbox.
