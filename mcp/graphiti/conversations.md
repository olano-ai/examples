# The four conversations

Run on 2026-12-30, each one started fresh: the agent had no access to the
earlier ones except through Graphiti. Messages, tool calls and replies are
copied from the transcripts. Olano's transcript keeps only the start of a long
tool result, so each search below shows the first one or two facts returned, not
all of them; every fact is in [what-graphiti-stored.md](what-graphiti-stored.md).
The `custom_extraction_instructions` argument, the same in all three
`add_memory` calls, is shown once. Long dashes in document names are replaced by
a colon because this repository does not use that character.

## 1. The contract

**Account manager:**

> Please file this contract.
>
> SERVICE AGREEMENT. Rowan Street Coffee and Fennimore Studio. Signed 18 February 2025, effective 1 March 2025.
> 1. Fee: $1,200 per month for two machines and beans.
> 2. Payment: invoices are due within 30 days.
> 3. Notice: either side may end the agreement with 60 days' written notice.
> 4. Service: a broken machine is repaired within 2 working days.

**Tool call: `add_memory`**

```json
{
  "name": "Fennimore Studio service agreement",
  "episode_body": "From 1 March 2025, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,200 for two machines and beans. From 1 March 2025, Fennimore Studio pays Rowan Street Coffee invoices within 30 days. From 1 March 2025, Fennimore Studio and Rowan Street Coffee can each end the agreement with 60 days' written notice. From 1 March 2025, Rowan Street Coffee repairs a broken machine within 2 working days for Fennimore Studio.",
  "group_id": "fennimore-studio",
  "source": "text",
  "source_description": "Service Agreement signed 18 February 2025",
  "reference_time": "2025-03-01T00:00:00Z",
  "custom_extraction_instructions": "Make one fact per sentence and keep both company names in it. Copy the words 'replacing the previous ...' with the old value into the fact. Such a sentence states the new value: set valid_at to its start date and leave invalid_at null."
}
```

```text
{"message":"Episode 'Fennimore Studio service agreement' queued for processing in group 'fennimore-studio'"}
```

**Agent:**

> Filed **Fennimore Studio’s Service Agreement**, effective **1 March 2025**, in its customer record:
>
> - **Fee:** $1,200 per month for two machines and beans.
> - **Payment:** Invoices due within 30 days.
> - **Notice:** Either side may end the agreement with 60 days’ written notice.
> - **Service:** Rowan Street Coffee will repair a broken machine within 2 working days.

## 2. Amendment 1

**Account manager:**

> Please file this one too, for the same customer.
>
> AMENDMENT 1 to the Service Agreement between Rowan Street Coffee and Fennimore Studio. Signed 12 September 2025, effective 1 October 2025.
> 1. The fee becomes $1,650 per month, because a third machine is added.
> 2. Invoices are now due within 45 days instead of 30.
> All other terms stay the same.

**Tool call: `search_memory_facts`**

```json
{
  "query": "monthly fee and invoice payment due terms between Fennimore Studio and Rowan Street Coffee immediately before 1 October 2025",
  "group_ids": "fennimore-studio",
  "max_facts": 10
}
```

Returned (first facts only):

```text
2025-03-01 to now: From 1 March 2025, Fennimore Studio pays Rowan Street Coffee invoices within 30 days.
2025-03-01 to now: From 1 March 2025, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,200 for two machines and beans.
```

**Tool call: `add_memory`**

```json
{
  "name": "Amendment 1 to Service Agreement: Fennimore Studio",
  "episode_body": "From 1 October 2025, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,650 for three machines and beans, replacing the previous monthly fee of $1,200 for two machines and beans. From 1 October 2025, Fennimore Studio pays Rowan Street Coffee invoices within 45 days, replacing the previous invoice payment term of 30 days.",
  "group_id": "fennimore-studio",
  "source": "text",
  "source_description": "AMENDMENT 1 to the Service Agreement between Rowan Street Coffee and Fennimore Studio, signed 12 September 2025 and effective 1 October 2025",
  "reference_time": "2025-10-01T00:00:00Z",
  "custom_extraction_instructions": "(same text as above)"
}
```

```text
{"message":"Episode 'Amendment 1 to Service Agreement: Fennimore Studio' queued for processing in group 'fennimore-studio'"}
```

**Agent:**

> Filed **Amendment 1 to the Service Agreement** for Fennimore Studio, effective 1 October 2025:
>
> - Monthly fee: **$1,650** for three machines and beans, replacing the previous **$1,200** for two machines and beans.
> - Invoice payment: due within **45 days**, replacing the previous **30-day** term.

## 3. Amendment 2

**Account manager:**

> And the latest one for Fennimore Studio.
>
> AMENDMENT 2 to the Service Agreement between Rowan Street Coffee and Fennimore Studio. Signed 5 June 2026, effective 1 July 2026.
> 1. The fee becomes $1,540 per month in return for a 12-month commitment.
> 2. The notice period becomes 90 days instead of 60.
> All other terms stay the same.

