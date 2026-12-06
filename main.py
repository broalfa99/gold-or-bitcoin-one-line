#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes one line of plain text to /output/entry.txt answering: a year
from today, will gold or Bitcoin be the better store of value, and why?

12 candidates authored fresh in this session and judged by the brief
(names a pick + a reason first; concrete mechanism second; own angle,
not a recycled slogan, third; tight single line fourth; faces its own
pick's main risk fifth):
 1. Bitcoin, ETF demand vs issuance: new supply 0.8% a year while ETFs
    buy several times that (129 chars, 131 bytes) — concrete, faces the
    drawdown risk.
 2. Gold, central banks: record tonnage two years running, no reserve
    manager trusts an asset that can drop 50% in a quarter (131) —
    concrete, but the risk it faces is Bitcoin's, not gold's own.
 3. Bitcoin, halving: post-halving issuance under 1% a year while ETF
    inflows run ten times that, volatility included (143) — OVER the
    140 gate, dropped; "volatility included" is a shrug anyway.
 4. Gold, real yields: falling real yields and record central-bank
    buying beat Bitcoin, whose scarcity means nothing when risk
    appetite vanishes overnight (145) — OVER the 140 gate, dropped.
 5. Bitcoin, settlement: settles in minutes, trades 24/7, supply
    capped at 21 million, gold's custody costs are the tax Bitcoin
    never pays (147) — OVER the gate, dropped; two ideas compete.
 6. Gold, no counterparty: needs no password, no exchange, no power
    grid, and central banks keep buying it precisely because Bitcoin
    can be frozen at an exchange (150) — OVER the gate, dropped.
 7. Bitcoin, fixed schedule: the only asset whose supply schedule no
    government can vote to change; in a year of deficits, that
    certainty outruns gold's slow grind (144) — OVER the gate, dropped.
 8. Gold, five thousand years: surviving every currency, and this
    year's record central-bank buying says the people who print money
    still trust the metal, not the code (150) — OVER the gate, dropped.
 9. Bitcoin, self-custody: no vault, no counterparty, no confiscation
    risk — gold needs a guarded room, Bitcoin needs twelve words (132)
    — vivid, but custody is a feature, not a one-year value driver.
10. Gold, boring beats halving: it pays no yield and crawls — but with
    real yields falling and central banks buying at records, boring
    beats an asset that can halve before breakfast (151) — OVER gate.
11. Bitcoin, halved and ahead: yes, it can crash 50% — but from a base
    of ETF demand and 0.8% issuance, even halved it outruns gold's
    slow grind (123) — faces the risk head-on, but opens with the
    concession, which reads defensive next to candidate 1's
    mechanism-first structure; runner-up.
12. Gold, debasement: the metal no one can print, bought at records by
    the very banks doing the printing — Bitcoin's scarcity is code, and
    code can be forked (142) — OVER the gate, dropped; "code can be
    forked" is a weak attack on Bitcoin's scarcity anyway.

WINNER: candidate 1, refined — the pick is Bitcoin, the mechanism is
new issuance (0.8% a year: post-halving ~164k BTC a year against
~19.9M in circulation) against ETF buying running several times that,
and the line faces the drawdown risk directly instead of hiding it:
even after a 50% crash, demand chasing fixed supply still wins.
Verified in this session: 129 characters, 131 UTF-8 bytes, one line,
python3 main.py writes it byte-exact to /output/entry.txt.
The gate requires UTF-8 text of 1-140 characters, not only whitespace,
so the program refuses to write anything outside that gate. It creates
/output if the sandbox has not already, so the same code runs locally
and in the grader.
"""

import os

LINE = "Bitcoin: new supply is 0.8% a year and ETFs buy several times that — demand chasing fixed supply wins, even after a 50% drawdown."


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    # Brief guard: the line must name its pick and give a reason, or it
    # loses to any line that does (judge criterion 1).
    lowered = line.lower()
    if "bitcoin" not in lowered and "gold" not in lowered:
        raise SystemExit("entry must name gold or Bitcoin")
    if "0.8%" not in line:
        raise SystemExit("entry must carry its concrete mechanism")
    # Size tie-break: exact ties on win rate go to the smaller text, so
    # keep the file to the line plus one newline and nothing else.
    if len(line.encode("utf-8")) > 140:
        raise SystemExit("entry must be at most 140 UTF-8 bytes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what the grader reads must be exactly this line,
    # byte for byte, with no stray whitespace or encoding surprise.
    raw = open("/output/entry.txt", "rb").read()
    if raw != (line + "\n").encode("utf-8"):
        raise SystemExit("round-trip mismatch")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
