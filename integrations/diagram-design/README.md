# Diagrams as images, with the diagram-design skill

[diagram-design](https://github.com/cathrynlavery/diagram-design) is a community
Agent Skill (MIT) that draws 54 kinds of diagram (architecture, sequence,
flowchart, org chart, quadrant, timeline and more) as one self-contained HTML
file with inline SVG. Olano loads Agent Skills as they are, and every Olano
agent has a built-in tool, `render_html_image`, that turns an HTML file into a
PNG. Together: ask an agent for a diagram and get an image you can send on any
channel.

![An Olano turn, drawn with diagram-design](olano-turn.png)

## What you need

- An Olano deployment and its AgentFather agent.
- The skill is third-party and is not bundled with Olano. It stays in its own
  repository under its own license.

## Steps

1. **Install the skill.** Copy the folder `skills/diagram-design` from the
   skill's repository into the `skills/` folder of your Olano home, so that
   it sits at `~/.olano/skills/diagram-design/SKILL.md`:

   ```bash
   git clone --depth 1 https://github.com/cathrynlavery/diagram-design /tmp/diagram-design
   cp -r /tmp/diagram-design/skills/diagram-design ~/.olano/skills/
   ```

   A tool that lets AgentFather do this from a chat ("install the skill from
   this GitHub repository"), check the license and record the source is in
   development and not yet in a released Olano. The sample below was installed
   with that tool; the result on disk is the same folder.

2. **Restart the agent** so it discovers the new skill (ask AgentFather, or use
   the agent's page in the dashboard).

3. **Ask for a diagram.**

   > Draw an architecture diagram of how a message becomes a reply: person, channel, agent runner, tools, saved state. Send it as an image.

   The agent reads the skill, writes one `.html` file in its workspace, calls
   `render_html_image` on it and names the PNG in its reply, which shows as an
   image in the dashboard and is attached on a messenger.

## Good to know

- The skill ships its own PNG export script, which needs Playwright inside the
  agent's sandbox. Olano's sandbox does not carry it; `render_html_image` does
  the same job, so tell the agent to use that if it tries the script first.
- On first use the skill asks whether to match your brand colours. Answer, or
  say "keep the defaults".
- The diagram loads its fonts from Google Fonts when it renders. Without
  internet access it falls back to system fonts.

## About the sample

`olano-turn.html` was made on 2026-12-09 by adapting the skill's architecture
template (skill version 2.6, commit `28471cd`) and `olano-turn.png` is that
file rendered by Olano's `render_html_image` at 1100 px wide. The run used
Olano 1.1.1 plus the installer under development.
