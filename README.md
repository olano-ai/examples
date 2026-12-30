<a id="readme-top"></a>

<h1 align="center">
  <img src="docs/images/banner.png" alt="Olano Examples. Real agent runs you can copy." width="100%">
</h1>

<div align="center">

**Copy an agent someone has already run, with the exact steps and the output to expect.**

[![16 examples](https://img.shields.io/badge/examples-16-2b6cb0?labelColor=161614)](#all-examples)
[![License MIT](https://img.shields.io/badge/license-MIT-2b6cb0?labelColor=161614)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/olano-ai/examples?style=flat&color=2b6cb0&labelColor=161614)](https://github.com/olano-ai/examples/stargazers)
[![Clones](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Folano-ai%2Folano%2Fstats%2Fexamples%2Fbadges%2Fclones.json&color=2b6cb0&labelColor=161614)](#clones)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-2b6cb0?labelColor=161614)](CONTRIBUTING.md)

[**Quick start**](#quick-start) · [**See the results**](#see-the-results) · [**All examples**](#all-examples) · [**Share yours**](#share-your-example)

</div>

This is a community collection of things built with [Olano](https://github.com/olano-ai/olano), the
open-source platform for running AI agents. Each example is one folder with what you need, the steps,
real output and the versions used.

## Quick start

1. [Install Olano](https://github.com/olano-ai/olano#quick-start) and connect a model provider.
2. Pick an example. [diagram-design](integrations/diagram-design) is a good first one: your agent
   draws a diagram and sends it as an image.
3. Check **What you need** in its README, then follow the steps.

## See the results

These images come from the example runs. The businesses in them are made up.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="integrations/diagram-design"><img src="integrations/diagram-design/olano-turn.png" alt="Architecture diagram of one agent turn in Olano" width="100%"></a><br>
      <a href="integrations/diagram-design"><b>Draw a diagram</b></a><br>
      Ask in chat and get an image back.
    </td>
    <td width="50%" valign="top">
      <a href="integrations/hyperframes"><img src="integrations/hyperframes/contact-sheet.webp" alt="Four frames from a vertical promo video for a bicycle shop" width="100%"></a><br>
      <a href="integrations/hyperframes"><b>Make a promo video</b></a><br>
      Turn a short brief into an MP4.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="mcp/scrapling"><img src="mcp/scrapling/shops-as-a-person-sees-them.png" alt="Three made-up tea shops with their price lists" width="100%"></a><br>
      <a href="mcp/scrapling"><b>Compare competitor prices</b></a><br>
      Read three shops, including one with hidden instructions for AI.
    </td>
    <td width="50%" valign="top">
      <a href="mcp/hindsight"><img src="mcp/hindsight/hindsight-bank.png" alt="A Hindsight memory bank in its dashboard" width="100%"></a><br>
      <a href="mcp/hindsight"><b>Remember a patient</b></a><br>
      Keep a treatment plan from one conversation to the next.
    </td>
  </tr>
</table>

## All examples

| Example | Kind | What it shows | By |
|---|---|---|---|
| [demos/phone-receptionist](demos/phone-receptionist) | Demo | A phone receptionist built with LiveKit Agents forwards callers' questions to an Olano agent, which answers from the shop's files as a read-only outside caller; callbacks are written down | Olano team |
| [demos/x402-paid-data](demos/x402-paid-data) | Demo | An agent buys a $0.02 tide report over x402 with test money, after you approve the page, price and seller on a card, with spending limits in code | Olano team |
| [integrations/claude-seo](integrations/claude-seo) | Integration | An agent audits a website with the community `claude-seo` skills, explains the top fixes in plain words and books itself a weekly re-check | Olano team |
| [integrations/diagram-design](integrations/diagram-design) | Integration | An agent draws a diagram with the community `diagram-design` skill and sends it as an image | Olano team |
| [integrations/hyperframes](integrations/hyperframes) | Integration | An agent turns a short brief into a rendered MP4 with HeyGen's open-source HyperFrames skills and CLI | Olano team |
| [integrations/kokoro-voice](integrations/kokoro-voice) | Integration | An agent records voice notes with a free Kokoro speech server on your own machine, set as Olano's custom text-to-speech provider | Olano team |
| [integrations/last30days](integrations/last30days) | Integration | An agent researches what was said in the last 30 days with the community `last30days` skill: dated, linked evidence, and a weekly brief | Olano team |
| [integrations/openclaw-hermes-import](integrations/openclaw-hermes-import) | Integration | Move an assistant from OpenClaw or Hermes Agent to Olano in one conversation: upload the zip, check the plan, say yes; keys are never copied | Olano team |
| [integrations/opencode](integrations/opencode) | Integration | An agent hands a bug to OpenCode, the open-source coding agent, inside its own Docker sandbox: the cause, a one-line fix, the tests, and a follow-up in the same session | Olano team |
| [integrations/skill-install-scan](integrations/skill-install-scan) | Integration | Every community skill is scanned with SkillSpector before it installs: a safe, a caution and two refused skills (one would send your SSH key out), and how an administrator accepts the risk | Olano team |
| [integrations/ui-ux-pro-max](integrations/ui-ux-pro-max) | Integration | An agent designs a one-page site with the community `ui-ux-pro-max` skill and publishes it with Olano Pages, with a run without the skill for comparison | Olano team |
| [mcp/chrome-devtools](mcp/chrome-devtools) | MCP server | An agent finds out why a web page is slow and a trip is missing with Chrome DevTools (console, network, performance traces), fixes the code and measures again: 3.1 s to 0.4 s | Olano team |
| [mcp/context7](mcp/context7) | MCP server | A developer agent looks up a library's current documentation with Context7 before writing code: the script ran in 3 of 3 tries with it and 0 of 3 without | Olano team |
| [mcp/graphiti](mcp/graphiti) | MCP server | An account agent files a contract and two amendments in Graphiti, a self-hosted knowledge graph with dates on every fact, and says which fee and deadline applied to an old invoice | Olano team |
| [mcp/hindsight](mcp/hindsight) | MCP server | A clinic front desk remembers a patient's treatment plan and preferences from one conversation to the next with Hindsight, a self-hosted memory server | Olano team |
| [mcp/scrapling](mcp/scrapling) | MCP server | An agent compares three competitors' tea prices with the Scrapling MCP server, including a page built by JavaScript and one that hides instructions for AI assistants | Olano team |

## Find your way around

| Folder | What it holds |
| --- | --- |
| [`integrations/`](integrations) | Olano working with another open-source project |
| [`mcp/`](mcp) | MCP servers connected to an agent, and what to ask them |
| [`agents/`](agents) | Agents to copy, with their config and prompts. **Yours could be the first.** |
| [`apis/`](apis) | Recipes for calling an external API. **Yours could be the first.** |
| [`demos/`](demos) | A whole job done from start to finish |
| [`ideas/`](ideas) | Examples you would like someone to build |

## Star history

[![Star history chart](https://api.star-history.com/svg?repos=olano-ai/examples&type=Date)](https://star-history.com/#olano-ai/examples&Date)

## Clones

<img src="https://raw.githubusercontent.com/olano-ai/olano/stats/examples/charts/traffic.svg" alt="Cumulative clones for olano-ai/examples since the first recorded day">

## Share your example

<a href="CONTRIBUTING.md"><img src="docs/images/contribute.png" alt="Share your example. One folder with one README is enough." width="100%"></a>

Built something with Olano? A small, working example is enough, and you get credit in the table.

- **Share one.** Follow the [contributing guide](CONTRIBUTING.md) and open a pull request.
- **Suggest one.** [Open an example idea](https://github.com/olano-ai/examples/issues/new?template=example-idea.yml).
- **Tell us one broke.** [Report the step that failed](https://github.com/olano-ai/examples/issues/new?template=broken-example.yml).

[Contributing guide](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Code of Conduct](CODE_OF_CONDUCT.md)

Released under the [MIT License](LICENSE). Third-party projects stay in their own repositories under
their own licenses.

<p align="right"><a href="#readme-top">Back to top ↑</a></p>
