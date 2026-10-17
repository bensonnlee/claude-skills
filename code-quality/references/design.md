# Design & complexity

Complexity = dependencies + obscurity. It accumulates incrementally; zero tolerance.

## Modules
- Deep modules: small interface, large hidden implementation. One slightly larger class beats many shallow ones.
- Red flags: pass-through methods, layers sharing one abstraction, temporal decomposition (structuring by execution order instead of knowledge), conjoined methods that can't be understood separately.
- Pull complexity down: compute defaults instead of exposing knobs; make the zero value useful; common case simplest.
- Hide what callers never need; co-locate what changes together. Reader of one unit shouldn't need many hops.

## Abstraction
- Defer until a pattern is proven by several real uses. Duplication is cheaper than the wrong abstraction.
- If a shared abstraction grows per-caller conditionals or parameters, inline it into every caller, then re-extract what's actually common.
- DRY applies to *knowledge that must stay consistent*, not textual repeats. A little copying beats a little dependency.
- YAGNI for features; never YAGNI for malleability.

## State
- Minimize mutable and global state. Inject dependencies. No hidden init-time side effects.
- Make illegal states unrepresentable with types; exhaustive matching over defaults.

## Contracts
- Every observable behavior will be depended on (ordering, timing, error text). Make contracts explicit: private fields, sealed types, versioned APIs. Never silently change behavior.
- Public APIs: doc comment with example; write it before the implementation.
- Enforce architectural boundaries in CI, not docs.

## Functions
- One thing, fits on a screen, no hard line limit. Split only when the piece gets a meaningful name and callers needn't read it. Inline when fragments are harder to follow than one block.
- ≤ ~4–5 params; beyond that, an options struct. No behavior-switching booleans; no out-params.

## Dead code
- Understand why it exists, then delete it. Never repurpose a flag old code still reads.
- Reused code carries input-domain assumptions; re-validate them in the new context. Don't run code not needed in the current phase.

## Simplicity
- Simple > easy. Simple > complete. Explicit > implicit. Clear > clever. No reflection/macros/tricks where plain code works.
- Profile before optimizing. In a measured hot loop, data-oriented layout may beat OO structure; elsewhere readability wins.
