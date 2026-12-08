# Viewpoint Switch, Critique Triage & Linguistic Policy Checker (`POV_SWITCH`)

## 1. Two Conversation Modes: `open` vs. `project`

Strict vocabulary limits during open design kill critical thinking, while running an active project without boundaries causes context sprawl. Conversations separate into **two modes**:

1. **`open` Mode *(Default — Read & Plan Only · Coordinator)***:
   - Used for critical thinking, architecture design, problem triage, and delegating execution to SMEs.
   - **Rules Applied**: Natural language with zero `policy-checker` overhead, **hard-locked to Read & Plan Only** (`PreToolUse` blocks all code, config, container, and git mutations; execution must delegate to component SMEs).
2. **`project` Mode *(Active Project — `strategic` | `operational` | `technical`)***:
   - **`project:strategic`** *(Coordinator switches between `open` and `project:strategic`, staying `open` by default)*: **Hard-locked to Read & Plan Only** PLUS `6`-noun / `6`-verb Strategic vocabulary ceiling and `policy-checker` validation.
   - **`project:operational` & `project:technical`** *(Component SMEs on `TEAMWORK_BOARD.md`)*: May execute inside their assigned `--component` wall (`ce-sme`, `ie-sme`, `se-sme`) while `PreToolUse` blocks sibling-engine edits.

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
- **Enter / Switch Project or Component POV**: `pov focus <project> <strategic|operational|technical> [--component "<Component>"]` (locks that chat to one component and blocks sibling-engine edits via `PreToolUse`).
- **Claim Active Work (`in_progress`)**: `pov problem start <P-ID> [--note "..."]` marks the item `in_progress` in `PROBLEMS.md` and appends an `OPS-*` work notice to `ops_inbox.jsonl`.
- **Exit Back to Open Thinking (With Coordinator Auto-Sync)**: `pov open [--coordinator <project>]` — sets `mode: "open"` immediately; with `--coordinator`, `PreInvocation` automatically injects `[COORDINATOR SYNC]` whenever any component chat adds, starts, or solves problems.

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

## 4. Shared SME Teamwork Board (`TEAMWORK_BOARD.md`) & Coordinator Delegation

The **Coordinator** holds `open` (default) and switches into `project:strategic` on demand — never touching code in either mode. All implementation and runtime execution route to component SMEs living on the shared Teamwork Board:

1. **Shared Board (`pov board show` / `pov board post` -> `TEAMWORK_BOARD.md`)**: Coordinator, `ce-sme`, `ie-sme`, and `se-sme` post structured updates on one shared board file (`teamwork_board.jsonl` + `TEAMWORK_BOARD.md`), auto-injected by `PreInvocation` so Coordinator and SMEs share live context.
2. **Operational Push (`pov ops-push` / `pov problem start`)**: Component SMEs claim problems, execute fixes inside their assigned directory wall, and push updates to `ops_inbox.jsonl` and `TEAMWORK_BOARD.md`.
3. **Strategic Synthesis (`Coordinator` in `project:strategic` + `pov problem overview`)**: Coordinator pulls `ops_inbox.jsonl` and emits a zero-technical **3-part Strategic brief** (`Problem` / `Answer` / `What's Next` + `Critique`) without needing a separate `strategic-pov` subagent.

---

## 5. Active-Only Problem Map (`PROBLEMS.md`), Archive (`SOLVED_PROBLEMS.md`) & Diminishing Returns

- **Canonical Product (`Meta-Architecture > Problem Tracker`)**: The Problem Tracker is a canonical Product of `meta-architecture` (`products/problem_tracker/`), implementing the domain-free `PROBLEMS.json` ledger, return-tier conjoiner, active/solved/pinned Markdown renderer, and `pov check-strategic` noun-adjacency gate invoked by `pov problem` and `pov check-strategic`.

### Active vs. Archived Separation
- **`PROBLEMS.md` *(Open Only)***: Renders strictly `open` and `in_progress` problems grouped under component headers (`## Homeostasis`, `## Persistence`, `## Subject Engine`, `## Intelligence Engine`, `## Collection Engine`) with nested sub-lists under parent bullets and causal problem chains at the top.
- **`SOLVED_PROBLEMS.md` *(Resolved & Halted Archive)***: Solved or halted items move immediately out of `PROBLEMS.md` into `SOLVED_PROBLEMS.md` so the active map stays uncluttered without losing historical provenance.

