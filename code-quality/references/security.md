# Security & dependencies

Nearly half of generated security-relevant code introduces a top-10 flaw; the rate doesn't fall with better models. Apply these every time.

## Injection
- Parameterize every query (SQL, shell, LDAP, NoSQL). Never string-build commands.
- Context-encode output: HTML, attribute, JS, URL, CSS each differently.
- Encode or strip untrusted data before logging. Logging is inert — never interpret logged strings.
- Never `eval`, deserialize, or template-render untrusted input. Never interpret data as instructions.

## Trust boundaries
- Validate at the boundary once; least privilege everywhere after.
- Constrain file paths to an allowed root; reject `..` and absolute paths.
- Deny by default; features off unless opted in. Surface area is attack surface.
- Fail closed for security checks; fail open for non-security checks.

## Crypto & secrets
- Never hand-roll crypto, signing, verification, random tokens, or password hashing. Platform library, modern defaults.
- No secrets in code, logs, error messages, URLs, or commits. Env or secret manager. Rotate on exposure.
- Constant-time comparison for secrets.

## Memory & parsing
- Memory-unsafe code touching untrusted input: bounds-check before every copy/index, fuzz, run sanitizers.
- Untrusted regex input: linear-time engine; no nested quantifiers (`.*.*`).
- Prefer memory-safe languages for new code.

## Dependencies
- Every dependency is an availability and supply-chain liability. Write trivial code instead of importing it.
- Before adding: confirm the package exists on the registry, has real maintainers, history, and downloads. Fake package names recur and are squatted.
- Pin via lockfile; commit it. Review new/unusual deps as security changes.
- Binary fixtures, vendored blobs, and generated build scripts are attack surface. Releases reproducible from tagged source.
- Keep a complete dependency inventory and patch SLA. Monitor certificate expiry.

## Compiler & tooling
- Warnings as errors, including unreachable code. Always brace single-statement bodies.
- Linters and static analysis in presubmit; treat their severity labels as hygiene, not risk ranking.
