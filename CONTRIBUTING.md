# Contributing to Olano examples

Thanks for sharing what you built. This repository grows through its community: every example here was a real problem for someone, and yours will save the next person the same work. The bar is simple: someone on a fresh Olano
install can follow your README from top to bottom and get the output you show.

## What belongs here

Anything that helps someone else do more with Olano:

| Kind | Folder | For example |
|---|---|---|
| Agents | `agents/<name>/` | A support agent, a bookkeeper, a research assistant, with its config and prompt files |
| Integrations | `integrations/<name>/` | An Agent Skill or an open-source tool working with Olano |
| MCP servers | `mcp/<name>/` | A public or local MCP server, including niche and special-purpose ones, and what to ask it |
| API recipes | `apis/<name>/` | An agent calling a payment, mapping, weather or internal API |
| Demos | `demos/<name>/` | A small team of agents doing a whole job, with screenshots or a video link |
| Ideas | `ideas/<name>.md` | An example you would like to see built |

Not sure where yours fits? Open a pull request anyway and say so; a maintainer
will help place it. Small is fine: one agent and one conversation that taught
you something is a good example.

You keep the credit: add your name or GitHub handle to the "By" column of the
Examples table and to the changelog line.

Changes to Olano itself go to [olano-ai/olano](https://github.com/olano-ai/olano),
not here.

## One example, one folder

Name the folder in lowercase with hyphens, after the thing it shows
(`integrations/diagram-design`). An agent's `agent.json5` must hold no keys:
refer to them by name. Inside it:

- `README.md` (required), with these parts in this order:
  1. One paragraph: what the example shows and why it is useful.
  2. **What you need**: Olano version, accounts, keys (by name only), other tools.
  3. **Steps**: numbered, exact, copy-pasteable. Include the words to say to
     the agent where a step is a chat message.
  4. **Good to know**: limits, caveats, things that surprised you.
  5. **About the sample**: the date you ran it, the Olano version, and the
     version or commit of every third-party project involved.
- The files a reader needs to run it (a config, a prompt, a small script).
- Real output from your run: a screenshot, an image, or pasted text.

Keep it small. If an example needs more than a few files or a build step,
link to a separate repository instead.

## Rules

- **Run it before you send it.** Every step and every piece of output must come
  from a real run. If a part is untested or depends on an unreleased Olano
  feature, say so in plain words next to that step.
- **Only claim what is true** of the Olano version you name.
- **No secrets or personal data.** No API keys, tokens, passwords, real customer
  names, phone numbers or private chats, in files or in screenshots. Refer to
  keys by name (`OPENAI_API_KEY`) and use made-up businesses and people.
- **Third-party code stays in its own repository.** Link to it, name its
  license, and pin the version or commit you used. Do not copy it in, apart
  from short excerpts its license allows, with attribution.
- **Keep files light.** Images under about 500 KB each; no videos or binaries
  (link to them instead).

## Sending a pull request

1. Fork the repository and create a branch.
2. Add your folder, a row for it in the Examples table in the README, and a line under "Unreleased" in [CHANGELOG.md](CHANGELOG.md).
3. Open a pull request that says what the example shows, the Olano version you
   ran it on, and anything a reviewer needs in order to try it.

A maintainer will run the example before merging. Expect questions if a step
does not reproduce.

## Other ways to help

- **Suggest an example**: open an issue with the "Example idea" form, or add a file under `ideas/`.
- **Report a broken example**: open an issue with the "Broken example" form (the example's name, your Olano version, the step that failed and the error text).
- **Try someone else's example** and say in its pull request or issue whether it reproduced for you.

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

By contributing you agree that your contribution is released under the
repository's [MIT license](LICENSE).
