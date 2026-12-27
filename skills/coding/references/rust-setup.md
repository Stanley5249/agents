# Rust setup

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
- Use rustfmt's defaults unless a setting has a stated reason.
- Treat compiler, Clippy, and rustdoc warnings as errors in CI.

## Toolchain

- Declare the toolchain and required components in `rust-toolchain.toml`.
- Prefer stable Rust. Pin a toolchain when a required feature or regression warrants it.

## Tools

- Use [cargo-nextest](https://nexte.st/) when the test suite supports running each test in a separate process.
- Use [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) for coverage reports.
- Use [cargo-deny](https://embarkstudios.github.io/cargo-deny/) for dependency, license, and advisory checks.
