# Olano examples

A community collection of things people have built with
[Olano](https://github.com/olano-ai/olano), the open-source runtime for AI
agents: agents, integrations, MCP servers, API recipes and demos you can run
yourself and learn from.

**Built something with Olano? Share it here.** A small, working example helps
the next person get started faster than any documentation can, and you get
credit for it. See [CONTRIBUTING.md](CONTRIBUTING.md); a first example can be
one folder with one README.

## What you will find

| Folder | What it holds |
|---|---|
| [`agents/`](agents) | Agents worth copying: a config, its prompt files, and what it is good at |
| [`integrations/`](integrations) | Olano working with another open-source project, such as an Agent Skill or a tool |
| [`mcp/`](mcp) | MCP servers connected to an agent: public ones, local ones, unusual ones, and what to ask once they are connected |
| [`apis/`](apis) | Recipes for calling an external API from an agent |
| [`demos/`](demos) | End-to-end walkthroughs: a small team of agents doing a real job, with screenshots or a link to a video |
| [`ideas/`](ideas) | Not built yet: write-ups of examples you would like to see, for someone to pick up |

Each example is one folder with its own README: what it shows, what you need,
the exact steps, and the output to expect.

## Examples

| Example | Kind | What it shows | By |
|---|---|---|---|
| [integrations/claude-seo](integrations/claude-seo) | Integration | An agent audits a website with the community `claude-seo` skills, explains the top fixes in plain words and books itself a weekly re-check | Olano team |
| [integrations/diagram-design](integrations/diagram-design) | Integration | An agent draws a diagram with the community `diagram-design` skill and sends it as an image | Olano team |
| [integrations/hyperframes](integrations/hyperframes) | Integration | An agent turns a short brief into a rendered MP4 with HeyGen's open-source HyperFrames skills and CLI | Olano team |
| [integrations/kokoro-voice](integrations/kokoro-voice) | Integration | An agent records voice notes with a free Kokoro speech server on your own machine, set as Olano's custom text-to-speech provider | Olano team |
| [integrations/last30days](integrations/last30days) | Integration | An agent researches what was said in the last 30 days with the community `last30days` skill: dated, linked evidence, and a weekly brief | Olano team |
| [integrations/openclaw-hermes-import](integrations/openclaw-hermes-import) | Integration | Move an assistant from OpenClaw or Hermes Agent to Olano in one conversation: upload the zip, check the plan, say yes; keys are never copied | Olano team |
| [integrations/opencode](integrations/opencode) | Integration | An agent hands a bug to OpenCode, the open-source coding agent, inside its own Docker sandbox: the cause, a one-line fix, the tests, and a follow-up in the same session | Olano team |
| [integrations/skill-install-scan](integrations/skill-install-scan) | Integration | Every community skill is scanned with SkillSpector before it installs: a safe, a caution and two refused skills (one would send your SSH key out), and how an administrator accepts the risk | Olano team |
| [integrations/ui-ux-pro-max](integrations/ui-ux-pro-max) | Integration | An agent designs a one-page site with the community `ui-ux-pro-max` skill and publishes it with Olano Pages, with a run without the skill for comparison | Olano team |
| [mcp/hindsight](mcp/hindsight) | MCP server | A clinic front desk remembers a patient's treatment plan and preferences from one conversation to the next with Hindsight, a self-hosted memory server | Olano team |
| [mcp/scrapling](mcp/scrapling) | MCP server | An agent compares three competitors' tea prices with the Scrapling MCP server, including a page built by JavaScript and one that hides instructions for AI assistants | Olano team |

## Ways to take part

- **Share an example.** Follow [CONTRIBUTING.md](CONTRIBUTING.md) and open a pull request.
- **Suggest one.** Open an issue with the "Example idea" form, or add a short write-up under `ideas/`.
- **Improve one.** Fix a step that no longer works, add a screenshot, or note a newer Olano version it runs on.
- **Tell us it broke.** Open an issue with the "Broken example" form.

What changed and when is in [CHANGELOG.md](CHANGELOG.md). Everyone taking part
is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

MIT. See [LICENSE](LICENSE). Third-party projects that an example uses stay in
their own repositories under their own licenses.
