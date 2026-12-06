# Policy Architecture

Policies are organized into **five explicit domains** so rules stay visible and never pile up inside a single catch-all bucket:

- Policy Architecture (five governing domains)
  - 1. Language Policies
    - Governs words, verbosity tiers, two-primitive maps, templates, and reports.
  - 2. Boundary Policies
    - Governs `Product <-> Machine` walls, routes, and domain-free core isolation.
  - 3. Truth & Custody Policies
    - Governs `Desire` and `Reality` integrity, Zero Trust, Quarantine, and custody.
  - 4. Continuity Policies
    - Governs input hygiene, resource floors, pace, and stagnation escapes.
  - 5. Proof & Critique Policies
    - Governs route-indexed checks, self-critiques, and reporting.

---

## 1. Language & Clarity Policies
- **Tiered Verbosity**: Match verb count to the medium — `Loose` in chat, `Medium-High (24 verbs)` in general docs, `Atomic (9 verbs)` in core rules/templates, and `1 Verb (is)` for pure definitions.
- **Plain Modifiers**: Prefer concrete nouns and basic state adjectives (`new`, `old`, `open`, `closed`, `empty`, `full`, `valid`, `invalid`, `held`, `pending`, `stale`, `fresh`, `local`, `remote`); block filler adverbs and academic word-slop.
- **Open Conversation vs. Map Standard**: Keep `open` architectural conversations in normal natural prose; apply **Structure Maps** and **Workflow Maps** strictly when rendering maps, topologies, or problem lists (never turning normal chat into rigid bullet trees).
- **Two-Primitive Map Standard *(Maps & Problem Lists Only)***: Limit every map and problem list to two plain-text primitives that need zero external parsers — **Structure Maps** (`2`-space nested `-` unordered lists capped at `4` indent levels; start a new root bullet to zoom deeper) and **Workflow Maps** (single-line `A -> B -> C` arrow chains with inline tail loop exits like `Check -> Run -> (Gap > 0: repeat | Gap = 0: stop)`), with **zero Mermaid diagrams, zero 2D ASCII boxes, and zero multi-column map tables** (`<= 80` columns in `.txt` and one sentence per bullet).

---

## 2. Boundary, Mapping & Reuse Policies
- **Never Reinvent the Wheel *(With Readability Guard)***: Reuse proven mental models (`TOTE`, `OODA`), thin OS/platform primitives, and native host features before building custom machinery; keep custom maps when they convey *intent* that raw file trees hide, and never import bloated black-box dependencies when a small transparent piece is easier to understand in `2` minutes.
- **Map First**: Draw or update the `Product <-> Machine` map before changing implementation.
- **Earned Walls Only**: Draw a new `Machine` wall only when it produces a **Distinct Sub-Product**, sits on a **Natural Seam** (different trust, pace, or reason to change), and keeps a **Narrow Handoff**. Collapse `1 -> 1` pass-through wrappers.
- **One-Word Naming Rule**: Every `Machine` has one plain noun; if it needs a hyphenated phrase ("and / misc / helper"), redraw the compartment walls.
- **Domain-Free Reusable Core**: Keep reusable core logic free of subject-specific names or local paths; isolate domain rules in pluggable subject definitions.

---

## 3. Truth, Trust & Zero-Loss Policies
- **Zero Blind Trust**: Treat every external input, network payload, and local file as untrusted until checked against an authoritative `Source_of_Truth` (`3` verification steps before `1` state write).
- **Clean Subtraction Rule (`gap = desire - reality`)**: Count an item in `Reality` **only** when it ties back to an item in `Desire`. Unindexed finds sit in a separate holding state so subtraction never lies.
- **Liberal Quarantine of Mistake-Products (`Pass | Quarantine | Block-Malicious`)**: Keep `Quarantine` separate from `Reality` (`gap = desire - reality`), and **be liberal in keeping mistake-products** (off-spec records, unindexed finds, duplicates, partial/anomalous artifacts) whenever they do not destroy or attack the system — mistake-products carry learning, audit, and future-matching value. Hard-block or destroy only genuinely malicious or destructive payloads.
- **Maker != Checker**: No automated worker approves its own work into final `Reality`; a separate authority (human sign-off) owns final custody approval.

---

## 4. Continuity Policies *(Decomposing "Homeostasis" Into Clear Guards)*
Rather than dumping all external conditions into one vague "Homeostasis" bucket, external health splits into **three specific guards**:

1. **Input Hygiene *(Anti-Pollution)***: Reject non-target record types from entering `Desire`, and block incomplete or corrupt artifacts from entering `Reality`.
2. **Resource & Etiquette Envelope**: Enforce hard floors on storage reserve, closed network/sandbox perimeters, local caching before remote requests (`24h` search cache, `1`-by-`1` fetches, zero anti-bot bypass), and pending-review caps.
3. **Pace & Stagnation Guard**:
   - **Non-Growing Gap**: Acquisition capacity must stay ahead of incoming `Desire` growth; at `gap = 0`, maintain a low-cost watch pulse.
   - **Human Stagnation Check *(Halting Escape)***: When `gap > 0` fails to shrink across consecutive cycles, pause blind retries and ask the human observer to judge whether the remaining items are unobtainable or require manual action.

---

## 5. Proof, Critique & Reporting Policies
- **Have Critiques *(Keep Stepping)***: Attach critiques that expose conditions that **actually break a rule or the system**; let ongoing self-doubt keep you sharp without paralyzing motion — call out diminishing returns and take the next real step.
- **Route-Indexed `Input -> Output` Checks**: Describe every test by the exact route used to report problems (`Product > Machine > Sub-Machine`), feeding explicit `Inputs` and asserting the `Desired Output` (`Pass` + `Hold_Bin` accounting).
- **Dual-Tier Reporting**:
  - **Strategic Summary *(Sent)***: `Problems`, `Solutions`, and `What Next` in one short plain sentence each (`<= 27` words), stating whether `gap` shrank or grew since last check.
  - **Technical Detail *(Saved Locally)***: Component-routed diagnostics (`Product > Machine > Sub-Machine` — broken check, missing input, fix, and proof).
