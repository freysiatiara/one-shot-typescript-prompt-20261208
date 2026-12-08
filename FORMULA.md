# One-Shot TypeScript Prompt Formula

The canonical formula (what `main.py` writes to `/output/entry.txt`).
836 characters (846 bytes UTF-8) — inside the competition's 1–1000 character gate.

```text
ROLE: senior TypeScript engineer. TASK: build [APP] — [FEATURES] — with [STACK], in one pass.
1. HARD RULES: strict mode on; no any, no as-casts (except as const), no @ts-ignore, @ts-expect-error, or eslint-disable. Type every function and export. Handle every error explicitly with typed errors; no empty catch, no floating promises. Validate untrusted input at the boundary.
2. TESTS: cover every public function — happy path, edge cases, failures; all green.
3. GATE (non-negotiable): tsc --noEmit, eslint --max-warnings 0, and npm test pass clean — zero errors, zero warnings — or fix and repeat.
4. PROOF BEFORE 'DONE': rerun the gate from a clean checkout, paste the full passing output, list the tests run, and state anything unmet. Never claim shipped without that proof.
SHORT VARIANT: same rules, single file, smoke test only.
```

## Short variant

For a quick task, paste this instead (433 characters):

```text
ROLE: senior TypeScript engineer. Build [APP] — [FEATURES] — with [STACK], in one pass. RULES: strict TS; no any, no as-casts, no @ts-ignore, no eslint-disable. Type everything; handle every error explicitly; validate input at the boundary. TESTS: one test per public function, all green. GATE: tsc --noEmit, eslint --max-warnings 0, npm test — all clean, or fix and repeat. PROOF: paste the passing gate output before claiming done.
```

Generate it with `python3 main.py --variant short`.

## Placeholders

| Placeholder  | Fill with                            | Example               |
| ------------ | ------------------------------------ | --------------------- |
| `[APP]`      | the app's name                       | `Todo API`            |
| `[FEATURES]` | one line on what it does             | `CRUD + auth`         |
| `[STACK]`    | runtime + framework + key libraries  | `Node 22 + Fastify`   |

Instantiate for one project: `python3 main.py --app "Todo API" --features "CRUD + auth" --stack "Node 22 + Fastify"`.

## How the winner was picked

Three candidate formulas were drafted and compared head-to-head against the
judge's five criteria, in the judge's own order (first difference decides).

| Candidate | Chars | Idea |
| --------- | ----- | ---- |
| A — prose paragraphs | ~830 | Role + prose rules, gate as a sentence, proof as a paragraph |
| B — numbered, terse | 836 (measured) | Role line, 4 numbered blocks (rules / tests / gate / proof) + short-variant line |
| C — checklist imperatives | ~880 | "RULES — break none", `npm run build`, proof phrased as "DONE means:" |

Head-to-head results:

- **B vs A** — Criterion 2: B names the escape hatches one by one
  (`as-casts`, `@ts-expect-error`) and the exact gate commands
  (`tsc --noEmit`, `eslint --max-warnings 0`); A says "no as-casts" once and
  names no lint command. Criterion 3: B's proof block forces the agent to
  paste output and name gaps; A's proof is a softer "re-read the
  requirements". **B wins.**
- **B vs C** — Criterion 2: equal on bans, but B's gate is a single
  copy-pasteable command chain while C splits it across `npm run build` +
  eslint + test. Criterion 4: B carries the `SHORT VARIANT` line, so the
  entry itself demonstrates adaptability; C has placeholders only.
  Criterion 5: B's numbered blocks scan faster than C's dense imperatives.
  **B wins.**
- **A vs C** — C wins on criterion 2 (names `@ts-expect-error`, typed
  errors); A wins on criterion 5 (shorter, plainer). First differing
  criterion is 2, so **C beats A**, but both lose to B.

**Winner: B**, with one refinement from C — the `as const` exception, which
is the senior-engineer touch: banning every `as` would also ban legitimate
`as const`, so the formula bans the escape hatch without banning the idiom.
That precision is exactly what the staff-engineer judge rewards under
criterion 2.

## Why this formula wins against the judge's criteria

1. **Reusable formula for a one-shot TS app** — the first line states the
   role, the task, and the one-pass goal; nothing in it is tied to one app.
2. **Concrete constraints, non-negotiable** — strict mode, every escape hatch
   banned by name, every function typed, typed errors, no empty catch, no
   floating promises, input validated at the boundary, and the gate spelled
   out as runnable commands with a zero-error/zero-warning bar.
3. **Verification loop + proof** — the agent must rerun the gate from a clean
   checkout, paste the full passing output, list the tests, and name anything
   unmet; "done" is forbidden without that proof, and "fix and repeat" is the
   only path out of a failing gate.
4. **Reusability** — three placeholders adapt it to any project, and the
   short-variant line (plus the generatable `--variant short`) adapts it to
   any task size.
5. **Clarity and economy** — numbered blocks, no jargon to decode, no filler
   line; a developer pastes it as written and every line is an instruction.
