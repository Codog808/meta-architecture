# Viewpoint Switch, Critique Triage & Linguistic Policy Checker (`POV_SWITCH`)

## 1. Two Conversation Modes: `open` vs. `project`

Strict vocabulary limits during open design kill critical thinking, while running an active project without boundaries causes context sprawl. Conversations separate into **two modes**:

1. **`open` Mode *(Default — Critical Thinking & Architecture Design)***:
   - Used when exploring ideas, questioning assumptions, or designing frameworks outside project execution.
   - **Rules Applied**: **None** — natural language, open debate, and zero `policy-checker` overhead.
2. **`project` Mode *(Active Execution — `strategic` | `operational` | `technical`)***:
   - Engaged when running, fixing, testing, or reporting on an active project (typically segmented across dedicated Operational and Strategic agents while design chat stays `open`).
   - **Rules Applied**: Strict `pov` vocabulary ceiling, noun-adjacency enforcement, **mandatory closing `Critique` at every level**, component-nested **Problem Map (`PROBLEMS.md`)**, and **`policy-checker` validation**.

---

## 2. How the Switch Works (`state.json`)

A single `state.json` file maps each `conversation_id` (human chat or dedicated agent) to its `mode`, target `project`, and active `pov`:

```json
{
  "default_mode": "open",
  "conversations": {
    "conv-human-design": {
      "mode": "open",
      "project": null,
      "pov": null,
      "updated_at": "2026-12-06T19:45:00Z"
    },
    "conv-ops-worker": {
      "mode": "project",
      "project": "Project_X",
      "pov": "operational",
      "updated_at": "2026-12-06T19:45:00Z"
    },
    "conv-strategic-reporter": {
      "mode": "project",
      "project": "Project_X",
      "pov": "strategic",
      "updated_at": "2026-12-06T19:45:00Z"
    }
  }
}
```

### Switch Commands
- **Enter / Switch Project POV**: `pov focus <project> <strategic|operational|technical>` (or `pov set <strategic|operational|technical>`).
- **Exit Back to Open Thinking**: `pov open` — sets `mode: "open"` immediately.

---

## 3. Rules in `project` Mode (`strategic` · `operational` · `technical`)

When `mode == "project"`, **every response** obeys its row below and ends with a `Critique`:

| `pov` | Purpose | Allowed Nouns *(Ceiling)* | Allowed Verbs | Adjectives | Blocked Content | Closing `Critique` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`strategic`** | Goal-focused truth & `Problem / Answer / What's Next` | **`6` nouns**: `Goal`, `Desire`, `Reality`, `Quarantine`, `Gap`, **`Homeostasis`** *(+ target names & counts)* | **`6` verbs**: `is`, `has` *(sets)* · `run`, `wait`, `fault`, `halt` *(control)* | **`0`** | `CRUD`, machines, containers, ports, capabilities, code, **all filenames**, **all adjectives** | **Required** |
| **`operational`** | Moving items across machines & human frontends | Strategic `6` + `Frontend` *(Text, CLI, Web, Mail)*, `Engine`, `Extract`, `Transform`, `Load`, `Sandbox`, `Tunnel`, `Queue`, `Hold`, `Backup`, `Human`, `Worker` | Strategic `6` + **`CRUD` (`create`, `read`, `update`, `delete`)** + **`check`** | **`0` decorative** | **All filenames**, file trees, line numbers, SQL, CLI flags, stack traces | **Required** |
| **`technical`** | Building, testing & debugging code/infra | Files, folders, tables, queries, ports, flags, diffs, tests, timings | Plain CS & engineering verbs | Measurements & types | Marketing filler & academic word-slop | **Required** |