```markdown
## Collection Engine
- **`P-006`** [`moderate` · `open`]: Frontend layout looks gross during daily review — Fix: Clean up review page layout, card spacing, and state contrast.
  - **`P-007`** [`moderate` · `open`]: Review cards pack fields and verdict buttons into cramped blocks — Fix: Split video player, slot details, and verdict controls into clear rows.
```

### Objective Diminishing Returns Standard (`Return Tier & Stop-Iterating Rules`)
Every problem and branch iteration is classified by measurable `GRL` impact rather than subjective taste:

1. **`extravagant` *(Immediate Priority)***:
   - Flips a halted/faulted loop (`fault`/`wait` $\to$ `run`), prevents `Reality` or `Persistence` loss (`1` $\to$ `2` copies, disk floor protection), or solves **`>= 2` conjoined problems** with one root-cause fix.
2. **`moderate` *(Scheduled After `extravagant` Clears)***:
   - Cuts daily human `god` review steps/time by **`>= 20%`**, drops hot-path latency by **`>= 2x`**, or closes a `Homeostasis` monitoring blindspot.
3. **`diminishing` *(Parked Automatically — Stop-Iterating Rules)***:
   - **Rule A (`Zero-Delta Rule`)**: Moves `Gap` velocity by `0`, `Homeostasis` safety/visibility by `0`, and daily human review steps by **`< 20%`** (or targets hypothetical edge cases with `0` logged occurrences in `failures.jsonl`).
   - **Rule B (`2-Pass / 150-LOC Trial Cutoff`)**: If a trial branch exceeds **`2` iteration passes** or **`150` net LOC** without hitting its target metric, remaining polish is tagged `diminishing` and parked so execution keeps stepping.
   - **Rule C (`Regression Risk > Gain`)**: Rewriting or restyling a `Known-Good` component (`100%` passing tests, `0` live faults) solely for code aesthetics is parked as `diminishing`.

---

## 6. Known-Good Baseline vs. Trial Branch Iteration (`main` vs. `exp/*`)

Live production state (`Reality`, `Desire`, `Quarantine`, and cron loops) never runs experimental edits directly:

1. **`Known-Good` Source of Truth (`main` + `KNOWN_GOOD.json`)**: Live containers and cron schedules run strictly from `main`, pinned by commit SHAs and passing compliance/test counts in `KNOWN_GOOD.json`.
2. **Isolated Trial Worktrees (`exp/<slug>`)**: Every fix or UI experiment branches into an isolated `git worktree` bound to disposable SQLite copies and an ephemeral port (such as `:18765` beside live `:8765`).
3. **Promote or Discard Gate**: A trial branch merges to `main` (`Known-Good`) only when unit/route tests pass, compliance checks pass, and human `god` approves (before hitting the `2-Pass` diminishing-returns cutoff); failed or low-return trials are deleted in one command without touching `Known-Good`.

---

## 7. Enforcement: Noun-Adjacency Gate (`pov check-strategic`) + `policy-checker` AI

When `mode == "project"`, enforcement runs in two layers (`Maker != Checker`):

1. **Noun-Adjacency Token Gate (`pov check-strategic`)**:
   - Scans token windows around Strategic verbs (`is`, `has`, `run`, `wait`, `fault`, `halt`) and Strategic nouns (`Goal`, `Desire`, `Reality`, `Quarantine`, `Gap`, `Homeostasis`) across the **entire** Strategic text.
   - Any unauthorized noun or adjective (such as `capability`, `rootless`, `torrent`, `container`) adjacent to an allowed verb/noun or anywhere in Strategic output is immediately flagged with its exact adjacency window and pruned or denied.
2. **`policy-checker` Read-Only AI**:
   - Verifies contextual grammar, sub-goal focus, and closing `Critique` compliance (`1` rewrite pass cap on a lightweight model).

---

## 8. Self-Critiques *(Conditions That Break This Policy)*

1. **Nested List Sprawl**:
   - Deeply nested sub-lists can hide `extravagant` blockers under cosmetic parent items; keep a top summary count of open `extravagant` items and group shared root causes via `cluster`.
2. **Over-Pruning Target Names**:
   - Strict token allowlists can reject valid component names (`Collection Engine`, `Project X`) unless registered target names are masked as single proper-noun tokens before checking verb/noun adjacency.
