# Runtime and code

## Algorithmic smells

- **Per-request linear scan over a collection that grows for the process lifetime** (handler lists, listeners, registries) → register once, de-dupe, index with a Map/Set.
- **Work proportional to untrusted input size on a shared thread** (`JSON.parse` of a huge body, sorting client-supplied arrays) → cap body/array sizes before processing.
- **Regex with nested quantifiers, overlapping alternation, backreferences, `.*.*`** → catastrophic backtracking on hostile input; anchor, use specific classes, or a linear-time engine (RE2, Rust `regex`, Go `regexp`).
- **Nested loops doing membership tests on lists** → build a Set/Map first (O(n²) → O(n)).
- **Repeated sorting/recomputing inside a loop** → hoist invariant work out of the loop.
- **Fancy algorithm for small n** → n is usually small; simple code with low constants wins; profile before replacing.

## Memory and GC

- **Large pointer-rich long-lived cache in a GC'd runtime** → GC scans every pointer each cycle; use fewer, flatter, pointer-free entries (arrays of primitives, indices instead of pointers), or move it off-heap / to an external cache.
- **Struct with pointers after large non-pointer fields** → put pointer fields first (GC stops scanning at the last pointer).
- **Allocating in a hot loop** → preallocate, reuse buffers, pass slices/arrays in.
- **Whole file/body read into memory** → stream it; respect backpressure.
- **Boxed numerics in collections on hot paths** → primitive arrays / specialized collections.
- **Serialization at every boundary** (worker handoff, process pool, IPC) → serialize once, bound sizes, compact/binary formats on hot paths.

## Async and concurrency

- **Sync or CPU-heavy work on an event loop / UI thread** → async APIs, worker pool, or chunk the work.
- **`await` in a loop of independent ops** → run concurrently; keep sequential only for serial deps, rate limits, or bounded resources.
- **Unbounded concurrency** (`Promise.all` over 10k items, goroutine per item, `create_task` per item) → acquire a semaphore *before* spawning or use a fixed worker pool; size ≈ downstream capacity.
- **Goroutine/task without an exit path** → every spawn needs cancellation or completion; close channels from the sender.
- **Lock held across I/O** → release before awaiting; narrow critical sections.
- **Adding threads to mostly-serial code** → serial fraction caps speedup (95% parallel ⇒ max 20×); measure the serial part first.

| Stack | Bounded concurrency | Offload CPU work |
|---|---|---|
| Node | `Promise.all` + `p-limit(n)` / `p-map({concurrency})` | `worker_threads` pool, `setImmediate` chunking |
| Python asyncio | `asyncio.Semaphore(n)` around `gather`, `asyncio.TaskGroup` | `loop.run_in_executor` → `ProcessPoolExecutor` (CPU) / `ThreadPoolExecutor` (blocking I/O) |
| Go | buffered channel as semaphore, `errgroup.SetLimit(n)`, fixed worker pool | already parallel; bound with `GOMAXPROCS`-aware pools |
| Java | `Semaphore(n)`, bounded `ExecutorService` queue | virtual threads for I/O, platform pool for CPU |
| Ruby | `Concurrent::FixedThreadPool(n)` | separate processes (GVL) |

## I/O and logging

- **One syscall per byte/line** → buffer (`bufio`, `BufferedReader`, `io.BufferedReader`).
- **Pre-formatted log strings / expensive args at a disabled level** → lazy formatting (`logger.debug("%s", x)`), level guards, disable frame/thread/process capture.
- **Logging inside hot loops** → sample or aggregate.
- **Sync log writes on request path** → async appender / buffered handler.

## Serverless

- **Clients/connections created inside the handler** → hoist to init scope; enable keep-alive.
- **Recursive self-invocation without a stop** → reserved concurrency 0 as kill switch; bound depth.
- **Large deps loaded eagerly** → lazy import, trim bundle, provisioned concurrency only if measured cold starts matter.