### Core `strategic` Focus & Isolation Rules
- **Sub-Goal Focus Rule**: Strategic responses **do not** need to repeat `Desire`, `Reality`, and `Gap` on every report; state only the Strategic nouns relevant to the `Goal` or sub-goal in focus (such as `Homeostasis`, `Collection Engine`, or `Persistence`).
- **`Homeostasis` in Strategic**: Operational health, resource floors, and runtime stability surface at the Strategic level strictly through **`Homeostasis`** (`Homeostasis is run`, `Homeostasis has fault`, `Homeostasis is in wait`) without leaking technical nouns.
- **`Quarantine` Ingress**: Non-destructive outside items enter `Quarantine` first until `Human` promotes verified items into `Reality`.

---

## 4. Operational -> Strategic Push/Pull Pipeline (`Problem / Answer / What's Next`)

Operational execution and Strategic reporting run in separate agent contexts:

1. **Operational Push (`pov ops-push`)**: Operational agents fix problems and push structured updates into `<project>/runtime/reports/ops_inbox.jsonl` (linking `problem_id`, `component`, resulting state, and remaining blocker).
2. **Strategic Pull (`pov ops-pull` -> `strategic-pov` Agent)**: A dedicated `strategic-pov` agent pulls the operational queue and translates it into a zero-technical **3-part Strategic brief**:
   - **`Problem`**: Which `Goal` or `Homeostasis` target had `fault`, `wait`, or `Gap`.
   - **`Answer`**: What state changed (`Homeostasis is run`, `Reality has N`, `Gap is N`).
   - **`What's Next`**: Which `Goal` or `Homeostasis` target runs or waits next.
   - **`Critique`**: Top remaining Strategic risk (`extravagant` return tier first).

---

## 5. Component-Headed Hierarchical Unordered-List Problem Map (`PROBLEMS.md`)

All problems discovered in execution, critiques, or open discussion are stored in `PROBLEMS.json` and rendered into `PROBLEMS.md` as a **component-headed nested unordered list**:

- Top-level Markdown headers name each system part (`## Collection Engine`, `## Intelligence Engine`, `## Subject Engine`, `## Homeostasis`, `## Persistence`).
- Parent problems sit as top-level unordered bullets (`- ...`) under their component header.
- Granular sub-problems discovered while facing a parent problem nest as indented sub-lists (`  - ...`) directly under that parent bullet, tagging return tier (`extravagant`, `moderate`, `diminishing`) and conjoining clusters.

```markdown
## Collection Engine
- **`P-005`** [`moderate` · `open`]: Frontend layout looks gross during daily review.
  - **`P-006`** [`moderate` · `open`]: Queue cards crowd metadata and controls into dense blocks.
  - **`P-007`** [`diminishing` · `open`]: Palette lacks contrast between Queue and Reality states.
```

---

## 6. Enforcement: Noun-Adjacency Gate (`pov check-strategic`) + `policy-checker` AI

When `mode == "project"`, enforcement runs in two layers (`Maker != Checker`):

1. **Noun-Adjacency Token Gate (`pov check-strategic`)**:
   - Scans token windows around Strategic verbs (`is`, `has`, `run`, `wait`, `fault`, `halt`) and Strategic nouns (`Goal`, `Desire`, `Reality`, `Quarantine`, `Gap`, `Homeostasis`) across the **entire** Strategic text.
   - Any unauthorized noun or adjective (such as `capability`, `rootless`, `torrent`, `container`) adjacent to an allowed verb/noun or anywhere in Strategic output is immediately flagged with its exact adjacency window and pruned or denied.
2. **`policy-checker` Read-Only AI**:
   - Verifies contextual grammar, sub-goal focus, and closing `Critique` compliance (`1` rewrite pass cap on a lightweight model).

---

## 7. Self-Critiques *(Conditions That Break This Policy)*

1. **Nested List Sprawl**:
   - Deeply nested sub-lists can hide `extravagant` blockers under cosmetic parent items; keep a top summary count of open `extravagant` items and group shared root causes via `cluster`.
2. **Over-Pruning Target Names**:
   - Strict token allowlists can reject valid component names (`Collection Engine`, `Project X`) unless registered target names are masked as single proper-noun tokens before checking verb/noun adjacency.
