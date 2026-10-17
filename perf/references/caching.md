# Caching

## Stampedes and coalescing

- **`get → miss → compute → set` with no per-key coordination** → coalesce concurrent misses: singleflight / lease / per-key lock; one computes, others wait or serve stale.
- **Hot key expiring while popular** → serve old value while reloading (`refreshAfterWrite`, soft TTL + hard TTL), or probabilistic early recompute: refresh when `now − Δ·β·ln(rand()) ≥ expiry` (β = 1).
- **Coarse lock as the herd fix** (`@Cacheable(sync=true)`) → acceptable baseline; per-key coalescing scales better.
- **Coalescer keyed on partial inputs** → key must include every input that changes the result (tenant, auth, locale) or results leak across callers.
- **Coalesced call bound to first caller's context** → first caller cancelling cancels everyone; detach cancellation (`context.WithoutCancel`) and add own timeout.
- **Shared result pointer returned to all waiters** → clone before returning or treat as immutable.
- **Coalescing a non-idempotent call** → coalesce reads only.
- **Per-process coalescer treated as global** → N pods still = N misses; add a shared tier or lease in the cache itself.
- **Cold cache after deploy/scale-out** → prewarm with replayed requests or copy from a warm cluster using insert-if-absent.

| Stack | Coalescing API |
|---|---|
| Go | `golang.org/x/sync/singleflight` `Do` / `DoChan` |
| Java (Caffeine) | `LoadingCache.get` (per-key), `refreshAfterWrite`, `expireAfterWrite` |
| Spring | `@Cacheable(sync = true)` |
| Node | per-key in-flight `Map<key, Promise>`; DataLoader for per-request batching |
| Python | per-key `asyncio.Lock` / `asyncio.Future` registry |
| Redis | `SET key lock NX PX ttl` lease; losers wait/poll or serve stale |
| HTTP | `Cache-Control: stale-while-revalidate=N, stale-if-error=N` |

## TTL and eviction

- **Same TTL on every key** → jitter ±5–10 % (`ttl = base + rand() * base * 0.1`) to avoid synchronized expiry.
- **Cache write without TTL** → always set one; TTL, not eviction, bounds the working set.
- **Shortening TTL to fix staleness** → lowers hit rate without fixing consistency; use event/CDC invalidation instead.
- **`maxmemory 0` or `volatile-*` policy with TTL-less keys** → writes fail at the limit; set `maxmemory` with headroom and `allkeys-lru`; alert on `evicted_keys`.
- **Assuming LRU is required** → FIFO ≈ LRU except at tiny cache sizes; prefer simpler/cheaper when metadata matters.
- **Many tiny values** → per-entry metadata can exceed the value; batch small items into one entry or use a compact encoding.

## Invalidation

- **DB write then `cache.set(newValue)`** → reordered fills leave stale values forever; `delete` (idempotent) or version compare-and-set (Lua `EVAL` comparing a row version/timestamp).
- **Delete-then-write with a concurrent fill** → cache rehydrates the old DB value; fix with CDC/binlog-driven invalidation or lease tokens that reject sets after a delete.
- **Invalidation only in app code** → misses conditional `UPDATE ... WHERE` and out-of-band writes; drive invalidation from the change stream.
- **Invalidation in error-handling paths untested** → test them; measure consistency continuously (sample reads vs source of truth).
- **Cache read inside a mutation / read-after-write flow** → bypass cache there; add a per-cache runtime kill switch.
- **Write-through for everything** → most written data is never read; combine lazy load + TTL, write-through only for hot read-after-write keys.
- **Warmer or replicator using `SET`** → resurrects stale values; use `ADD` / `SETNX` (insert-if-absent).
- **Unversioned serialized blobs** → poison pills on deploy; version the format; old code must tolerate new.

## Hot and big keys, Redis commands

| Smell | Fix |
|---|---|
| `KEYS *` | `SCAN` |
| `LRANGE 0 -1`, `ZRANGE 0 -1`, `SMEMBERS` on big sets | bounded ranges, `SSCAN` |
| `DEL` on a big key | `UNLINK` |
| Long Lua script | split or move logic to app |
| `MONITOR`, `KEYS`, `FLUSHALL` in prod | disable via `rename-command` |
| N sequential `GET`s | `MGET` or pipeline, chunk ~10k keys |
| Collection key growing with users/events | split `key:{bucket}`; sharding cannot split one key |
| One hot key saturating a shard | replicate the key across nodes; client-side caching (Redis 6+ tracking); local L1 |
| No slowlog | `slowlog-log-slower-than` < 10 ms, review regularly; `--bigkeys` / `--hotkeys` |

## Negative caching

- **Miss for a nonexistent ID not cached** → cache a sentinel with a shorter TTL; many lookups legitimately return nothing.
- **Negative entries never invalidated on create** → delete the negative key on insert.

## In-process memoization

- **`@cache`, `lru_cache(maxsize=None)`, module-level dict, static `Map`** → unbounded growth; bound size and TTL.
- **`lru_cache` on an instance method** → pins `self` forever; cache a module-level function keyed on primitives.
- **DataLoader at server scope** → cross-request leaks and unbounded memory; one per request.
- **Caching data cheaper than the hop** → a remote cache RTT costs thousands of RAM reads; cache only reused, read-shaped data.
- **No local tier in front of Redis** → L1 in-process (bounded, short TTL) → L2 Redis → DB, with pub/sub invalidation of L1.

| Stack | Bounded local cache |
|---|---|
| Python | `cachetools.TTLCache(maxsize, ttl)`, `lru_cache(maxsize=N)` |
| Node | `lru-cache` with `max` + `ttl` |
| Go | `ristretto`, `otter`, or bounded map with expiry |
| Java | Caffeine `maximumSize` + `expireAfterWrite` |
| Ruby | `ActiveSupport::Cache::MemoryStore(size:)` |

## HTTP and CDN

| Smell | Fix |
|---|---|
| No `Cache-Control` | explicit policy on every response (browser heuristics otherwise) |
| Fingerprinted static assets | `Cache-Control: public, max-age=31536000, immutable` |
| HTML / API responses | `Cache-Control: no-cache` + `ETag` / `Last-Modified` (revalidate) |
| Personalized responses | `Cache-Control: private` (a cookie alone does not make it private) |
| `Vary: User-Agent`, `Vary: *`, `Vary: Cookie` | normalize or remove; variant explosion |
| Full query string in CDN cache key | include only params the origin varies on; strip `utm_*` |
| Origin stall on expiry | `stale-while-revalidate`, `stale-if-error` |

## Operational

- **No hit/miss metrics per cache** → emit hits, misses, latency, evictions; alert on hit-rate drop.
- **Naive fallback to DB on cache outage** → the DB cannot take full load; rate-limit the fallback, load-test with cache disabled, shed instead.

## Review checklist

- [ ] Every cache write has a TTL with jitter?
- [ ] Misses on hot keys coalesced (singleflight/lease/refresh-ahead)?
- [ ] Coalescer key includes every input that changes the result?
- [ ] Invalidation uses delete or versioned CAS, never blind `set` after write?
- [ ] Negative results cached with short TTL and cleared on create?
- [ ] In-process caches bounded in size and scoped (per request where needed)?
- [ ] No `KEYS`, unbounded range reads, or `DEL` on big keys?
- [ ] N Redis reads collapsed into `MGET`/pipeline?
- [ ] HTTP responses carry explicit `Cache-Control`; static assets immutable; personalized private?
- [ ] Hit/miss metrics emitted; behavior under cache outage bounded?
