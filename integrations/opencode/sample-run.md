# Sample run

Two turns with Folio on 2026-12-10, as described in the README's "About the
sample". Everything below is what the run recorded, with three edits: OpenCode's
replies used em dashes, which are replaced here with a colon; the path of the
throwaway Olano home is shortened to `<home>`; and the tool calls' arguments
are laid out on several lines.

Each turn's messages went through Olano's agent runner from a script. Folio
decided on its own to call `coding_agent_run` and wrote the task it passed.

## Turn 1

**You:**

> Members are not getting their 10% discount on a basket of exactly 30.00. The shop's code is in projects/shop. Have OpenCode find the cause, fix it and run the tests.

**Folio calls `coding_agent_run`:**

```json
{
  "task": "Investigate why members do not receive their 10% discount for a basket priced exactly 30.00. Find the root cause, implement a fix, and run the relevant tests (plus the full test suite if practical). Report cause, changed files, and test results. Do not make unrelated changes.",
  "workdir": "projects/shop",
  "model": "openai/gpt-6-luna",
  "mode": "build",
  "timeout_minutes": 30
}
```

**The tool's result** (what Folio read):

```text
OpenCode finished (end_turn) in 106s · model openai/gpt-6-luna · mode build · ran in the sandbox
Session: 2026-12-10/103813-opencode (pass it as resume_session_id to continue)

Its reply:
Root cause: `basket_total` used `subtotal > MEMBER_THRESHOLD`, so a basket exactly at 30.00 did not qualify for the discount despite the stated “30.00 or more” rule.

Changed `pricing.py` to use `>=`, allowing members with a 30.00 basket to receive the 10% discount.

Tests: `python -m unittest -v`: all 4 tests pass.

What it did (7 steps):
- search: **/*
- search: discount|member|30\.00|10%
- read: pricing.py
- read: test_pricing.py
- execute: python -m unittest -v
- edit: pricing.py
- execute: python -m unittest -v

Changes in the folder (git):
M pricing.py
pricing.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)

Usage: {"used": 6845, "size": 1050000, "cost": {"amount": 0.0014827199999999999, "currency": "USD"}}

Full transcript: <home>/agents/folio/workspace/.olano/coding-agents/2026-12-10/103813-opencode.json
```

**Folio:**

> I’m Folio. OpenCode found the cause: the member discount check used `>` instead of `>=`, so a basket totaling exactly 30.00 didn’t qualify.
>
> It changed `pricing.py` to include baskets at the 30.00 threshold. All 4 tests pass with `python -m unittest -v`.

## Turn 2

**You:**

> Now have OpenCode add a test for a member basket of exactly 40.00, in the same session, and run the tests again.

**Folio calls `coding_agent_run`:**

```json
{
  "task": "Following up on the existing discount fix: add a test covering a member basket totaling exactly 40.00, then run the tests again and report the change and results. Avoid unrelated changes.",
  "workdir": "projects/shop",
  "model": "openai/gpt-6-luna",
  "mode": "build",
  "timeout_minutes": 20,
  "resume_session_id": "2026-12-10/103813-opencode"
}
```

**The tool's result** (what Folio read):

```text
OpenCode finished (end_turn) in 8s · model openai/gpt-6-luna · mode build · ran in the sandbox
Session: 2026-12-10/103826-opencode (pass it as resume_session_id to continue)

Its reply:
Added `test_member_basket_exactly_forty` in `test_pricing.py`. It verifies that a member’s 40.00 basket receives the 10% discount and free shipping, for a total of 36.00.

Tests: `python -m unittest -v`: all 5 tests pass.

What it did (2 steps):
- edit: test_pricing.py
- execute: python -m unittest -v

Changes in the folder (git):
M pricing.py
 M test_pricing.py
pricing.py      | 2 +-
 test_pricing.py | 3 +++
 2 files changed, 4 insertions(+), 1 deletion(-)

Usage: {"used": 7379, "size": 1050000, "cost": {"amount": 0.0019071599999999998, "currency": "USD"}}

Full transcript: <home>/agents/folio/workspace/.olano/coding-agents/2026-12-10/103826-opencode.json
```

**Folio:**

> OpenCode added `test_member_basket_exactly_forty` in `test_pricing.py`. It checks that a member’s 40.00 basket gets the 10% discount and free shipping, for a final total of 36.00.
>
> All 5 tests pass with `python -m unittest -v`.

## The project afterwards

`git status --short` in `projects/shop` after both turns (nothing was staged):

```text
 M pricing.py
 M test_pricing.py
```

`git diff` against the commit made in step 2:

```diff
 pricing.py      | 2 +-
 test_pricing.py | 3 +++
 2 files changed, 4 insertions(+), 1 deletion(-)

diff --git a/pricing.py b/pricing.py
index b204d30..345f4d1 100644
--- a/pricing.py
+++ b/pricing.py
@@ -14,7 +14,7 @@ def basket_total(prices: list[float], member: bool = False) -> float:
     """
     subtotal = sum(prices)
     total = subtotal
-    if member and subtotal > MEMBER_THRESHOLD:
+    if member and subtotal >= MEMBER_THRESHOLD:
         total = subtotal * (1 - MEMBER_DISCOUNT)
     if subtotal < FREE_SHIPPING_FROM:
         total += SHIPPING
diff --git a/test_pricing.py b/test_pricing.py
index 28c62ef..e2bd80e 100644
--- a/test_pricing.py
+++ b/test_pricing.py
@@ -16,6 +16,9 @@ class BasketTotalTest(unittest.TestCase):
     def test_free_shipping_from_forty(self):
         self.assertEqual(basket_total([25.00, 15.00]), 40.00)
 
+    def test_member_basket_exactly_forty(self):
+        self.assertEqual(basket_total([25.00, 15.00], member=True), 36.00)
+
     def test_member_large_basket(self):
         self.assertEqual(basket_total([30.00, 20.00], member=True), 45.00)
```
