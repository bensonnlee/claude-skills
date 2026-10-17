# Disputes & folklore

Where respected guides conflict, apply the decision rule. Don't encode one camp as law.

| Dispute | Decision rule |
|---|---|
| Function size: aggressive decomposition vs depth | Split when the piece earns a meaningful name and callers needn't read it. Inline when fragments are harder to follow than one block. |
| Comment volume: heavy vs minimal | Interface contracts and non-obvious *why*: always. Narration: never. Internal density: match the codebase. |
| TDD vs design-first | Short cycles always. Test-first for bug fixes and whenever vacuous tests are a risk. Optional for exploratory design. |
| Single responsibility / separation of concerns vs locality | Hide what callers never need; co-locate what changes together. Judge each hoist by how far behavior moves from what it affects. |
| DRY vs duplication | DRY for knowledge that must co-evolve. Duplicate until an abstraction is proven by several real uses. Inline a wrong abstraction. |
| Performance vs clean structure | Profile first. Measured hot path: data-oriented wins. Everywhere else: readability wins. |
| Unit-heavy pyramid vs integration-heavy trophy | Test at the narrowest interface that exercises real behavior. Mock only external boundaries. Few end-to-end. |
| Exceptions vs result types | Follow the language and codebase. Either way: bugs fail fast, expected failures are explicit in the signature and can't be silently ignored. |

## Folklore — don't state as fact or enforce as gates
- Hard limits on function length or cyclomatic complexity. Size predicts *absolute* defects; thresholds don't improve density.
- "Duplicate code causes bugs." Clones are often *less* defect-prone.
- "High coverage means well tested." Coverage barely tracks test effectiveness once suite size is controlled.
- "Static typing eliminates bugs." Types aid tooling and maintainability; defect effect is small.
- 1:10:100 cost-of-defect-by-phase curve; the 10× programmer.
- Linter/static-analyzer severity as defect risk.
- "Distributed teams produce more defects."
