# Meta-Architecture

A domain-agnostic study of **frameworks**, **policies**, and **foundational references** for making complex systems simple to understand and efficient to run.

---

## `GRL` Applied to Meta-Architecture Itself

- **Goal**: Find the clearest way to make complex systems easy to understand and efficient to operate.
- **Reframe**:
  - **Desire**: Applied real-world systems (starting with field testbed **`Project_X`**) adopt these frameworks and policies and return genuine gains in clarity, reliability, and low-friction execution.
  - **Reality**: Language budgets, `Product <-> Machine` walls, and `GRL` loops already improve readability and catch structural mud in **`Project_X`**, while open systemic questions (such as human-vs-machine pace mismatches and abstraction limits) remain under live field testing.
- **Loop**: Test ideas against **`Project_X`** (`gap = desire - reality`). Keep rules that turn complexity into simplicity; cut rules that turn into bureaucracy.

---

## Self-Critiques *(Guarding Against the Forever Loop)*

1. **`Reality` Must Be Field Metrics, Not "Readability Vibes"**:
   - If `Reality` stays abstract, progress cannot be distinguished from navel-gazing.
   - In **`Project_X`**, `Reality` is measured by two concrete signals:
     - **Clarity**: Can someone read a map cold and locate where a fault lives in under `2` minutes?
     - **Efficiency**: How many cycles run clean (`target met, 0 polluted records, 0 perimeter faults`) before a human has to step in and fix structure?
   - Every surprise or ugly workaround in **`Project_X`** is a concrete `gap > 0` fed back here.

2. **The `N = 1` Overfitting Trap**:
   - Testing only on **`Project_X`** (`N = 1`) can fake universality — any framework looks general when shaped around the single system sitting in front of you.
   - `Desire` is not genuinely proven until a second, unrelated system (**`Project_Y`**) adopts these exact rules without rewriting the core.

3. **Interrupt-Only Sleep *(Stopping Infinite Meta-Spin)***:
   - **Dijkstra and Boyd both warn about this: a meta-loop detached from real operational friction degenerates into word games.**
   - When **`Project_X`** runs clean and stays easy to read, `meta-architecture` treats `gap = 0` and **sleeps** — waking up *only* on real interrupts (operational friction, human confusion, or a new domain breaking an assumption).

---

## Repository Map

- **`frameworks/`** — Core mental models for structuring goals, boundaries, and state:
  - [GRL.md](frameworks/GRL.md) — `Goal -> Reframe -> Loop`, Data Loops vs. Machine Loops, `Product <-> Machine` reframing, and Wall Standards.
  - [SYSTEM_ANATOMY.md](frameworks/SYSTEM_ANATOMY.md) — Progression from `Pass | Block` switches to Logic, Looped Memory, Control, `ISA`, and Second-Order Observers.
  - [REMEMBRANCE_OF_IS.md](frameworks/REMEMBRANCE_OF_IS.md) — `is` (`=`) as pure substitution, ground nouns as primitives, and `Rule = Condition -> (Pass | Hold)`.
- **`policies/`** — Practical rules for language, boundaries, trust, and testing:
  - [POLICY_ARCHITECTURE.md](policies/POLICY_ARCHITECTURE.md) — Five clear policy domains (Language, Boundaries & Reuse, Truth & Zero-Loss, Continuity Guards, Black-Box Proof).
  - [POV_SWITCH.md](policies/POV_SWITCH.md) — `open` vs. `project` focus modes, `state.json` switching across `strategic`, `operational`, and `technical` POVs, all-level `Critique` problem triage (`extravagant` vs. `diminishing` + conjoining clusters), and `policy-checker` AI validation.
  - [WORD_BUDGET.md](policies/WORD_BUDGET.md) — Four verbosity tiers (`Loose`, `24-Verb`, `9-Verb Atomic`, `1-Verb is`), plain adjectives, and fixed definition cards.
- **`products/`** — Domain-free reference tools built from these frameworks and policies:
  - [products/problem_tracker/](products/problem_tracker/) — `Meta-Architecture > Problem Tracker` product providing the domain-free JSON problem ledger, return-tier conjoiner, active/solved/pinned Markdown renderer, and Strategic noun-adjacency token gate wired into `pov problem` and `pov check-strategic`.
- **`references/`** — Intellectual lineage and primary reading:
  - [AUTHORS_AND_READING.txt](references/AUTHORS_AND_READING.txt) — Cybernetics, `OODA`, Computability & Halting, Structured Design, Information Hiding, and Second-Order Observation.
