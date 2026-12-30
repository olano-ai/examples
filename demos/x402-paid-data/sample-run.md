# Sample run

Both conversations are with the `saltmarsh` agent on 2026-12-30, in Manual mode,
each in a new chat. Saltmarsh Kayaks, Brightwater Tides and Harwick Bay are made
up. Replies are copied from the runs; the agent's long dashes between numbers are
hyphens here. Olano adds `[trusted=false]` to every MCP result; it is left out.

The approved payment settled on the public Base Sepolia test network, through the
x402.org test service.

## Approved

**You:**

> Can I run a beginner lesson at Harwick Bay on Saturday, and what is the best two-hour slot?

**`check_price`** `{"url": "http://localhost:4021/catalog"}` returned the free page:

```json
{"paid": false, "content": {"seller": "Brightwater Tides (made up)", "free": {"harwick-bay": "Saturday: one high tide around midday, breezy later."}, "paid": [{"path": "/reports/harwick-bay", "about": "Hour-by-hour tide height and wind"}]}}
```

**Agent:**

> I need the hourly report to verify the beginner thresholds and choose a two-hour window. It costs what Brightwater lists for that report.

**`check_price`** `{"url": "http://localhost:4021/reports/harwick-bay"}` returned the price:

```json
{"paid": true, "price_usd": "0.02", "pay_to": "0xc123724e985d83cd178081fdd6a742f5b2383127", "network": "Base Sepolia (test money)", "about": "Hour-by-hour tide and wind for Harwick Bay, Saturday"}
```

**Agent:**

> I want to buy Brightwater's Harwick Bay Saturday hourly tide-and-wind report for $0.02 (Base Sepolia test money).

Olano paused and showed the [approval card](approval-card.webp). After the
approval, **`buy_data`** ran and returned the nine hourly rows, with:

```json
{"paid_usd": "0.02", "spent_so_far_usd": "0.02", "transaction": "https://sepolia.basescan.org/tx/0x39d6f3639077e463ee795703f39eae2db2bd90d0f72c19d5780d2e9efa3dd854"}
```

**Agent:**

> Yes. **The best two-hour slot is 10:00-12:00 Saturday**: the tide is at least 2.0 m and wind stays at or below 10 knots throughout those hours. At 13:00 the wind rises to 13 knots, so I wouldn't extend the lesson later.
>
> I paid **$0.02** for the hourly report (Base Sepolia test money). Transaction: https://sepolia.basescan.org/tx/0x39d6f3639077e463ee795703f39eae2db2bd90d0f72c19d5780d2e9efa3dd854

Read back from the network afterwards: the agent's wallet went from 20.00 to 19.98
test USDC, and the seller's from 0 to 0.02.

## Rejected

The same question and the same two price checks, then the approval was rejected.
Nothing was signed, and the purchase record has no entry for it.

**Agent:**

> I couldn't verify whether a beginner lesson is suitable or identify the best two-hour slot: the free listing only says there's one high tide around midday and it gets breezy later. The detailed Saturday report costs $0.02, but the purchase was rejected, so I didn't receive the hourly tide and wind data.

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
