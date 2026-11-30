# Word Budget & Report Format

## Scope
- Documentation (`.txt`, `.md`) and `T/S` reports follow the strict verb and adjective lists below.
- Regular prompts and chat replies stay loose and natural while preferring simple verbs.

## Nouns (Unlimited)
- Use exact system nouns: `Product`, `Engine`, `Compartment`, `Sub-Compartment`, `Feed`, `Search Bar`, `HTML Cache`, `Torrent`, `File`, `Hash`, `Table`, `Queue`, `Tag`, `Token`, `Timer`, `Mail`, `Test`.

## Allowed Basic Verbs
- State & Access: `is`, `has`, `get`, `set`, `read`, `write`.
- Search & Check: `find`, `check`, `match`.
- Change & Control: `add`, `remove`, `start`, `stop`, `run`, `wait`, `send`, `save`, `tag`, `hold`, `block`, `pass`, `fail`, `fix`, `update`.

## Allowed Plain Adjectives
- State: `new`, `old`, `open`, `closed`, `empty`, `full`, `valid`, `invalid`.
- Pipeline: `matched`, `unmatched`, `held`, `pending`, `stale`, `fresh`, `manual`, `auto`, `daily`, `local`, `remote` (plus exact numbers like `3-hour`, `24-hour`, `1080p`).

## Blocked Slop Words
- The checker blocks filler adverbs and jargon words including `orthogonal`, `idempotent`, `synthesize`, `attenuate`, `masquerade`, `bootstrap`, `operationalize`, `leverage`, `facilitate`, `heuristic`, `seamlessly`, `transparently`, `comprehensively`, `granular`, `cybernetic`, `dialectic`, `cleanly`, `strictly`, and `automatically`.

## Technical Report Item Template
- Format every item as **`Engine > Compartment > Sub-Compartment`** — Action: `<verb>` | Input: `<nouns>` | Error/Fix: `<plain sentence>` | Test: `<suite result>`.