## JS / TS (Node, V8)

- **`fs.*Sync`, `zlib.*Sync`, `crypto.pbkdf2Sync`, `execSync` on the request path** → async variants or worker pool.
- **`.pipe()` without error handling** → `stream.pipeline()`; honor `write() === false` / `'drain'`.
- **Objects built with differing property order / properties added late** → initialize all fields in the same order (stable hidden class).
- **`new Array(n)` then fill** → `[]` + `push`; holey arrays stay slow.
- **`i <= arr.length` loops** → `i < length`; one out-of-bounds read degrades the function permanently.
- **`arguments` object, `defineProperty` on indices** → rest params, plain arrays, TypedArrays for numeric data.
- **Child process per client** → never; pool.
- **`JSON.stringify` of large objects per request** → cache serialized output or stream.

## Python

- **`+=` string building in a loop** → `''.join(parts)`.
- **Manual loops over map/comprehension** → comprehension / built-ins; per-item function calls → pass the list once.
- **`import` inside a hot function** → module level.
- **Threads for pure-Python CPU work** → `ProcessPoolExecutor` (pickling cost), `InterpreterPoolExecutor`, or free-threaded build.
- **CPU work inside a coroutine** → `run_in_executor`; enable asyncio debug to flag callbacks > 100 ms.
- **Pre-fork workers with cyclic GC enabled** → `gc.freeze()` after import (or `gc.set_threshold(0)` + `atexit(os._exit)`) to keep copy-on-write pages shared.
- **Millions of instances** → `__slots__`; otherwise skip.
- **`sorted(cmp=)`** → `key=`.

## Go

- **`append` in a loop with known n** → `make([]T, 0, n)`; single allocation for 2D.
- **`sync.Pool` for cheap objects** → pool only expensive buffers; items may vanish anytime.
- **Fixed `GOGC` across heterogeneous instances** → tune per container (target ~70% of memory limit); doubling GOGC halves GC CPU and doubles heap.
- **`GOMEMLIMIT` with shared tenancy or `GOGC=off`** → GC thrash near the limit; use only as sole tenant with 5–10% headroom.
- **Guessing escapes** → `go build -gcflags=-m`; variable-sized slices escape; stack allocs don't show in memprofile.
- **`regexp.MustCompile` inside a function** → package-level var.

## Java

- **`synchronized` around blocking I/O on virtual threads (JDK 21–23)** → `ReentrantLock`; native frames still pin.
- **Boxed `List<Integer>` in inner loops** → primitive arrays / `IntStream`.
- **String concatenation in loops** → `StringBuilder` with capacity.
- **Hibernate flush per entity** → `jdbc.batch_size`, clear session periodically in bulk jobs.
- **Default thread pool with unbounded queue** → bounded queue + rejection policy.

## Ruby

- **`Model.all.each`** → `find_each`; `map(&:id)` → `pluck(:id)`.
- **Threads for CPU work** → GVL serializes; use processes (Puma workers, Sidekiq processes).
- **Not running YJIT on 3.3+** → enable (`--yjit`), then benchmark the real app, not microbenchmarks; expect more memory.
- **String allocation in hot paths** → `# frozen_string_literal: true`, symbols for keys.

## Review checklist

- [ ] No per-request scan over a collection that grows with uptime?
- [ ] Input sizes bounded before parsing/sorting/regex?
- [ ] Regexes applied to user input free of nested quantifiers and overlapping alternation?
- [ ] No sync/CPU work on the event loop or UI thread?
- [ ] Independent awaits run concurrently, with a concurrency cap?
- [ ] Every spawned goroutine/task has cancellation or completion?
- [ ] Large payloads streamed, not buffered whole?
- [ ] Debug logging lazily formatted and absent from hot loops?
- [ ] Hot-loop allocations preallocated or reused?
- [ ] Serverless clients hoisted out of the handler?
