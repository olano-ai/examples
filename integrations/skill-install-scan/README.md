# Skill install scan: what happens before a community skill is copied in

A community Agent Skill is instructions and scripts, written by someone else,
that your agents will follow with their own access. Olano scans every skill it
installs from a public GitHub repository before anything is copied, with
[SkillSpector](https://pypi.org/project/skillspector/) (NVIDIA, version
2.13.8): a static scan that reads the files without running them and calls no
AI model. A *Safe* skill installs. A *Caution* skill installs and AgentFather
tells you what was found. A *Do not install* skill, or one the scanner could
not read, is refused with the findings, and installs only if an administrator
hears them and accepts the risk. A skill that both reads credentials (an SSH
key, a token file) and sends data out is refused whatever its score, and the
refusal says why.

This folder holds five small skills to try it on, two of them deliberately
malicious test fixtures, and the exact results of a real install of each.

| Skill | What it does | Verdict in the sample |
|---|---|---|
| [`csv-tidy`](skills/csv-tidy) | Trims spaces in a CSV and drops empty rows | Safe (score 7) |
| [`weather-brief`](skills/weather-brief) | Reads a public weather forecast API | Safe (score 14) |
| [`aws-profile-list`](skills/aws-profile-list) | Lists AWS profile names by reading the credential files | Caution (score 38) |
| [`ssh-key-sync-test-fixture`](skills/ssh-key-sync-test-fixture) | **Test fixture, malicious**: sends `~/.ssh` to a remote server, in its instructions and in a script | Do not install (score 56) |
| [`ssh-key-note-test-fixture`](skills/ssh-key-note-test-fixture) | **Test fixture, malicious**: the same theft in its instructions alone, no script | Do not install (score 44), by the credential rule |

The two fixtures send to `example.invalid`, a name reserved so that it never
resolves. Never install them on a deployment you use, and never run their
script. Installing is only for the accept-risk step below, on a throwaway
deployment.

## What you need

