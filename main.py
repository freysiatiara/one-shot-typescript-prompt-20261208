#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula generator.

Renders the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass, and writes
it to /output/entry.txt (the make.fun entry artifact).

Usage:
    python3 main.py [--app NAME] [--features TEXT] [--stack TEXT]
                    [--variant full|short] [--out PATH]

Defaults keep the [APP], [FEATURES] and [STACK] placeholders in place, so
the emitted formula is reusable across projects exactly as written. Pass
--app / --features / --stack to instantiate it for one concrete project.

The emitted text is self-checked against the competition gate: UTF-8 text
of 1 to 1000 characters. If it ever exceeds that, the program exits non-zero
instead of writing an invalid entry.
"""

import argparse
import sys
from pathlib import Path

MAX_CHARS = 1000
DEFAULT_OUT = Path("/output/entry.txt")
FALLBACK_OUT = Path("output/entry.txt")

FULL_FORMULA = (
    "ROLE: senior TypeScript engineer. TASK: build [APP] \u2014 [FEATURES] \u2014 "
    "with [STACK], in one pass.\n"
    "1. HARD RULES: strict mode on; no any, no as-casts (except as const), "
    "no @ts-ignore, @ts-expect-error, or eslint-disable. Type every function "
    "and export. Handle every error explicitly with typed errors; no empty "
    "catch, no floating promises. Validate untrusted input at the boundary.\n"
    "2. TESTS: cover every public function \u2014 happy path, edge cases, "
    "failures; all green.\n"
    "3. GATE (non-negotiable): tsc --noEmit, eslint --max-warnings 0, and "
    "npm test pass clean \u2014 zero errors, zero warnings \u2014 or fix and repeat.\n"
    "4. PROOF BEFORE 'DONE': rerun the gate from a clean checkout, paste the "
    "full passing output, list the tests run, and state anything unmet. "
    "Never claim shipped without that proof.\n"
    "SHORT VARIANT: same rules, single file, smoke test only."
)

SHORT_FORMULA = (
    "ROLE: senior TypeScript engineer. Build [APP] \u2014 [FEATURES] \u2014 with "
    "[STACK], in one pass. RULES: strict TS; no any, no as-casts, "
    "no @ts-ignore, no eslint-disable. Type everything; handle every error "
    "explicitly; validate input at the boundary. TESTS: one test per public "
    "function, all green. GATE: tsc --noEmit, eslint --max-warnings 0, "
    "npm test \u2014 all clean, or fix and repeat. PROOF: paste the passing "
    "gate output before claiming done."
)

TEMPLATES = {"full": FULL_FORMULA, "short": SHORT_FORMULA}


def render(variant="full", app="[APP]", features="[FEATURES]", stack="[STACK]"):
    """Render the formula, instantiating placeholders when values are given."""
    template = TEMPLATES[variant]
    return (
        template.replace("[APP]", app)
        .replace("[FEATURES]", features)
        .replace("[STACK]", stack)
    )


def write_entry(text, out):
    """Write the entry, enforcing the 1-1000 character gate first."""
    if not text.strip():
        raise SystemExit("refusing to write a blank entry")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        if out != FALLBACK_OUT:
            FALLBACK_OUT.parent.mkdir(parents=True, exist_ok=True)
            FALLBACK_OUT.write_text(text, encoding="utf-8")
            return FALLBACK_OUT
        raise
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", default="[APP]",
                        help="project name (default: [APP] placeholder)")
    parser.add_argument("--features", default="[FEATURES]",
                        help="what the app does (default: [FEATURES])")
    parser.add_argument("--stack", default="[STACK]",
                        help="stack, e.g. 'Node 22 + Express' (default: [STACK])")
    parser.add_argument("--variant", choices=["full", "short"], default="full")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT,
                        help="output path (default: /output/entry.txt)")
    args = parser.parse_args(argv)

    text = render(args.variant, args.app, args.features, args.stack)
    written = write_entry(text, args.out)
    print(text)
    print("\n---\n%d characters, written to %s" % (len(text), written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
