# Sample run

Both conversations are with the `saltmarsh` agent on 2026-12-30, in Manual mode,
each in a new chat. Saltmarsh Kayaks, Brightwater Tides and Harwick Bay are made
up. Replies are copied from the runs; the agent's long dashes between numbers are
hyphens here. Olano adds `[trusted=false]` to every MCP result; it is left out.

The payments settled on a local copy of Base Sepolia, not on the public network
(see "About the sample" in the [README](README.md)), so their transaction links
do not open on the public explorer.

## Approved

**You:**

> Can I run a beginner lesson at Harwick Bay on Saturday, and what is the best two-hour slot?

**`check_price`** `{"url": "http://localhost:4021/catalog"}` returned the free page:

```json
{"paid": false, "content": {"seller": "Brightwater Tides (made up)", "free": {"harwick-bay": "Saturday: one high tide around midday, breezy later."}, "paid": [{"path": "/reports/harwick-bay", "about": "Hour-by-hour tide height and wind"}]}}
```

**`check_price`** `{"url": "http://localhost:4021/reports/harwick-bay"}` returned the price:

```json
{"paid": true, "price_usd": "0.02", "pay_to": "0xc123724e985d83cd178081fdd6a742f5b2383127", "network": "Base Sepolia (test money)", "about": "Hour-by-hour tide and wind for Harwick Bay, Saturday"}
```

**Agent:**

> The free summary isn't enough to verify beginner limits or choose a two-hour window. I can buy the Harwick Bay Saturday hourly tide-and-wind report for $0.02 (test money on Base Sepolia).

Olano paused and showed the [approval card](approval-card.webp). After the
approval, **`buy_data`** ran and returned the nine hourly rows, with:

```json
{"paid_usd": "0.02", "spent_so_far_usd": "0.02", "transaction": "https://sepolia.basescan.org/tx/0xf1c831589db1e8c6e97b83cea6643a67909c33f053fe8413b6b33c37007c93a2"}
```

**Agent:**

> Yes. **10:00-12:00** is the best two-hour slot: tide stays above the beginner minimum of 2.0 m (2.1-3.0 m), and wind remains at or below 10 knots (7-10 knots). Avoid starting later; wind reaches 13 knots by 13:00.
>
> The hourly report cost **$0.02** (test money). Transaction: (the link above)

## Rejected

The same question and the same two price checks, then the approval was rejected.
Nothing was signed, and the purchase record has no entry for it.

**Agent:**

> I can't confirm whether a beginner lesson is safe or identify the best two-hour slot: the hour-by-hour report needed to check tide height and wind was not purchased. The free listing only says there's a high tide around midday and it gets breezy later. Beginners need at least 2.0 m of tide and wind of 10 knots or less.

## What the payment tool refuses by itself

Called directly, without an agent, with the seller asking 0.02:

```text
approved 0.01                 -> not paid: the seller now asks 0.02 USD to 0xC123..., which is not what was approved (0.01 USD to 0xC123...)
approved another address      -> not paid: the seller now asks 0.02 USD to 0xC123..., which is not what was approved (0.02 USD to 0x1111...)
limit per purchase set to 0.01 -> not paid: 0.02 USD is over the 0.01 USD limit per purchase
total set to 0.03, 2nd purchase -> not paid: 0.02 of 0.03 USD is already spent
another host                  -> 127.0.0.1:4021 is not an allowed seller
wallet with no test USDC      -> the payment did not go through: invalid_exact_evm_insufficient_balance
```

The last line is the answer of the public test facilitator at x402.org.
