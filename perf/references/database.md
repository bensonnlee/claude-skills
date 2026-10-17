# Database

## N+1 and eager loading

- **Association/finder call inside a loop over query results** → declare associations up front with the ORM's eager-load API (table below).
- **Eager-joining two collections at once** → cartesian explosion (rows = A × B × C); load one collection per query; SQLAlchemy joined collections need `Result.unique()`.
- **Lazy loading allowed in tests** → make it raise so N+1 fails CI (table below).
- **GraphQL resolver querying the DB per list item** → per-request DataLoader; batch fn returns same-length, same-order array; Prisma auto-batches `findUnique` in the same tick, not `findMany`.
- **Eager load that no code path reads** → remove it; it costs a join/query for nothing.
- **`includes` producing a bad JOIN plan** → `preload` (separate queries) and let the app join.

| ORM | Eager load | Fail on lazy load | Batch iterate |
|---|---|---|---|
| Rails | `includes` / `preload` / `eager_load` | `strict_loading` (model or query); Bullet `raise = true` | `find_each` (1,000) |
| Django | `select_related` (to-one) / `prefetch_related` (to-many) | `assertNumQueries` | `iterator()` |
| SQLAlchemy | `selectinload` (collections) / `joinedload` (to-one) | `raiseload("*")` | `yield_per` |
| Prisma | `include` / `relationLoadStrategy: "join"` | — | cursor + `take` |
| GORM | `Preload` / `Joins` | — | `FindInBatches` |
| Hibernate | `JOIN FETCH` / `@EntityGraph` / `@BatchSize` | `hibernate.query.fail_on_pagination_over_collection_fetch` | `ScrollableResults` |
| Laravel | `with` / `load` | `Model::preventLazyLoading()` | `chunk` / `lazy` |

## Indexing

- **Composite index whose leading column is absent from `WHERE`** → order columns by filter frequency; one composite replaces several single-column indexes.
- **Function or cast on the indexed column** (`UPPER(col)`, `numeric_str = 42`) → expression index, or compare with a literal of the column's type.
- **`LIKE '%term'`** → B-tree only uses the literal prefix; use prefix match or full-text search.
- **Index added per query without profiling** → each index slows every INSERT; add after profiling; for bulk loads create indexes after `COPY`.
- **`SELECT *` on an otherwise index-covered query** → select only needed columns to allow index-only scans.
- **GIN on whole JSONB while querying `jdoc -> 'tags'`** → index the expression; `jsonb_path_ops` for containment.
- **`char(n)`, `money`, `timestamp` without tz, `serial`** → `text`/`varchar`, `numeric`, `timestamptz`, identity columns.
- **UUIDv4 primary keys on write-heavy tables** → ULID / UUIDv7 (time-ordered, B-tree friendly).

## Query shape and pagination

- **`LIMIT/OFFSET` pagination** → keyset: `WHERE (created, id) > (?, ?) ORDER BY created, id`; opaque cursor at the API.
- **Exact `COUNT(*)` on every page** → omit, estimate from `EXPLAIN`, or count only on demand.
- **Whole-table load (`Model.all.each`, `objects.all()` into a list)** → batch iteration (table above).
- **Instantiating models to read one column / `len(qs)` / `if qs`** → `pluck` / `values_list`, `count()`, `exists()`; evaluate once if also iterating.
- **Filter/aggregate/update in app loops** → push into SQL (`F()`, `annotate()`, `QuerySet.update()`, `UPDATE ... WHERE`).
- **`NOT IN (subquery)`** → `NOT EXISTS` (NULL-safe, anti-join friendly).
- **`BETWEEN` on timestamps** → `>= start AND < end`.
- **No statement timeout** → set one (start ~1 s connect / 5 s read; MySQL `MAX_EXECUTION_TIME`, Postgres `statement_timeout`).
- **Skewed parameter under a generic prepared plan** → `plan_cache_mode = force_custom_plan` for that statement.

## Transactions and locks

- **Locks taken in varying order** → lock in consistent order (`ORDER BY id FOR UPDATE`), most restrictive first, retry on abort.
- **`FOR UPDATE` when key columns are untouched** → `FOR NO KEY UPDATE`.
- **`UPDATE counters SET n = n + 1` on one hot row** → slotted counter: random slot 0–99, upsert, read `SUM`.
- **Large JSONB document updated often** → whole-row lock per update; keep documents small or split.
- **Repeatable Read / Serializable without retry** → retry whole transaction on SQLSTATE 40001; declare `READ ONLY` where true; set `idle_in_transaction_session_timeout`.
- **HTTP/queue call inside a transaction** → commit first; for multi-step side effects use an idempotency-key table with recovery points.
- **Transaction spanning shards/schema domains** → forbid; lint for it in CI.

## Connections

- **Pool sized in the hundreds** → `pool ≈ cores × 2 + spindles`; deadlock floor when one thread holds several: `threads × (conns_per_thread − 1) + 1`.
- **Session state under transaction pooling (PgBouncer)** → `SET`, `LISTEN`, `PREPARE`, temp tables, advisory locks break; avoid or set `max_prepared_statements > 0`.
- **Client/connection built inside a request handler** → shared pool; in serverless, initialize outside the handler.

## Bulk writes

- **Row-by-row INSERT in a loop** → `COPY` ≫ multi-row `VALUES` ≫ `executemany` ≫ loop.
- **One commit per row** → one transaction per batch.
- **Bulk load with FKs/indexes live** → drop, load, re-add, `ANALYZE`.

| Stack | Bulk API |
|---|---|
| Postgres | `COPY`, `INSERT ... VALUES (...), (...)`, psycopg `execute_values` / `copy_from` |
| Django | `bulk_create(batch_size=)` / `bulk_update` |
| Rails | `insert_all` / `upsert_all` |
| SQLAlchemy | `session.execute(insert(T), rows)` |
| Prisma | `createMany` |
| GORM | `CreateInBatches` |
| Hibernate | `hibernate.jdbc.batch_size` 5–30 + `order_inserts=true` + `order_updates=true` |

## Sharding and partitioning

- **Query missing the shard key** → scatter-gather; every query carries the key; lint it.
- **Partition that grows without bound** (per channel, per tenant) → composite key with a time bucket `(id, time_bucket)`; coalesce concurrent reads to a hot partition.
- **Partition key not matching access pattern** → key by how the app queries (tenant/workspace), put it in the PK.

## Observability

- **Reading only `cost` in `EXPLAIN`** → `EXPLAIN (ANALYZE, BUFFERS)`; compare estimated vs actual rows (stale → `ANALYZE`); multiply per-node time by `loops`.
- **No statement stats** → enable `pg_stat_statements`; rank by `total_exec_time`, check `calls` and cache hit %.
- **N+1 judged by query time** → rank by rows read and call count, not latency.

## Review checklist

- [ ] No DB call inside a loop over query results (or per GraphQL item without DataLoader)?
- [ ] Every new query's `WHERE`/`ORDER BY` columns covered by an index whose leading column is used?
- [ ] No function/cast wrapping an indexed column, no leading-wildcard `LIKE`?
- [ ] Pagination is keyset, and no per-page `COUNT(*)`?
- [ ] Large result sets iterated in batches, columns projected?
- [ ] Transactions hold no external calls and lock in consistent order?
- [ ] Multi-row writes use the bulk API in one transaction?
- [ ] Statement timeout and retry-on-serialization-failure present?
- [ ] Pool size near `cores × 2`, created once, not per request?
- [ ] Shard key present in every sharded-table query?
- [ ] Tests assert query count or raise on lazy loading?
