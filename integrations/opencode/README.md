# Hand coding jobs to OpenCode, in the agent's own sandbox

[OpenCode](https://github.com/anomalyco/opencode) is an open-source coding
agent (MIT). Olano's *Coding agents* toolkit lets an Olano agent hand it a
programming job: the agent names a project folder in its workspace and says in
plain words what to do, OpenCode starts inside the agent's own Docker sandbox
over the Agent Client Protocol, reads the code, edits files and runs the tests
there, and the agent gets back OpenCode's reply, the steps it took, the files
that changed and a session reference for a follow-up. So an agent that looks
after a small shop's code can take a bug report in a chat and come back with
the cause, the fix and the test results, and OpenCode's commands stay inside
the sandbox. In the sample, a made-up bookshop's members lost their discount on
a basket of exactly 30.00; OpenCode found a `>` that should have been `>=`,
fixed it, ran the tests, and then added a test in the same session.

## What you need

- Olano installed from source, `main` at commit `fcefabe` or later. The
  toolkit is on `main` and is not in a packaged release (1.1.1 does not have
  it).
- Docker, so the agent has an Olano sandbox: the `lionclaw_docker` backend in
  [agent.json5](agent.json5). The sandbox image needs Node.js with npm (Olano
  installs OpenCode with npm), and this example's project needs Python 3 and
  git.
- Network from the sandbox to the npm registry (the first run installs
  OpenCode) and to the model provider. agent.json5 sets `network: "bridge"`,
  because a sandbox block that names no network gets none. Agents on a managed
  deployment always have a networked sandbox.
- Sandbox memory: OpenCode needs at least 768 MB, and agent.json5 sets 2 GB
  (see "Good to know" for what the sample measured).
- A model key, by name. The sample used `openai/gpt-6-luna` for OpenCode and
  `openai:gpt-6-luna` for the agent, with `OPENAI_API_KEY` in Olano's vault.
  Olano passes OpenCode only the key that model needs, for that run.
- OpenCode is third-party and is not bundled with Olano. The first run installs
  the release Olano pins, `opencode-ai` 1.19.6, from npm; OpenCode stays in its
  own repository under its own license.

## Steps

1. **Make the agent.** Save [agent.json5](agent.json5) as
   `agents/folio/agent.json5` in your Olano home (`~/.olano` unless you set
   another one); that is what the sample did. It gives the agent, Folio, a
   Docker sandbox with network and 2 GB of memory, the toolkit's two tools
   (`coding_agent_list` and `coding_agent_run`) and a short system prompt:
   hand programming jobs to OpenCode, name the folder, ask it to run the tests,
   continue the same session for a follow-up, and report what it found.

2. **Give it the project, as a git repository.** Copy the [shop](shop) folder
   into Folio's workspace as `projects/shop` and commit it, before the agent
   starts (or restart it afterwards): Olano hands the workspace to the
   sandbox's user when the agent starts, which is what lets OpenCode edit the
   files.

   ```bash
   cd ~/.olano/agents/folio/workspace
   mkdir -p projects
   cp -r /path/to/examples/integrations/opencode/shop projects/shop
   cd projects/shop
   printf '__pycache__/\n' > .gitignore
   git init -q && git add -A
   git -c user.name=Shop -c user.email=shop@example.invalid commit -q -m "Shop pricing"
   ```

   OpenCode works without git, but the result lists the changed files only
   for a git repository.

3. **Report the bug in plain words.** In a chat with Folio:

   > Members are not getting their 10% discount on a basket of exactly 30.00. The shop's code is in projects/shop. Have OpenCode find the cause, fix it and run the tests.

   Folio calls `coding_agent_run` with a task it writes from your message, the
   folder `projects/shop`, the model and the mode `build`. In the sample,
   OpenCode searched the folder, read both files, ran the tests (one failed:
   `test_member_discount_from_thirty`), changed `>` to `>=` on one line of
   `pricing.py` and ran the tests again: all 4 passed. The run took 106
   seconds; it was the first in a new sandbox, so it included fetching
   OpenCode.

4. **Follow up in the same chat.**

   > Now have OpenCode add a test for a member basket of exactly 40.00, in the same session, and run the tests again.

   Folio passes the first result's Session reference back as
   `resume_session_id`, so OpenCode continues the same session (both run
   records carry the same OpenCode session id). It added
   `test_member_basket_exactly_forty` (a member's 40.00 basket gets 10% off
   and free shipping: 36.00) and ran the tests: all 5 passed, in 8 seconds.

[sample-run.md](sample-run.md) has the whole exchange: both messages, both
tool calls and results, Folio's replies and the final diff.

## Good to know

- **Approval.** No approval card appeared in the sample. Folio has no
  `security` block, so it runs under *Trusted*, Olano's default, where a
  coding run starts at once. A coding run is approved like a shell command:
  under *Supervised* (`security: { profile: "safe" }`) or *Locked-down*
  (`"production"`), or with *Ask before shell commands*
  (`security: { hitl_shell: true }`), an approval card shows the task and the
  folder, and nothing starts until you approve. To make only this tool ask,
  add `security: { tools: { coding_agent_run: { approval: "always" } } }`.
  Profiles and the shell toggle cover coding runs on `main` from `c978559`
  (olano PR #70); the sample ran on an earlier commit.
- **Memory.** The sample ran on an earlier commit, where OpenCode was started
  through npx and the npm process held another 278 MB beside it for the whole
  run; in one of three runs that day OpenCode was killed at the 2 GB limit
  after 116 seconds (Folio started a second run on its own, which fixed the
  bug). On `main` from `ffa19f7` (olano PR #73) the first run installs the
  pinned release and later runs start it directly, with no npm process beside
  it. In five runs of a similar small fix after that change, none was killed:
  OpenCode reached 1.3 to 1.6 GB in a 2 GB sandbox and about 700 MB in a
  768 MB one, where the fix took about twice as long. 768 MB is the floor,
  not a comfortable size.
- **The first run installs OpenCode.** The install takes about 412 MB of disk
  and npm's cache about 484 MB more. On `main` from `ffa19f7` the install is
  kept in the folder every sandbox on the deployment shares for installed
  tools, so later runs reuse it, including other agents' runs and runs after a
  sandbox is rebuilt.
- **A session stays in its folder.** A follow-up continues the session only
  in the folder it started in; for another folder the agent starts a new one.
- **Where it runs.** Inside the agent's sandbox, with the sandbox's network
  rules and memory limit. When a run ends, Olano stops every process it started
  there. If OpenCode asks permission for anything beyond its work in the
  folder, Olano refuses and lists the request in the result (there were none
  in the sample).
- **Cost.** OpenCode reported 0.0015 USD after the first run and 0.0019 USD
  after the second; the second figure looks like the session's running total.
  Folio's own model calls are billed separately and are not in those figures.
- **A display quirk.** In the result's list of changed files, the first git
  status line lost its leading space: ` M pricing.py` showed as
  `M pricing.py`, which in git's short format reads as a staged change.
  Nothing was staged. Fixed on `main` from `cb43243` (olano PR #72); a
  packaged release before that still shows it.

## About the sample

- Run on 2026-12-10 on Olano's PR #68 branch (head `3cfa31b`), whose changes
  are on `main` as `fcefabe`, on Linux, in a throwaway Olano home with the
  agent created from [agent.json5](agent.json5) as in step 1 and the project
  committed as in step 2.
- The two messages went through Olano's agent runner (the code a chat message
  runs through) from a script, not through the dashboard, and both turns used
  the real model and the real tool. No approval was asked for, as described
  above.
- OpenCode 1.19.6 (`opencode-ai` on npm, MIT,
  [github.com/anomalyco/opencode](https://github.com/anomalyco/opencode)), with
  the model `openai/gpt-6-luna`; the agent used `openai:gpt-6-luna` too.
- The sandbox was Olano's Docker sandbox on a local stand-in image (Debian
  bookworm with Python 3.12, git, Node.js 24 and npm, and the sandbox's
  uid-1000 user), because Olano's published sandbox image could not be pulled
  on that machine. That machine reaches the internet only through an HTTPS
  proxy, so the sandbox used the host's network
  (`LIONCLAW_SANDBOX_NETWORK=host`), the proxy settings and its certificate
  were handed to the sandbox's commands through the slot Olano uses for a
  sandbox's egress proxy, and OpenCode was told not to download its model list
  (`OPENCODE_DISABLE_MODELS_FETCH=1`). A machine with direct internet needs
  none of that.
- Not tested: the dashboard, Olano's published sandbox image, bridge
  networking, a managed deployment, other models and OpenCode's read-only
  `plan` mode.
