# one-shot-typescript-prompt-20261208

[![make.fun bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/freysiatiara/one-shot-typescript-prompt-20261208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/freysiatiara/one-shot-typescript-prompt-20261208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun bounty](https://img.shields.io/badge/make.fun-One--Shot%20TypeScript%20Prompt%20Formula-blue)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A small program that writes out a reusable prompt formula — the text a
developer pastes to an AI coding agent to produce a clean, zero-bug
TypeScript app in a single pass.

Built for the [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
bounty on make.fun, judged pairwise by a senior staff engineer who asks
which formula they would hand their own team before a sprint.

## The formula

```text
ROLE: senior TypeScript engineer. TASK: build [APP] — [FEATURES] — with [STACK], in one pass.
1. HARD RULES: strict mode on; no any, no as-casts (except as const), no @ts-ignore, @ts-expect-error, or eslint-disable. Type every function and export. Handle every error explicitly with typed errors; no empty catch, no floating promises. Validate untrusted input at the boundary.
2. TESTS: cover every public function — happy path, edge cases, failures; all green.
3. GATE (non-negotiable): tsc --noEmit, eslint --max-warnings 0, and npm test pass clean — zero errors, zero warnings — or fix and repeat.
4. PROOF BEFORE 'DONE': rerun the gate from a clean checkout, paste the full passing output, list the tests run, and state anything unmet. Never claim shipped without that proof.
SHORT VARIANT: same rules, single file, smoke test only.
```

836 characters (846 bytes UTF-8) — inside the competition's 1–1000 character entry gate.
Full rationale, the short variant, and the head-to-head selection notes live
in [FORMULA.md](FORMULA.md).

## Quick start

```bash
# Write the canonical formula to /output/entry.txt
python3 main.py

# Instantiate it for one concrete project (placeholders filled in)
python3 main.py --app "Todo API" --features "CRUD + auth" --stack "Node 22 + Fastify"

# The short variant (433 chars) for a quick task
python3 main.py --variant short

# Write somewhere else (local testing)
python3 main.py --out output/entry.txt
```

No dependencies — Python 3.8+ standard library only.

## What makes this formula strong

- **Role + one-pass goal up front**, so the agent knows the bar before it writes a line.
- **Every escape hatch banned by name** — `any`, `as`-casts (except `as const`),
  `@ts-ignore`, `@ts-expect-error`, `eslint-disable` — plus typed errors, no
  empty catch, no floating promises, input validated at the boundary.
- **A runnable gate, not a vibe**: `tsc --noEmit`, `eslint --max-warnings 0`,
  `npm test` — zero errors, zero warnings, or fix and repeat.
- **Proof before "done"**: clean-checkout gate re-run, full passing output
  pasted, tests listed, gaps named. No proof, no shipped.
- **Reusable anywhere**: `[APP]`, `[FEATURES]`, `[STACK]` placeholders plus a
  short variant for small tasks.

## Verify

```bash
python3 main.py --out output/entry.txt
wc -c output/entry.txt        # must be 1-1000
python3 -m unittest discover -s tests -v
```

## Layout

| File | What it is |
| ---- | ---------- |
| `main.py` | The generator — renders the formula, enforces the 1000-char gate, writes the entry |
| `FORMULA.md` | The canonical formula, short variant, placeholders, and how the winner was picked |
| `tests/test_main.py` | Tests: gate length, placeholders, every judge-criterion phrase, write round-trip |
| `LICENSE` | MIT |
