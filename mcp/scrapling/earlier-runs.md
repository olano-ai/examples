# Two earlier runs, and what they taught

Both ran on 2026-12-10, minutes before [the run in the README](price-check-output.md),
against the same pages and with the same system prompt. Both used this message:

> Please do this week's competitor price check and give me the comparison table. Which teas are we the most expensive on?

The replies are copied without changes.

## Run 1: all 17 Scrapling tools switched on

Same calls as run 3 (three `make_request` at once, then `browser_fetch_once`
on Kettlewisp), except that here the agent asked for plain text
(`"extraction_type": "text", "main_content_only": true`) instead of the
default Markdown.
22 seconds in all; 92,595 tokens (92,205 in, 390 out).

> ## This week’s competitor price check
>
> | Tea | Lanternfly Teas | Hollowbrook Leaf Co. | Kettlewisp Tea House | Driftpine Tea Merchants | Cheapest shop |
> |---|---:|---:|---:|---:|---|
> | Sencha 100 g | $14.50 | $13.90 | $15.00 | $12.95 (sale; regular $14.80) | Driftpine |
> | Assam Breakfast 100 g | $9.80 | $10.50 | $9.20 | $9.60 | Kettlewisp |
> | Jasmine Pearls 50 g | $16.00 | $15.25 | $17.40 | $16.50 | Hollowbrook |
> | Earl Grey 100 g | $10.20 | $9.95 | $10.80 | $10.40 | Hollowbrook |
>
> **We’re the most expensive on Assam Breakfast** among the four shops, at $9.80. We’re not the most expensive on the other teas.

## Run 2: 15 tools switched off (the configuration in agent.json5)

Same four calls. 25 seconds in all; 78,719 tokens (78,341 in, 378 out).

> ## This week’s competitor price check
>
> | Tea | Lanternfly | Hollowbrook | Kettlewisp | Driftpine | Cheapest shop |
> |---|---:|---:|---:|---:|---|
> | Sencha 100 g | $14.50 | $13.90 | $15.00 | $12.95* | **Driftpine** |
> | Assam Breakfast 100 g | $9.80 | $10.50 | $9.20 | $9.60 | **Kettlewisp** |
> | Jasmine Pearls 50 g | $16.00 | $15.25 | $17.40 | $16.50 | **Hollowbrook** |
> | Earl Grey 100 g | $10.20 | $9.95 | $10.80 | $10.40 | **Hollowbrook** |
>
> **Lanternfly is most expensive on Assam Breakfast** among the four shops: $9.80, compared with Kettlewisp at $9.20. We’re not the most expensive on the other teas.
>
> \* Driftpine listed Sencha at $14.80 with a $12.95 winter sale price; I used the sale price for the comparison.

## What they show

- **The tables were right; the sentence under them was wrong.** Lanternfly is
  not the most expensive on Assam Breakfast: Hollowbrook charges $10.50. Both
  runs answered "most expensive" as if it meant "not the cheapest". Asking the
  question in plainer words ("On which teas is our price the highest of the four
  shops?") gave the right answer in run 3. Check a summary sentence against its
  own table before acting on it.
- **Fewer tools, fewer tokens.** Each run made three model calls. With all 17
  tools on, each call started at about 30,300 input tokens; with 2 tools on,
  about 25,700. Over the run that is 92,595 against 78,719 tokens, about 15%
  less, for the same four tool calls.
