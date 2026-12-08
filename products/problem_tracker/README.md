# Problem Tracker (`Meta-Architecture Product`)

- **Purpose**: Domain-free problem ledger, return-tier conjoiner, three-lane active/pinned/solved Markdown renderer, append-only revision history log, and Strategic noun-adjacency token gate shared across projects via `pov problem` (`add`, `update`, `list`, `start`, `solve`, `overview`) and `pov check-strategic`.
- **Blueprints**: See [ARCHITECTURE.txt](ARCHITECTURE.txt) for compartment pipelines and [DESIGN.txt](DESIGN.txt) for `GRL` framing and self-critiques.
- **Project Files**: Reads and writes `<project>/PROBLEMS.json`, `<project>/PROBLEM_HISTORY.jsonl`, `<project>/PROBLEM_CHAINS.json`, optional `<project>/PROBLEM_META.json`, `<project>/PROBLEMS.md`, `<project>/SOLVED_PROBLEMS.md`, and `<project>/STRATEGIC_PROBLEM_OVERVIEW.md`.