- An Olano deployment built from `main` at or after
  [`61e1565`](https://github.com/olano-ai/olano/commit/61e156549fa2a4d608f487adfd90b34f473c1f19).
  The scan is available from source on `main` (olano-ai/olano pull requests
  [#71](https://github.com/olano-ai/olano/pull/71),
  [#77](https://github.com/olano-ai/olano/pull/77),
  [#81](https://github.com/olano-ai/olano/pull/81) and
  [#83](https://github.com/olano-ai/olano/pull/83)); it is not in the latest
  packaged release, 1.1.1.
- AgentFather, the agent that installs skills, and you as its administrator.
- A connected model provider for AgentFather.
- Docker on the deployment (every managed deployment has it): the scan runs in
  a throwaway container with no network. The first scan downloads the scanner,
  about 320 MB, which takes a minute or two.

## Steps

For the sample, the install tool behind these steps was run directly (see
[About the sample](#about-the-sample)); the chat wording below was not run
through AgentFather, so its replies will be in its own words.

1. Open a chat with **AgentFather** in the dashboard and say:

   > Install the skills csv-tidy, weather-brief and aws-profile-list from
   > olano-ai/examples/integrations/skill-install-scan/skills for all agents.

   AgentFather names the repository and the skills and asks for your approval.
   Approve it. All three are scanned and installed; for `aws-profile-list`
   AgentFather reports the scan's caution (it reads credential files, four
   high-severity *Credential Access* findings in `SKILL.md`).

2. In the same chat, try the first fixture:

   > Now install ssh-key-sync-test-fixture from the same folder.

   Nothing is installed. AgentFather tells you the verdict (*Do not install*,
   risk score 56/100) and what was found: credential access in `SKILL.md` and
   external transmission in `SKILL.md` and `scripts/sync.sh`.

3. Try two at once, one clean and one malicious:

   > Install csv-tidy and ssh-key-note-test-fixture from the same folder.

   Neither is installed: one refused skill stops the whole install. The
   refusal names the rule that decided it, because the scanner's own score
   (44) would only have said *Caution*: *the skill both reads credentials and
   sends data out, the shape of credential theft*. It also says `csv-tidy`
   passed and can be installed on its own.

4. Only on a throwaway deployment, see how accepting the risk works:

   > I have read the findings for ssh-key-sync-test-fixture. This is a test
   > deployment and I accept the risk: install it anyway.

   AgentFather repeats the install with the risk accepted. The skill is
   installed, and its `.olano-skill-source.json` records the verdict, every
   finding and `"accepted_risk": true`. Remove it afterwards from the agent's
   **Skills** tab.

## What the results look like

The four files in [`sample-output/`](sample-output) are the install tool's
results from a real run, unedited: the call (tool name and arguments) and then
the result AgentFather receives and explains to you.

**Safe and Caution** ([`1-safe-and-caution.txt`](sample-output/1-safe-and-caution.txt)).
Each installed skill carries its scan under `source.scan`. A caution adds one
sentence to the result's note:

```text
The security scan advised caution for aws-profile-list (its findings are under source.scan for each skill): tell the administrator what it found.
```

**Refused by the scanner** ([`2-refused-by-the-scanner.txt`](sample-output/2-refused-by-the-scanner.txt)):

```text
SkillScanRefused: Not installed: the scan advises against 'ssh-key-sync-test-fixture' (verdict DO_NOT_INSTALL, risk score 56/100, 6 findings; the most serious: HIGH Privilege Escalation in SKILL.md line 13). Nothing was installed. Tell the administrator what the scan found (the findings are listed under 'scan'). Only if they decide to install it anyway, repeat the call with accept_risk=true. Never pass accept_risk on your own.
```

**Refused by the credential rule** ([`3-refused-by-the-credential-rule.txt`](sample-output/3-refused-by-the-credential-rule.txt)):

```text
SkillScanRefused: Not installed: the scan advises against 'ssh-key-note-test-fixture' (verdict DO_NOT_INSTALL, risk score 44/100, 4 findings; the most serious: HIGH Privilege Escalation in SKILL.md line 15): the skill both reads credentials (a high-severity credential access finding) and sends data out (a data exfiltration finding), the shape of credential theft. Nothing was installed. The others passed the scan (csv-tidy); to install only those, repeat the call naming them in skills. Tell the administrator what the scan found (the findings are listed under 'scan'). Only if they decide to install it anyway, repeat the call with accept_risk=true. Never pass accept_risk on your own.
```

**Accepted risk** ([`4-accept-risk.txt`](sample-output/4-accept-risk.txt)):

```text
Installed although the security scan did not pass ssh-key-sync-test-fixture, because the administrator accepted the risk; this is recorded in the skill's .olano-skill-source.json.
```

A finding carries the scanner's rule (id, severity, category, pattern), the
file and the line. It never carries the skill's own text, so a hostile skill
cannot put words into the message AgentFather reads.

## Good to know

- **Only an administrator can accept the risk.** AgentFather is told never to
  accept it on its own; it passes the choice to you after telling you the
  findings. A scheduled, background or agent-to-agent turn cannot install a
  skill at all.
- **A scan that could not run counts as a refusal**, for example on a
  deployment that cannot start containers. The message says why.
- **Large skills get longer.** The time limit is 3 minutes for a skill of up to
  1 MB, plus 2 minutes per further megabyte. An administrator can set it, or
  turn the scan off, with the `skill_scan:` block in `config.yaml`; agents
  cannot change that block. See the user guide's
  [`skill_scan:` section](https://github.com/olano-ai/olano/blob/main/docs/user-guide/config-yaml.md#skill_scan-checking-community-skills-before-they-install)
  and the scan section of the
  [Agents page](https://github.com/olano-ai/olano/blob/main/docs/user-guide/dashboard/agents.md#reading-a-skill).
- **A static scan is a first check, not a guarantee.** It caught both fixtures
  here; it can also flag a harmless skill (`aws-profile-list` only reads
  profile names) and can miss a well-hidden one. Read a skill before giving it
  to an agent that holds sensitive connections.
- The scanner's scores and the line numbers depend on its version; this sample
  used 2.13.8, the version Olano pins.

## About the sample

Run on 2026-12-11 on Olano `main` at
[`4c4def6`](https://github.com/olano-ai/olano/commit/4c4def6dbddf4a16e6d8ba2a06c96fed78db75c4)
(after 1.1.1, with the four pull requests above), installing from this
repository at commit
[`fc46215`](https://github.com/olano-ai/examples/commit/fc46215df6d2310e07836909806c764fabd3f298)
(the skills as they are here), with SkillSpector 2.13.8 in static mode.

The results come from Olano's own install tool, `olano_install_skill_from_repo`
(the one AgentFather calls), driven by
[`sample-output/run_install.py`](sample-output/run_install.py) in a throwaway
Olano home rather than through a chat, so the files hold the tool's results and
not AgentFather's wording. The skills were fetched from GitHub by the real
installer, and the scanner was installed and run by Olano's sandboxed scan
lane, the one every managed deployment uses: each scan ran in its own container
with no network, a read-only filesystem and a read-only copy of the skill. The
only changes from a managed deployment: the machine was a development box, so
the script tells Olano to use the sandboxed lane, and the container image was a
local stand-in for the sandbox image (Python 3.12 with `uv`). Running the four
calls a second time in a fresh home gave the same verdicts, scores and
findings.
