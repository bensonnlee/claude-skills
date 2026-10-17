# Network and API

## API shape, batching, pagination

- **Per-item backend call in a resolver or loop** → batch endpoint / `WHERE id IN (...)` / per-request DataLoader.
- **Sequential calls to independent services** → issue in parallel with a concurrency cap.
- **Response carrying fields the client never reads** → field selection / sparse fieldsets; trim payloads.
- **Unbounded list or depth in GraphQL** → required pagination args, depth and complexity limits, persisted queries over GET for CDN caching.
- **Offset pagination at the API** → opaque cursor (keyset underneath).
- **Uncompressed text responses** → Brotli (or gzip) for responses > ~1.4 KiB.
- **HTTP/1.1 workarounds on HTTP/2** (domain sharding, sprites, concatenation) → remove; one multiplexed connection.
- **Per-item handoff through an orchestrator or object store** → in-process or in-memory handoff; cost scales with item count otherwise.
- **Chatty request/response for streaming data** → server streaming / long-lived connection.

## Timeouts and deadlines

- **Remote call with no timeout** → set connect + read timeouts on every call (`requests` has none by default; Node client `timeout` is idle-only).
- **Timeout chosen arbitrarily** → set near the dependency's p99.9; a timeout ≫ mean latency (1000×) is a hang, not a bound.
- **Deadline not propagated** → pass remaining deadline downstream (`context`, gRPC deadline, header); cancel the whole tree when the caller gives up.
- **Work continuing after client disconnect** → check cancellation before expensive steps.

| Stack | Timeouts |
|---|---|
| Python | `requests.get(url, timeout=(connect, read))`; `httpx.Timeout(connect=, read=)`; `asyncio.timeout()` |
| Node | `AbortSignal.timeout(ms)` with `fetch`; `undici` `headersTimeout`/`bodyTimeout`; `http.request({timeout})` is idle-only |
| Go | `context.WithTimeout`; `http.Client{Timeout}`; `net.Dialer{Timeout}`; `Transport.ResponseHeaderTimeout` |
| Java | `HttpClient.connectTimeout`, `HttpRequest.timeout`; OkHttp `connectTimeout`/`readTimeout`/`callTimeout` |
| gRPC | per-call deadline, always; propagate via context |

## Retries

- **Exponential backoff without jitter** → full jitter: `sleep = random(0, min(cap, base × 2^attempt))`.
- **Retries at every layer** → amplification (3 retries × 5 layers = 243×); retry at one layer only, usually the edge or the innermost.
- **Unbounded retries** → cap attempts (2–3) and use a retry budget (token bucket: +0.1 per success, −1 per retry; stop retrying when empty).
- **Retrying 4xx or non-idempotent calls** → never retry 4xx; retry writes only with an idempotency key.
- **Retrying immediately after a timeout** → treat timeout as failure signal; back off, then retry once.

## Idempotency

- **Retryable write without a key** → client sends `Idempotency-Key` (UUID); server stores first response keyed on it and replays; prune after ≥ 24 h.
- **Multi-step side effects in one request** → record recovery points per step under the key; resume, do not redo.
- **Key scoped only to request body** → scope to caller + key; reject reuse with a different body.

## Circuit breakers and load shedding

- **Unbounded request queue under overload** → bound by queue *age* and size; reject early (503 + `Retry-After`) past the in-flight threshold; LIFO or CoDel for the queue.
- **Static concurrency limit from a one-off load test** → adaptive limit (Little's law `L = λ × W`; gradient on no-load RTT vs current RTT); reserve a share for latency-sensitive traffic.
- **Rejections counted in latency histograms** → exclude; they hide the real distribution.
- **Health checks subject to the same queue** → prioritize them so the LB doesn't eject healthy nodes.
- **`catch → call fallback path`** → fallback rarely exercised and amplifies failure; make the primary robust or run both paths continuously.
- **Circuit breaker as the only control** → pair with retry budgets, token buckets, and bounded concurrency; breakers are modal and conservative at scale.
- **Goodput not plateauing in load tests** → fix shedding until it does.

| Stack | Breaker / limiter |
|---|---|
| Java | Resilience4j `CircuitBreaker`, `Bulkhead`, `RateLimiter`; Netflix `concurrency-limits` |
| Go | `sony/gobreaker`, `golang.org/x/time/rate`, `semaphore.Weighted` |
| Node | `opossum`, `bottleneck`, `p-limit` |
| Python | `pybreaker`, `aiolimiter`, `asyncio.Semaphore` |
| Ruby | `stoplight`, `circuitbox` |

## Fan-out and tail latency

- **Wide fan-out with per-leaf p99 "good enough"** → `P(≥1 slow) = 1 − (1 − p)^n`; 100 leaves at p99 ⇒ 63% of requests hit a slow leaf.
- **Waiting for the slowest leaf** → hedge: send a second request after the p95 delay, take the first response (idempotent reads only; cap hedges at a few % of load); or tied requests with cancellation.
- **Fan-out without a budget** → cap parallel leaves; return partial results with a flag past the deadline.
- **One slow shard** → micro-partitions and probation of slow replicas.

## Connections and keep-alive

- **New TCP/TLS connection per call** → shared session/agent/transport with keep-alive; read bodies fully so connections return to the pool.
- **Per-worker/per-process pools** → one shared pool per host where the runtime allows.
- **Cold connections on the request path** → pre-establish at startup; warm after deploy.
- **gRPC channel/stub per call** → reuse channels; keepalive pings; channel pool only under very high load (per-connection stream cap).
- **DNS resolved per call** → cache with TTL; respect record TTL.

| Stack | Connection reuse |
|---|---|
| Python | `requests.Session()` (module-level, `HTTPAdapter(pool_maxsize=)`); `httpx.Client` / `AsyncClient` |
| Node | `new http.Agent({ keepAlive: true, maxSockets })` (global agent keep-alive default only since v19); `undici.Pool` |
| Go | one `http.Client` / `Transport` (`MaxIdleConnsPerHost`), `defer resp.Body.Close()` after reading |
| Java | one `HttpClient` / OkHttp `OkHttpClient` instance; `ConnectionPool` |
| Ruby | `Net::HTTP::Persistent`, Faraday with `net_http_persistent` |
| gRPC | one `ManagedChannel` / `grpc.ClientConn` per target |

## Background work and outbox

- **Side effects awaited in the request handler** (email, webhooks, analytics, events) → enqueue; return early.
- **DB write + message publish as two steps** → transactional outbox: write event row in the same transaction, relay publishes; consumers idempotent.
- **Queue consumers without concurrency limit** → bound per-consumer concurrency to downstream capacity.
- **Jobs without deduplication** → idempotency key / unique job ID.

## Review checklist

- [ ] Every outbound call has connect + read timeouts and propagates the deadline?
- [ ] Clients/sessions/channels created once with keep-alive, not per request?
- [ ] Retries bounded, jittered, at one layer, and never on 4xx or unkeyed writes?
- [ ] Non-idempotent writes accept an idempotency key?
- [ ] Independent downstream calls run in parallel with a cap?
- [ ] Per-item remote calls replaced with batch endpoints?
- [ ] Lists paginated by cursor; GraphQL depth/complexity limited?
- [ ] Queues bounded by age; overload rejected early with 503?
- [ ] Fan-out width capped; hedging only for idempotent reads?
- [ ] Side effects moved to a queue, via outbox when they must match a DB write?
- [ ] Responses compressed; HTTP/1.1-era bundling removed?