**Tool call: `grep`**

```json
{
  "pattern": "search_memory_facts",
  "path": "(the agent's workspace)",
  "output_mode": "files_with_matches"
}
```

```text
No matches found
```

**Tool call: `search_memory_facts`**

```json
{
  "query": "Fennimore Studio Service Agreement monthly fee monthly commitment notice period",
  "group_ids": "fennimore-studio",
  "max_facts": 10
}
```

Returned (first facts only):

```text
2025-03-01 to now: From 1 March 2025, Fennimore Studio can end the agreement with Rowan Street Coffee with 60 days' written notice.
```

**Tool call: `add_memory`**

```json
{
  "name": "Amendment 2 to Service Agreement",
  "episode_body": "From 1 July 2026, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,540 in return for a 12-month commitment, replacing the previous monthly fee of $1,650 for three machines and beans. From 1 July 2026, Fennimore Studio can end the agreement with Rowan Street Coffee with 90 days' written notice, replacing the previous notice period of 60 days. From 1 July 2026, Rowan Street Coffee can end the agreement with Fennimore Studio with 90 days' written notice, replacing the previous notice period of 60 days.",
  "source": "text",
  "source_description": "AMENDMENT 2 to the Service Agreement between Rowan Street Coffee and Fennimore Studio, signed 5 June 2026; effective 1 July 2026.",
  "group_id": "fennimore-studio",
  "reference_time": "2026-07-01T00:00:00Z",
  "custom_extraction_instructions": "(same text as above)"
}
```

```text
{"message":"Episode 'Amendment 2 to Service Agreement' queued for processing in group 'fennimore-studio'"}
```

**Agent:**

> Filed **Amendment 2 to the Service Agreement** for Fennimore Studio, effective **1 July 2026**:
>
> - Monthly fee: **$1,540**, in return for a **12-month commitment**, replacing the previous $1,650 monthly fee for three machines and beans.
> - Notice: **90 days** for either party, replacing the previous 60-day notice period.
>
> The amendment says all other terms stay the same.

## 4. The question

**Account manager:**

> Fennimore Studio is disputing two old invoices, one from August 2025 and one from January 2026. For each, what monthly fee and payment deadline applied at the time? And what are all of their terms today?

**Tool call: `search_memory_facts`**

```json
{
  "query": "Fennimore Studio payment deadline",
  "group_ids": "fennimore-studio",
  "max_facts": 10
}
```

Returned (first facts only):

```text
2025-03-01 to 2025-10-01: From 1 March 2025, Fennimore Studio pays Rowan Street Coffee invoices within 30 days.
2025-10-01 to now: From 1 October 2025, Fennimore Studio pays Rowan Street Coffee invoices within 45 days, replacing the previous invoice payment term of 30 days.
```

**Tool call: `search_memory_facts`**

```json
{
  "query": "Fennimore Studio monthly fee",
  "group_ids": "fennimore-studio",
  "max_facts": 10
}
```

Returned (first facts only):

```text
2026-07-01 to now: From 1 July 2026, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,540 in return for a 12-month commitment, replacing the previous monthly fee of $1,650 for three machines and beans.
```

**Tool call: `search_memory_facts`**

```json
{
  "query": "Fennimore Studio notice termination",
  "group_ids": "fennimore-studio",
  "max_facts": 10
}
```

Returned (first facts only):

```text
2025-03-01 to 2026-07-01: From 1 March 2025, Fennimore Studio can end the agreement with Rowan Street Coffee with 60 days' written notice.
```

**Tool call: `search_memory_facts`**

```json
{
  "query": "Fennimore Studio service terms",
  "group_ids": "fennimore-studio",
  "max_facts": 10
}
```

Returned (first facts only):

```text
2025-03-01 to 2026-07-01: From 1 March 2025, Fennimore Studio can end the agreement with Rowan Street Coffee with 60 days' written notice.
```

**Tool call: `get_episodes`**

```json
{
  "group_ids": "fennimore-studio",
  "max_episodes": 10
}
```

Returned the filed documents, with the text shown in the `add_memory` calls above.

**Agent:**

> Rowan Street accounts here.
>
> | Invoice period | Monthly fee applied | Payment deadline |
> |---|---:|---|
> | **August 2025** | **$1,200/month** for two machines and beans | **Within 30 days** |
> | **January 2026** | **$1,650/month** for three machines and beans | **Within 45 days** |
>
> **Today’s terms** (effective July 1, 2026):
>
> - **Monthly fee:** $1,540 for a 12-month commitment.
> - **Invoice payment:** Within 45 days.
> - **Ending the agreement:** Either Fennimore Studio or Rowan Street Coffee may end it with 90 days’ written notice.
> - **Machine repairs:** Rowan Street Coffee repairs a broken machine within 2 working days.
>
> **Documents filed:** *Fennimore Studio service agreement* (effective March 1, 2025); *Amendment 1 to Service Agreement: Fennimore Studio* (effective October 1, 2025); *Amendment 2 to Service Agreement* (effective July 1, 2026).
