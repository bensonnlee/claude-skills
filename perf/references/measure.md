# Measure

## Profile first

- **Guessing the bottleneck** → bottlenecks occur in surprising places; state the problem, profile, then change.
- **Method order** → USE per resource (utilization, saturation, errors; > 70% utilization is already risky, any saturation matters) → RED per service (rate, errors, duration) → CPU flame graph + off-CPU profile → understand every frame > 1% → change one thing.
- **Anti-methods** → streetlight (only familiar tools), drunk man (random changes), traffic light (green dashboard = healthy), passive benchmarking (never comparing to a baseline).
- **Order of attack for a hot path** → don't do it; do it once; do it less; do it later (async); do it concurrently; do it cheaper.
- **Where-time-goes profiling for throughput questions** → causal profiling (which function's speedup actually moves end-to-end latency); fixes are usually tiny once found.
- **Micro-optimizing without a profile** → skip; optimize only the measured critical few percent, but do take a measured 10%+ in hot code.

| Stack | Profiler |
|---|---|
| Node | `--cpu-prof`, `--heap-prof`, `clinic flame`, `0x` |
| Python | `cProfile`, `py-spy` (sampling, prod-safe), `-X perf` (3.12+), `tracemalloc` |
| Go | `pprof` (`cpu`, `heap`, `block`, `mutex`), `go test -bench -benchmem -cpuprofile` |
| Java | async-profiler, JFR, JMH |
| Ruby | `stackprof`, `rbspy`, `memory_profiler` |
| DB | `EXPLAIN (ANALYZE, BUFFERS)`, `pg_stat_statements`, slow query log |
| Browser | DevTools Performance panel, Lighthouse, `PerformanceObserver` (`longtask`, LCP, INP) |

## Metrics and percentiles

- **Averages as the latency metric** → percentiles (p50/p95/p99/p99.9); a 100 ms mean can hide 1% at 5 s.
- **Success and failure latency mixed** → separate histograms; fast errors flatter the mean.
- **Linear histogram buckets** → exponential buckets (~3× apart) spanning expected range.
- **Alerting on long-window averages** → alert on short-window p99 and error rate.
- **Unbounded metric labels** (user IDs, raw URLs, request IDs) → series explosion; route to traces/logs.
- **No per-dependency latency** → RED per downstream call, tagged by endpoint.
- **Optimizing the convenient metric** (DOMContentLoaded, mean) → the user-perceived metric (LCP, INP, above-the-fold ready) or business outcome.

## Benchmarking pitfalls

- **Benchmark discards its result** → compiler deletes the work; return it, use a sink/`Blackhole`, include an empty baseline.
- **No warmup** → JIT, caches, connection pools cold; discard initial iterations.
- **Single run** → run `-count=10`; compare with a stats tool (`benchstat`); variance > 5% = unreliable; link order and env size alone can swing results tens of percent.
- **Claiming wins under ~10% without statistics** → likely noise; demand confidence intervals.
- **Closed-loop load generator** (next request waits for previous response) → coordinated omission under-reports tail latency; use constant-rate open-loop (`wrk2`, k6 `constant-arrival-rate`), measure from intended send time.
- **Load test from one client against a warmed cache** → realistic key distribution, cold-cache scenario, cache-disabled scenario.
- **Benchmark on laptop, ship to containers** → benchmark on production-like CPU/memory limits and data volume.
- **Benchmark win taken as production win** → canary / shadow traffic before rollout; microbenchmarks overstate.
- **Measuring latency while shedding** → exclude rejected requests from latency histograms; report goodput.

## Little's law and sizing

- **Concurrency = arrival rate × latency** (`L = λ × W`); size pools, worker counts, and limits from it.
- **DB pool** → `≈ cores × 2 + spindles`; more connections raise contention, not throughput.
- **Thread/worker pool for I/O-bound work** → `cores × (1 + wait_time / compute_time)`; for CPU-bound → `cores`.
- **Queue depth** → `queue ≈ λ × acceptable_wait`; beyond that reject.
- **Timeout** → set at dependency p99.9; verify `timeout × concurrency` fits the pool.
- **Static limits** → re-derive after autoscale or hardware change; prefer adaptive limits.
- **Reference latencies** → L1 ~1 ns, RAM ~100 ns, SSD random read ~16 µs, datacenter RTT ~0.5 ms, disk seek ~3 ms, cross-continent RTT ~150 ms; a remote cache hop costs thousands of RAM reads.

## Budgets and CI gates

- **No performance budget** → numeric budgets per surface: p99 latency per endpoint, bundle size per route, LCP/INP/CLS at p75, query count per request.
- **Budgets unenforced** → CI gates: Lighthouse CI assertions, `bundlesize`/`size-limit`, benchmark regression thresholds, k6 thresholds.
- **N+1 regressions ship silently** → query-count assertions in tests (table below); raise on lazy load in test env.
- **No regression benchmark for the hot path** → keep a small benchmark suite; compare against stored baseline with statistics.

| Stack | Query-count assertion |
|---|---|
| Django | `with self.assertNumQueries(n):`; `django-assert-num-queries` |
| Rails | `assert_queries(n)` (ActiveRecord test helper); Bullet `raise = true` in test |
| SQLAlchemy | event listener counting `before_cursor_execute`; `raiseload("*")` |
| Prisma | `$on('query')` counter in tests |
| Hibernate | `hibernate.generate_statistics` + `getQueryExecutionCount()` |
| Node generic | wrap driver with a counting proxy in tests |

## Canaries and rollout

- **Big-bang rollout of a "faster" change** → canary a small % with p99/error comparison; automated rollback on regression.
- **Database/cache migration without verification** → dark reads (double-read, compare, log diffs) before cutover; shadow traffic for new query planners.
- **Perf test only pre-release** → continuous production profiling (sampling) and latency SLOs.
- **A/B without randomization** → before/after comparisons are confounded; randomize when attributing business impact.

## Review checklist

- [ ] Is there a profile or trace identifying the hot spot before the change?
- [ ] Is the metric a percentile (p95/p99) of successful requests, not a mean?
- [ ] Were benchmarks run multiple times with warmup and statistical comparison?
- [ ] Did the benchmark consume its results and include a baseline?
- [ ] Was load generated open-loop at constant rate?
- [ ] Are pool/limit/timeout sizes derived from Little's law or measured capacity?
- [ ] Is a budget or CI gate (bundle, query count, latency) added or updated?
- [ ] Are metric labels bounded?
- [ ] Is the rollout canaried with automatic comparison against baseline?
- [ ] Does the change target the user-perceived metric rather than a proxy?
