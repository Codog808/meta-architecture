# `GRL` (`Goal -> Reframe -> Loop`) & Mapping Framework

## 1. `GRL` in Plain Words

Every system, subsystem, or task starts with the same three questions:

- **Goal**: *What are we doing?* *(Establishes the prerequisites for Desire.)*
- **Reframe**: *What is our Desire, our Reality, and our Quarantine?*
  - **Desire**: *How do we know what we want?* *(The authoritative target set or standard.)*
  - **Reality**: *What do we have?* *(The verified set currently held that matches Desire.)*
  - **Quarantine *(Mistake-Products)***: *What missed Desire without harming the system?* *(Liberal retention: keep off-spec, unmatched, duplicate, or anomalous "mistake-products" safely aside whenever they are non-destructive and non-malicious — mistake-products hold diagnostic, provenance, and future-reclassification value. Destroy or hard-block only genuinely malicious or system-destroying payloads.)*
- **Loop**: *When are we done?* *(`gap = 0`, where `gap = desire - reality`; `Quarantine` stays outside `Reality` so `gap` math never lies while zero non-malicious mistake-products are lost.)*

While `gap > 0`, **the loop is the constant** driving work forward. When `gap = 0`, the product is complete (or drops to a quiet watch if `Desire` can grow over time).

---

## 2. Data Loops vs. Machine Loops *(Agnostic Model)*

Recursion splits cleanly along two distinct axes so *what* is being completed never tangles with *who* performs the work:

1. **Data Loops *(Slicing the Target Set)***: Recursively narrow the scope from the whole universe down to a single atomic item (`Catalog -> Category -> Single Item`), each with `gap = desire - reality`.
2. **Machine Loops *(Running the Transformations)***: Separate tools/subsystems that maintain `Desire`, pace daily slices, and transform raw candidates into verified `Reality`.

- Data Loops vs. Machine Loops
  - Data Loops (`What shrinks to gap = 0`: `Collection -> Category -> Single Item`)
    - Master Collection Loop: `Desire (all valid items) - Reality (all verified items) -> Gap = 0`
    - Category Loop: `Category Desire - Held Category Items -> Gap = 0`
    - Single Item Loop: `1 Target Item - Verified Item (0 | 1) -> Gap = 0`
  - Machine Loops (`How work runs`)
    - Truth & Custody Machine: `Sync valid Desire -> Record human-approved Reality -> Hold Quarantine`
    - Pace & Control Machine: `Fast stream (new items) + Cached batch (old backlog) -> Target Slice`
    - Acquisition & Check Machine: `Fetch -> Complete -> Verify -> (Pass: Custody | Off-spec: Quarantine)`

---

## 3. `Product <-> Machine` Reframing & Wall Standards

Instead of inventing deep layer names or drawing 2D box diagrams, every map (and **only** maps or problem lists — normal open conversation stays in plain prose) uses **two plain-text primitives**:
- **Structure Map (`2-Space Nested Unordered List`)**: `-` bullets indented by `2` spaces (`Root -> Branch -> Item -> Detail`, capped at `4` indent levels; start a new root bullet to zoom deeper).
- **Workflow Map (`Inline Arrow Chain`)**: Single-line `A -> B -> C` chains nested under bullets to show sequence, branching, and loop exits (`Check -> Run -> (Gap > 0: repeat | Gap = 0: stop)`), with **zero Mermaid, zero 2D ASCII boxes, and zero multi-column map tables**.
- **Paired Reframing**: `Product` comes from `Sub-Products`, `Machine` comes from `Sub-Machines`, and routes read `Product > Machine > Sub-Machine`.

Zoom into any `Machine`, and its `Sub-Product` becomes the **new `Product`** built by its `Sub-Machines`, stopping at an atomic **Real Machine** (a concrete tool that needs no inner map).

### Three Standards for Drawing a Wall
Splitting into more boxes is **not** automatically a good abstraction. A wall between two `Machines` is earned only when it passes all three checks:
1. **Distinct Sub-Product**: Each `Machine` outputs a standalone, nameable, testable `Sub-Product` (not half-finished internal state).
2. **Natural Seam**: Across the wall, at least one property genuinely changes — **trust level**, **execution pace**, or **reason to change** (information hiding).
3. **Narrow Handoff**: The connection *between* two `Machines` is simpler than the logic *inside* either `Machine`. If a box cannot be named in one clean noun or only passes work `1 -> 1`, redraw the wall.

---

## 4. The Three Internal Loops (`Purpose`, `Architecture`, `Operations`)

- Internal System Loops
  - Purpose Loop (`TOTE` — *How far are we from Desire?*)
    - Workflow: `Check Gap -> Run -> Re-check Gap -> (Gap > 0: repeat | Gap = 0: stop)`
  - Architecture Loop (`Map` — *Where do walls and names sit?*)
    - Workflow: `Frame 1 Product -> Split Machines -> Name in 1 Noun -> (Composite: reframe | Real Machine: stop)`
  - Operations Loop (`OODA` — *Is raw input worthy of output?*)
    - Workflow: `Observe -> Orient vs. Source_of_Truth -> Decide (Pass | Hold) -> Act -> (Batch empty: stop)`
