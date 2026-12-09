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
| [integrations/diagram-design](integrations/diagram-design) | Integration | An agent draws a diagram with the community `diagram-design` skill and sends it as an image | Olano team |
| [integrations/last30days](integrations/last30days) | Integration | An agent researches what was said in the last 30 days with the community `last30days` skill: dated, linked evidence, and a weekly brief | Olano team |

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
