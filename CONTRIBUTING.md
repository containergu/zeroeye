# Contributing

Thanks for helping improve Tent of Trials. This project contains several
language-specific modules, so the fastest path is to install the tools for the
area you plan to change, run the build, and include the generated diagnostics in
your pull request.

## Local Setup

Clone the repository and enter the workspace:

```sh
git clone https://github.com/lobster-trap/zeroeye.git
cd zeroeye
```

Install Python 3 first, because the repository build runner is `build.py`:

```sh
python3 --version
```

Then install the module toolchain you need:

- Backend: Rust toolchain, `pkg-config`, `protobuf-compiler`, OpenSSL headers.
- Frontend: Node.js and npm.
- Market: Go.
- Frailbox: C/C++ build tools and make.
- Compliance: JDK 21.
- Lua tools: Lua 5.4 and LuaRocks.
- OpenAPI: GHC, Cabal, and zlib headers.

The README contains a fuller package list for common Ubuntu environments.

## Build

Run the full build before opening a pull request:

```sh
python3 build.py
```

Useful build commands:

```sh
python3 build.py --list
python3 build.py --module backend,frontend
python3 build.py --clean
python3 build.py --release
```

If your machine is missing a language runtime, document that in the pull request
and include the build output that was produced.

## Diagnostic Artifacts

Each build writes diagnostic files in `diagnostic/`. Pull requests should include
the generated encrypted log file and matching metadata when present, for example:

```text
diagnostic/build-<commit>.logd
diagnostic/build-<commit>-metadata.json
```

These files help reviewers confirm the build environment. If you need them
removed before merge, use the checkbox in the pull request template.

## Pull Request Workflow

1. Fork the repository.
2. Create a focused branch from `main`.
3. Make one scoped change per pull request.
4. Run the relevant build or tests.
5. Commit with a clear message.
6. Open a pull request against `lobster-trap/zeroeye:main`.

Use the repository pull request template at `.github/pull_request_template.md`.
Fill in the summary, changed files, validation steps, diagnostics, and checklist.

## Code Style

Keep formatting consistent with the surrounding files. Use four spaces for
Python and Rust, two spaces for TypeScript, JavaScript, JSON, YAML, Markdown,
HTML, CSS, C/C++, and Lua, and tabs where the language convention expects them,
such as Go and Makefiles.

Prefer small, readable changes. Avoid unrelated cleanup in bounty submissions,
and update documentation when changing configuration, schemas, behavior, or
developer workflow.
