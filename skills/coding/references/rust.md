# Rust

## Code

- In `expect` messages, state the invariant, such as `expect("worker never exits before the app does")`.
- Clone a value only when another owner needs a copy. Otherwise borrow or move the value. Cloning an `Arc` or `Rc` is allowed because the clone shares the underlying value.
- Use a guard for synchronous cleanup and log cleanup failures inside the guard.
- Await async cleanup in the function that owns the resource, because `Drop` cannot await or return an error.
- Suppress a lint with `#[expect(..., reason = "...")]`, not `#[allow]`.

## Modules and imports

- Import types and traits by name.
- Allow glob imports only for a `prelude` module, or for `super::*` in a test module.
- For functions in another module of the same crate, use the module path at the call site instead of importing the function.
- Give each module with child files its own directory.
- Put module documentation and child module declarations in `mod.rs`, and put definitions in named child files.
- When tests take more space than the code they test, move the tests to `<module>/tests.rs`. Declare the test module with `#[cfg(test)] mod tests;`.

## Tracing

- Add `#[instrument(skip_all, fields(...))]` to the function that runs each unit of work, such as a request, job, or child process.
- Add `err` only where the error is handled, not where the error is passed to the caller.
- Use `level = "debug"` for spans created frequently, such as a query that runs on every screen refresh.
- Write fixed lowercase messages, such as `failed to <verb> <object>` or `worker started`.
- Put variable values in fields, and use the same field name for the same value across events and spans.

## Checks

- Prefer `cargo clippy` over `cargo check` during development, and check all workspace members and targets.
- Run `cargo test --workspace --doc` separately when using nextest or `cargo test --all-targets`.

## Workspace

- Put workspace members under `crates/` or in sibling directories listed in the root `Cargo.toml`.
- Start with a workspace even for one crate when a second crate is likely, because restructuring later is more disruptive.
- Keep the `-core` crate free of UI or framework dependencies, so `cargo test` can test the core logic on its own.
- Use the app or CLI crate only to connect the core to the UI or framework.

## Lints and formatting

- Use these workspace lints in the root `Cargo.toml`. The negative priority lets individual lint settings override `pedantic`.

```toml
[workspace.lints.clippy]
pedantic = { level = "warn", priority = -1 }
allow_attributes = "warn"
allow_attributes_without_reason = "warn"
```

- In each member's `Cargo.toml`, add `workspace = true` under `[lints]` to inherit the workspace settings.
- If a lint does not fit the project, set the lint to `"allow"` in `[workspace.lints.clippy]`, not in Rust code.
- Use rustfmt's defaults unless a setting has a stated reason.
- Treat compiler, Clippy, and rustdoc warnings as errors in CI.

## Toolchain

- Declare the toolchain and required components in `rust-toolchain.toml`.
- Prefer stable Rust. Pin a toolchain when a required feature or regression warrants it.

```toml
[toolchain]
channel = "stable"
components = ["rustfmt", "clippy"]
```

## Tools

- Use [cargo-nextest](https://nexte.st/) when the test suite supports running each test in a separate process.
- Use [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) for coverage reports.
- Use [cargo-deny](https://embarkstudios.github.io/cargo-deny/) for dependency, license, and advisory checks.
