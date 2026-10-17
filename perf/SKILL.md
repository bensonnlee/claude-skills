---
name: perf
description: Performance checklist and references for database queries, caching, concurrency, network/API calls, frontend rendering, and hot loops. Use when the user mentions performance, slow, optimize, speed up, N+1, latency, throughput, timeouts, p99, or load; when diagnosing or reviewing slow code; or when adding a query, cache, remote call, or loop over a result set.
---

# perf

Load only the reference files that match the diff. Do not read all of them.

## Universal checklist

1. Call inside a loop over a result set (DB, cache, HTTP) → batch it.
2. Resource without a bound (pool, queue, fan-out, cache size, body size, regex) → bound it.
3. Shared expiry or retry without jitter → add jitter.
4. Remote call without connect + read timeout → add one; propagate the deadline.
5. Retryable write without an idempotency key → add one.
6. External call inside a DB transaction → move it out.
7. `await` of independent ops in sequence → run concurrently with a concurrency cap.
8. Sync/CPU work on an event loop or UI thread → offload or chunk.
9. New connection, client, or pool constructed per request → hoist and reuse.
10. Any "optimization" without a profile and a multi-run benchmark → measure first.

## Routing

| Diff touches | Read |
|---|---|
| SQL, ORM calls, migrations, indexes, transactions, connection pools, bulk writes, sharding | `references/database.md` |
| Redis/memcache, `@cache`/memoize, TTLs, invalidation, CDN/`Cache-Control`, DataLoader | `references/caching.md` |
| Loops, data structures, memory/GC, async/threads/goroutines, streams, logging, serialization, serverless handlers | `references/runtime.md` |
| HTTP/gRPC clients, API endpoints, GraphQL, retries, timeouts, circuit breakers, queues, webhooks, fan-out | `references/network-api.md` |
| HTML/CSS/JS delivery, images/fonts, React/Next.js components, DOM manipulation, mobile UI threads | `references/frontend.md` |
| Task is "diagnose/optimize something slow", benchmarks, load tests, metrics, CI budgets | `references/measure.md` |

Multiple areas touched → load each matching file. Review output: list findings as `file:line — smell → fix`, ordered by impact.
