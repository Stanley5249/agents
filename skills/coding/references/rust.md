# Rust

- Suppress lints with `#[expect(..., reason = "...")]` instead of `#[allow]`.
- State invariants in `expect` messages, like `expect("worker never exits before the app does")`.
- Guard synchronous cleanup and log failures inside the guard.
- Await async cleanup in the owning function.

## Imports and tests

- Import types and traits by name.
- Limit globs to preludes and `super::*` in tests.
- Qualify same-crate functions from other modules at call sites.
- Move tests longer than their subject to `<module>/tests.rs` with `#[cfg(test)] mod tests;`.

## Tracing

- Instrument each unit of work, like a request or job, with `#[instrument(skip_all, fields(...))]`.
- Add `err` where you handle the error. Skip callers that only propagate it.
- Use `level = "debug"` for frequent spans.
- Write fixed lowercase messages like `worker started`.
- Use consistent field names for variable values across spans and events.

## Checks

- Prefer `cargo clippy --workspace --all-targets` over `cargo check`.
- Run `cargo test --workspace --doc` separately with nextest or `cargo test --all-targets`.
- Use [cargo-nextest](https://nexte.st/) when tests support process isolation.
- Use [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) for coverage.
- Use [cargo-deny](https://embarkstudios.github.io/cargo-deny/) for dependencies, licenses and advisories.

## Setup

- Start a workspace when a second crate is likely. List siblings or `crates/` members in the root `Cargo.toml`.
- Keep `-core` testable without UI or framework dependencies. Limit app or CLI crates to integration.
- Declare toolchain and components in `rust-toolchain.toml`. Prefer stable. Pin for required features or regressions.
- Keep rustfmt defaults unless deviations have documented reasons.
- Fail CI on compiler, Clippy and rustdoc warnings.
- Set these root lints and inherit with `workspace = true` under each member's `[lints]`.

```toml
[workspace.lints.clippy]
pedantic = { level = "warn", priority = -1 }
allow_attributes = "warn"
allow_attributes_without_reason = "warn"
```
