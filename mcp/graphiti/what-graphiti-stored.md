# What Graphiti stored for Fennimore Studio

The ten facts in the group `fennimore-studio` after the three documents, read
from the graph on 2026-12-30 with the query at the end. `valid_at` is when a
fact started to apply, `invalid_at` when it stopped. An empty `invalid_at`
means it still applies.

| valid_at | invalid_at | Fact |
|---|---|---|
| 2025-03-01 | 2026-07-01 | From 1 March 2025, Fennimore Studio can end the agreement with Rowan Street Coffee with 60 days' written notice. |
| 2025-03-01 | 2025-10-01 | From 1 March 2025, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,200 for two machines and beans. |
| 2025-03-01 | 2025-10-01 | From 1 March 2025, Fennimore Studio pays Rowan Street Coffee invoices within 30 days. |
| 2025-03-01 | 2026-07-01 | From 1 March 2025, Rowan Street Coffee can end the agreement with Fennimore Studio with 60 days' written notice. |
| 2025-03-01 |  | From 1 March 2025, Rowan Street Coffee repairs a broken machine for Fennimore Studio within 2 working days. |
| 2025-10-01 | 2026-07-01 | From 1 October 2025, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,650 for three machines and beans, replacing the previous monthly fee of $1,200 for two machines and beans. |
| 2025-10-01 |  | From 1 October 2025, Fennimore Studio pays Rowan Street Coffee invoices within 45 days, replacing the previous invoice payment term of 30 days. |
| 2026-07-01 |  | From 1 July 2026, Fennimore Studio can end the agreement with Rowan Street Coffee with 90 days' written notice, replacing the previous notice period of 60 days. |
| 2026-07-01 |  | From 1 July 2026, Fennimore Studio pays Rowan Street Coffee a monthly fee of $1,540 in return for a 12-month commitment, replacing the previous monthly fee of $1,650 for three machines and beans. |
| 2026-07-01 |  | From 1 July 2026, Rowan Street Coffee can end the agreement with Fennimore Studio with 90 days' written notice, replacing the previous notice period of 60 days. |

Nobody typed the `invalid_at` dates: Graphiti set each one when a later document
said the term was replaced.

```bash
docker exec graphiti redis-cli GRAPH.QUERY fennimore-studio \
  "MATCH (a)-[r:RELATES_TO]->(b) RETURN r.fact, r.valid_at, r.invalid_at ORDER BY r.valid_at"
```
