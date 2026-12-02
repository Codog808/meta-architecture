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

```text
  DATA LOOPS (What shrinks to gap = 0)        MACHINE LOOPS (How work runs)
  ====================================        =============================

  [1. Master Collection Loop]                 [A. Truth & Custody Machine]
      Desire : All valid catalog items            Goal : Hold clean Desire & Reality
      Reality: All verified held items            Loop : Sync valid targets & record
      Gap    : desire - reality -> 0                     human-approved custody (gap = 0)
                 │                                              ▲
                 ▼                                              │ verified proof
  [2. Category / Domain Loop]                 [B. Pace & Control Machine]
      Desire : Valid items in 1 category          Goal : Fill bounded slice without overload
      Reality: Held items in 1 category           Loop : 1. Fast stream (keep up with new)
      Gap    : category_desire - held -> 0               2. Cached batch (catch up on old)
                 │                                              │ target slice
                 ▼                                              ▼
  [3. Single Item Loop (Primitive Floor)]     [C. Acquisition & Check Machine]
      Desire : 1 complete, verified item          Goal : Turn raw candidate into proof
      Reality: 0 (missing) or 1 (verified)        Loop : Fetch -> Complete -> Verify
      Gap    : 1 - reality -> 0                          (Pass -> [A] | Hold -> Bin)
```

---

## 3. `Product <-> Machine` Reframing & Wall Standards

Instead of inventing deep layer names, every zoom level uses **one paired pattern**:
- **What is made**: `Product` $\leftarrow$ combined from `Sub-Products`
- **What makes it**: `Machine` $\leftarrow$ built from `Sub-Machines`
- **Address route**: `Product > Machine > Sub-Machine`

Zoom into any `Machine`, and its `Sub-Product` becomes the **new `Product`** built by its `Sub-Machines`, stopping at an atomic **Real Machine** (a concrete tool that needs no inner map).

### Three Standards for Drawing a Wall
Splitting into more boxes is **not** automatically a good abstraction. A wall between two `Machines` is earned only when it passes all three checks:
1. **Distinct Sub-Product**: Each `Machine` outputs a standalone, nameable, testable `Sub-Product` (not half-finished internal state).
2. **Natural Seam**: Across the wall, at least one property genuinely changes — **trust level**, **execution pace**, or **reason to change** (information hiding).
3. **Narrow Handoff**: The connection *between* two `Machines` is simpler than the logic *inside* either `Machine`. If a box cannot be named in one clean noun or only passes work `1 -> 1`, redraw the wall.

---

## 4. The Three Internal Loops (`Purpose`, `Architecture`, `Operations`)

| Pillar | Core Question | Loop Pattern | Stop Condition |
| :--- | :--- | :--- | :--- |
| **Purpose** | *How far are we from Desire?* | **`TOTE`**: Check `gap` -> Run -> Re-check `gap` -> Exit | `gap = 0` *(No longer needed)* |
| **Architecture** | *Where do walls and names sit?* | **`Map`**: Frame `1 Product` -> Split `Machines` -> Name (`1` word) -> Reframe | Hit atomic `Real Machines` |
| **Operations** | *Is raw input worthy of output?* | **`OODA`**: Observe -> Orient (vs. `Source_of_Truth`) -> Decide (`Pass \| Hold`) -> Act | Batch empty *(3 checks before 1 act)* |
