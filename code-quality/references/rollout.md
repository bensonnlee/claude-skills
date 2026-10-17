# Config, rollout, blast radius

About half of global outages are config changes — code gets staged, config doesn't.

## Config is a deployment
- Rules, feature files, policy rows, schemas, channel files: canary → staged rings with bake time → rehearsed rollback. Mandatory for anything replicated globally in seconds or running in kernel mode.
- Validate internally generated config with the rigor of user input. Enforce limits at the producer; the consumer still must not crash on violation.
- Queries that feed config are pinned to explicit schemas and filters.

## Flags & switches
- New code paths in critical services ship dark behind default-off flags; a staged rollout that never exercises the path proves nothing.
- Every automated enforcement has a kill switch. Never remove a circuit breaker without replacing it.
- Never repurpose a flag that old code still reads.

## Automation
- Anything acting on a metric sanity-checks it first (zero traffic for a core service is impossible). Rate-limit and stage automated capacity changes.
- Check-then-act is a race: compare-and-swap or version guards. Cleanup must never be able to delete the active configuration.
- Recovery paths: jittered exponential backoff, queue-based throttling. Restart storms extend outages by hours.

## Destructive operations
- Tools enforce invariants internally: minimum capacity, rate limits, object-type checks on IDs. Distinct types for distinct IDs.
- Soft-delete with retention by default. Dry-run prints exactly what will be destroyed. Environment-aware guards on destructive commands.
- Deployments atomic and verified across all nodes; a check (or second person) confirms completeness.

## Safeguards
- A backup never restored is not a backup. An alert never delivered is not an alert. Test every safeguard's negative case.
- Monitoring, status pages, and out-of-band access must not depend on the system they monitor. Health-based self-withdrawal needs a floor.
- Exercise cold restart at production scale regularly.

## Migrations
- Retire old paths atomically; a half-migrated system reports lies.
- Reused code or data in a new environment: enumerate and re-validate every input-range assumption.

## After incidents
- Blameless. Multiple contributing causes, never a single root cause or "human error". Owned action items.
