# Contributing to Olano examples

Thanks for adding an example. The bar is simple: someone on a fresh Olano
install can follow your README from top to bottom and get the output you show.

## What belongs here

- **Integrations** (`integrations/<name>/`): Olano working with another
  open-source project, such as an Agent Skill, an MCP server, an API or a tool.
- Sample agents and small end-to-end recipes are welcome too. Propose a new
  top-level folder in your pull request if none fits, and add it to the Layout
  table in the README.

Changes to Olano itself go to [olano-ai/olano](https://github.com/olano-ai/olano),
not here.

## One example, one folder

Name the folder in lowercase with hyphens, after the thing it shows
(`integrations/diagram-design`). Inside it:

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
2. Add your folder, and a row for it in the Examples table in the README.
3. Open a pull request that says what the example shows, the Olano version you
   ran it on, and anything a reviewer needs in order to try it.

A maintainer will run the example before merging. Expect questions if a step
does not reproduce.

## Reporting a problem

If an example no longer works, open an issue with the example's name, your
Olano version, the step that failed and the error text.

## License

By contributing you agree that your contribution is released under the
repository's [MIT license](LICENSE).
