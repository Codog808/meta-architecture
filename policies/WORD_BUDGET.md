# Word Budget & Definition Templates

## 1. Four Verbosity Tiers

- Verbosity Tiers (`Tier 0 -> Tier 1 -> Tier 2 -> Tier 3`)
  - Tier 0 — Equation Floor (`1` verb)
    - Use for core ontology and pure definitions (`A = B`).
    - Allowed verb: `is`.
  - Tier 1 — Atomic `ISA` (`9` verbs)
    - Use for system rules, machine cards, and architecture specs.
    - Allowed verbs: `is`, `has`, `set`, `get`, `send`, `hold`, `check`, `run`, `stop`.
  - Tier 2 — Medium-High (`24` verbs)
    - Use for general `.txt` and `.md` documentation and reports.
    - Allowed verbs: Tier 1 + `read`, `write`, `find`, `match`, `add`, `remove`, `start`, `wait`, `save`, `tag`, `block`, `pass`, `fail`, `fix`, `update`.
  - Tier 3 — Loose (`open` verbs)
    - Use for natural conversation and exploratory design with zero jargon.

### The `3 x 3` Atomic Verb Grid (`Tier 1`)
- **Structure *(What exists)***: `is` *(identity/state)* · `has` *(parts/ownership)* · `set` *(define/wall/write)*
- **Flow *(How parts move)***: `get` *(pull/read)* · `send` *(emit valid output)* · `hold` *(keep/wait/bin)*
- **Control *(How rules govern)***: `check` *(test/match truth)* · `run` *(execute)* · `stop` *(halt/block/exit)*

---

## 2. Nouns, Adjectives & Blocked Slop

- **Nouns (Unlimited)**: Put precision in concrete nouns (`Product`, `Sub-Product`, `Machine`, `Wall`, `Desire`, `Reality`, `Gap`, `Input`, `Output`, `Source_of_Truth`, `Hold_Bin`, `Cache`, `Token`, `Timer`).
- **Plain State Adjectives**: Limit modifiers in docs/reports to clear states and counts (`new`, `old`, `open`, `closed`, `empty`, `full`, `valid`, `invalid`, `matched`, `unmatched`, `held`, `pending`, `stale`, `fresh`, `manual`, `auto`, `daily`, `local`, `remote`).
- **Blocked Word-Slop**: Avoid filler adverbs and inflated jargon (`orthogonal`, `idempotent`, `synthesize`, `attenuate`, `masquerade`, `bootstrap`, `operationalize`, `leverage`, `facilitate`, `heuristic`, `seamlessly`, `transparently`, `comprehensively`, `granular`, `cybernetic`, `dialectic`, `cleanly`, `strictly`, `automatically`).

---

## 3. Fixed Definition Card (`Tier 1` Template)

```text
Symbol : <One Plain Noun>
Is     : <One-line identity>
Has    : <Parts, Inputs, or Source_of_Truth>
Rules  : <Short lines using the 9 atomic verbs>
Stop   : <Exact exit or block condition>
```
