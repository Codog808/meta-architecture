# Product, Layer, and Plain-Language Rules

## Six-Layer Product Structure (Abstraction of Layers)
- **Layer 1 — Product**: Define the whole system and the target count it tracks toward zero gap.
- **Layer 2 — Engine**: Split the product into separate engines where each engine owns one piece (`Subject Engine`, `Collection Engine`, `Intelligence Engine`).
- **Layer 3 — Compartment**: Group related sub-compartments inside each engine and give every compartment its own `ARCHITECTURE.txt` map and `tests/<compartment>/` folder.
- **Layer 4 — Sub-Compartment (Component)**: Give each sub-compartment one clear job inside its compartment.
- **Layer 5 — Action**: Express what each sub-compartment does with one basic verb (`Out = Verb( Input )`).
- **Layer 6 — Input (Requirement)**: List the exact nouns an action needs before it can run (`token`, `feed`, `file`, `hash`, `approval`).

## Word Budget Policy (Docs & Reports Strict, Chat Loose)
- **Scope**: Enforce limited verbs and plain adjectives on all documentation (`.txt`, `.md`) and `T/S` reports while keeping regular chat conversations natural and loose (preferring simple verbs).
- **Unlimited Nouns**: Use concrete nouns to name engines, compartments, sub-compartments, files, tables, queues, tags, tokens, and timers.
- **Basic Verbs Only**: Limit verbs to simple everyday actions (`is`, `has`, `get`, `set`, `read`, `write`, `find`, `check`, `match`, `add`, `remove`, `start`, `stop`, `run`, `wait`, `send`, `save`, `tag`, `hold`, `block`, `pass`, `fail`, `fix`, `update`).
- **Minimal Plain Adjectives**: Use only basic state or count adjectives (`new`, `old`, `open`, `closed`, `empty`, `full`, `valid`, `invalid`, `matched`, `unmatched`, `held`, `pending`, `stale`, `fresh`, `manual`, `auto`, `daily`, `local`, `remote`) and drop filler adverbs.
- **One Sentence Per Line**: Keep every section, paragraph, and bullet in `.txt` and `.md` files to one short sentence, with `.txt` lines at `<=80` columns and zero code filenames in `ARCHITECTURE.txt`.

## Reporting, Testing & Live SME Rules
- **Strategic Report (`<=27` Words)**: Write `Problems`, `Solutions`, and `What Next` with one sentence of at most `27` plain words per section, include gap increase or decrease since last check, and name the affected engine or compartment.
- **Technical Report (Component-Indexed)**: Write `Problems`, `Solutions`, and `What's Next` using `Engine > Compartment > Sub-Compartment` paths that state the broken action, missing input, fix, and test result in plain words.
- **Route-Indexed Compartment Tests (`Input -> Output`)**: Keep tests inside `tests/<compartment>/` (and sub-compartment files or folders when needed) where every test feeds explicit `Input` nouns into a compartment or sub-compartment, checks the expected `Output` (`Out = Verb( Input )`), and states its `Engine > Compartment [> Sub-Compartment]` route just like a Technical Report problem path.
- **Structured Policy Architecture**: Group all rules and runtime policies into explicit policy compartments (`Structure`, `Language`, `Testing`, `Flow & Quota`, `Custody & Safety`) mapped to the exact `Layer` and `Engine > Compartment > Sub-Compartment` route each policy governs.
- **Live SME Subagents**: Run SMEs through `invoke_subagent` so their chat windows stream live `update_steps` checklists (`Running`, `Pending`, `Done`), task status, and a visible Goal + Strategic Report echo.

## Boundaries & Safety
- **Map Before Code**: Update root and compartment `ARCHITECTURE.txt` and `DESIGN.txt` maps before changing code or tests.
- **Domain-Free Core**: Keep core `src/` and package files in `Collection Engine` and `Intelligence Engine` free of hobby names and workspace paths.
- **Human-Only Approval (`god` vs. `dog`)**: Allow automated agents (`dog`) only to read state and queue work while holding all approvals (`god`) for the human user.
- **No Lost Data**: Place every bad, duplicate, unmatched, or unsent item into a named holding table or tag (`DLQ`, `Seen_Hashes`, `looking_for_verified_video_information`, `Manual_Docket`, `Unsent_DLQ`).
