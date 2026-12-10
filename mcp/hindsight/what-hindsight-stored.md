# What Hindsight stored

One `retain` call in [conversation 1](conversation-1.md) sent Hindsight a
three-sentence note about Dana Whitlock (a made-up patient). Hindsight turned
it into nine memories in the bank `copperleaf-front-desk`, read back on
2026-12-10 from its API (`GET /v1/default/banks/copperleaf-front-desk/memories/list`):

| Type | Memory |
|---|---|
| world | Dana Whitlock started a six-week knee rehabilitation plan with Sam after ACL surgery, with two sessions per week \| When: 2026-12-10 \| Where: Copperleaf Physio clinic \| Involving: Dana Whitlock, Sam (rehabilitation therapist) \| Context: plan to rehabilitate the knee after ACL surgery; duration six weeks with two sessions weekly |
| world | Dana Whitlock prefers early appointments before 8:30 am and prefers appointment reminders by text rather than email \| When: 2026-12-10 \| Where: Copperleaf Physio clinic \| Involving: Dana Whitlock \| Context: scheduling preferences to accommodate her 9:00 work start |
| observation | Dana Whitlock started a six-week knee rehabilitation plan with Sam after ACL surgery. |
| observation | Dana Whitlock prefers early appointments before 8:30 am. |
| observation | Dana Whitlock prefers appointment reminders by text rather than email. |
| observation | Sam is the rehabilitation therapist. |
| observation | The rehabilitation plan lasts six weeks. |
| observation | The rehabilitation plan has two sessions per week. |
| observation | The rehabilitation plan is at Copperleaf Physio clinic. |

All nine carry the tags the agent chose: `patient:Dana Whitlock`, `physio`,
`appointments`.

## How long it took

From the bank's operations list (`GET /v1/default/banks/copperleaf-front-desk/operations`):

| Operation | Created (UTC) | Completed (UTC) |
|---|---|---|
| `batch_retain` (the agent's call) | 08:36:29 | 08:36:51 |
| `consolidation` (turns facts into observations) | 08:36:51 | 08:37:05 |

So the memories were complete 36 seconds after the agent's `retain` call.
Conversation 2 started at 08:37:41.

## In Hindsight's own dashboard

The bank's home page in Hindsight's control plane (`http://localhost:9999`)
after conversation 1: 9 memories, 1 document, 8 links; 2 world facts, 0
experiences, 7 observations.

![Hindsight control plane, bank copperleaf-front-desk: 9 memories, 1 document, 8 links](hindsight-bank.png)

## Nothing in Olano's own memory

After conversation 1, no file under the agent's Olano home outside its chat
transcripts mentioned Dana: its `MEMORY.md` still held only the empty
template, and its daily memory folder was empty. What the agent knew in
conversation 2 came from Hindsight's `recall`.
