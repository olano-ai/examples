<!-- The two scheduling turns of the sample run on 2026-12-10, in the same conversation as the audit, copied from the conversation's transcript. Tool results are as the scheduler tools returned them. The agent's second reply is as written except one character: the dash after `0 8 * * 1` is replaced by a comma, because this repository does not use that dash. -->

# Sample run: making it weekly

## Turn 1: asking for the schedule

> Please run this audit for me every Monday at 8am UK time.

The agent called `get_current_time` with `timezone_name: "Europe/London"`, then
`scheduler_create` with these arguments:

```json
{
  "name": "Weekly Juniper & Vale site audit",
  "prompt": "Every Monday, run a site-wide SEO audit of http://localhost:8471 for Juniper & Vale Florists. Follow the SEO audit skill workflow and Juniper & Vale site instructions. Use the site's current content, collect status codes, sizes and headers for the pages plus robots.txt, sitemap.xml and llms.txt using curl in shell; inspect relevant linked pages/assets; report only observed evidence, top prioritized fixes, limitations (especially localhost vs public production visibility), and explain how to verify each fix. Save the full report to audits/localhost-YYYY-MM-DD/REPORT.md in the workspace, using that run's date. Do not make site changes. Provide the report path and a concise summary in the chat.",
  "schedule": "0 8 * * 1",
  "timezone": "Europe/London",
  "visibility": "private"
}
```

The tool returned:

```text
Task created!
ID: e6d729f0-871b-4420-aaf6-7746c60dbfe6
Name: Weekly Juniper & Vale site audit
Type: cron: 0 8 * * 1
Runs on: Mon
Timezone: Europe/London
Visibility: private
Model: agent default
Reasoning effort: agent default
```

The reply:

```text
Scheduled the audit for **every Monday at 8:00 a.m. UK time**. It will recheck the local site, save a dated report, and send you a concise summary with the report path.
```

## Turn 2: reading the task back

> Show me that weekly task exactly as it is saved, including the prompt it will run.

The agent called `scheduler_get` with
`task_id: "e6d729f0-871b-4420-aaf6-7746c60dbfe6"`, which returned:

```text
ID: e6d729f0-871b-4420-aaf6-7746c60dbfe6
Name: Weekly Juniper & Vale site audit
Schedule: 0 8 * * 1
Runs on: Mon
Timezone: Europe/London
Agent: juniper
Created by: juniper
Visibility: private
Model: agent default
Reasoning effort: agent default
Enabled: True
Last run: never
Next run: Mon 2026-12-14 08:00 Europe/London
Run count: 0

Prompt:
Every Monday, run a site-wide SEO audit of http://localhost:8471 for Juniper & Vale Florists. Follow the SEO audit skill workflow and Juniper & Vale site instructions. Use the site's current content, collect status codes, sizes and headers for the pages plus robots.txt, sitemap.xml and llms.txt using curl in shell; inspect relevant linked pages/assets; report only observed evidence, top prioritized fixes, limitations (especially localhost vs public production visibility), and explain how to verify each fix. Save the full report to audits/localhost-YYYY-MM-DD/REPORT.md in the workspace, using that run's date. Do not make site changes. Provide the report path and a concise summary in the chat.
```

The reply:

```text
**Weekly Juniper & Vale site audit**

- **Schedule:** `0 8 * * 1`, Mondays at 8:00 a.m.
- **Timezone:** `Europe/London`
- **Status:** Enabled
- **Next run:** Monday, 14 December 2026 at 8:00 a.m. UK time
- **Last run:** Never
- **Visibility:** Private

**Prompt exactly as saved:**

> Every Monday, run a site-wide SEO audit of http://localhost:8471 for Juniper & Vale Florists. Follow the SEO audit skill workflow and Juniper & Vale site instructions. Use the site's current content, collect status codes, sizes and headers for the pages plus robots.txt, sitemap.xml and llms.txt using curl in shell; inspect relevant linked pages/assets; report only observed evidence, top prioritized fixes, limitations (especially localhost vs public production visibility), and explain how to verify each fix. Save the full report to audits/localhost-YYYY-MM-DD/REPORT.md in the workspace, using that run's date. Do not make site changes. Provide the report path and a concise summary in the chat.
```

## What this does and does not show

The task was saved and read back; it has not run. These turns ran without
the Olano runtime server, so "Next run" was worked out from the task's own
schedule, and no Monday was waited for.

Timings: 13 seconds for turn 1, 10 seconds for turn 2.
