# Changelog

Notable changes to this repository, newest first. Dates are year-month-day.
Add a line under "Unreleased" in the same pull request as your change: the
example's path, one sentence on what it shows, and your GitHub handle if you
would like credit.

## Unreleased

### Added

- `demos/x402-paid-data`: an agent buys a tide report for $0.02 of test money
  over x402 (Python package 2.32.0), after a person approves the price and the
  seller's address, with spending limits enforced in code. Run on Olano `main`
  at `18e50c9` (version 1.2.2), with a purchase settled on Base Sepolia.
- `mcp/chrome-devtools`: an agent debugs a slow, broken web page with the
  Chrome DevTools MCP server (1.17.0), fixes the code and measures it again.
  Run on Olano `main` at `18e50c9`.
- `mcp/context7`: a developer agent reads a library's current documentation
  with the hosted Context7 MCP server before writing code, compared with the
  same model without it. Run on Olano `main` at `18e50c9`.
- `demos/phone-receptionist`: a phone receptionist built with LiveKit Agents
  (1.9.7) forwards callers' questions to an Olano agent over Olano's MCP
  endpoint and writes down callback requests. Run with real SIP calls on a
  local LiveKit server, on Olano `main` at `18e50c9` (1.2.2). Includes what a
  call costs and how long callers wait, both measured.
- `integrations/last30days`: an agent researches what was said in the last 30
  days with the community `last30days` Agent Skill, with two sample runs and a
  weekly schedule. Run on Olano `main` after 1.1.1.
- `integrations/claude-seo`: an agent audits a small test website with the
  community `claude-seo` Agent Skills, writes a report with the evidence, and
  schedules a weekly re-check. Run on Olano `main` after 1.1.1.
- `integrations/hyperframes`: an agent turns a short brief into a 12-second
  vertical MP4 with HeyGen's HyperFrames (skills and CLI 0.10.30), including
  a fix asked for in plain words. Run on Olano `main` after 1.1.1.
- `integrations/kokoro-voice`: an agent records a meeting-point voice note
  with a local Kokoro-82M speech server (Kokoro-FastAPI), set as Olano's
  custom text-to-speech provider. Run on Olano `main` after 1.1.1.
- `integrations/opencode`: an agent hands a bug report to OpenCode (1.19.6)
  with Olano's Coding agents toolkit, inside its own Docker sandbox; OpenCode
  fixes it, runs the tests and adds a test in the same session. Run on Olano
  `main` after 1.1.1.
- `integrations/openclaw-hermes-import`: AgentFather moves an assistant from
  an OpenClaw or a Hermes Agent home into Olano from an uploaded zip: a plan
  first, then the agent, its memory, skills, jobs, MCP server and channel,
  with keys listed by name only. Two made-up homes and a real run on each.
  Run on Olano `main` from `1a0628b`.
- `integrations/skill-install-scan`: Olano scans a community skill with
  SkillSpector (2.13.8) before it installs; five small skills, two of them
  deliberately malicious test fixtures, with the real install results for a
  safe, a caution, two refusals and an accepted risk. Available from source
  on Olano `main` (run on `4c4def6`), not in release 1.1.1.
- `integrations/ui-ux-pro-max`: an agent designs a landing page with the
  community `ui-ux-pro-max` Agent Skill and publishes it with Olano Pages,
  with desktop and phone screenshots and a run without the skill. Run on
  Olano `main` after 1.1.1.
- `mcp/graphiti`: an account agent files a contract and two amendments in
  Graphiti (MCP server 2.0.0), a self-hosted knowledge graph that dates every
  fact, then answers which terms applied to two old invoices and which apply
  today. Run on Olano 1.2.2.
- `mcp/hindsight`: a clinic front-desk agent remembers a patient between two
  separate conversations with Hindsight (1.3.1), a self-hosted memory server
  connected over HTTP MCP. Run on Olano `main` after 1.1.1.
- `mcp/scrapling`: an agent compares competitors' prices with the Scrapling
  MCP server (0.5.3), including a page that builds its prices with JavaScript
  and one that hides instructions for AI assistants. Run on Olano `main` after
  1.1.1.

### Changed

- `README.md`: a new layout with a banner, a quick start and a gallery of results.

## 2026-12-09

### Added

- The repository: MIT license, README, contributing guide, code of conduct,
  issue forms and a pull request template.
- Folders for agents, integrations, MCP servers, API recipes, demos and ideas.
- `integrations/diagram-design`: an agent draws a diagram with the community
  `diagram-design` Agent Skill and sends it as an image. Run on Olano 1.1.1.
