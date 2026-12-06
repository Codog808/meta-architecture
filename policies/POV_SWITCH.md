# Viewpoint Switch, Critique Triage & Linguistic Policy Checker (`POV_SWITCH`)

## 1. Two Conversation Modes: `open` vs. `project`

Applying strict vocabulary cages during open brainstorming kills critical thinking, while running an active project without boundaries causes context sprawl. Conversations therefore separate cleanly into **two modes**:

1. **`open` Mode *(Default — Critical Thinking & Architecture Design)***:
   - Used when exploring ideas, questioning assumptions, or designing frameworks (outside active project execution).
   - **Rules Applied**: **None** — full natural language, open debate, and zero `policy-checker` overhead.
2. **`project` Mode *(Focusing on a Project — `strategic` | `operational` | `technical`)***:
   - Engaged **only** when actively running, developing, testing, or shipping a project.
   - **Rules Applied**: Strict `pov` language boundaries, **mandatory closing `Critique` at every level**, persistent **Problem Triage** (including conjoining problems and return tiers), and **`policy-checker` validation**.

---

## 2. How the Switch Works (`state.json`)

A single `state.json` file tracks each `conversation_id`'s `mode`, target `project`, and active `pov`:

```json
{
  "default_mode": "open",
  "conversations": {
    "conv-design-chat": {
      "mode": "open",
      "project": null,
      "pov": null,
      "updated_at": "2026-12-06T19:22:00Z"
    },
    "conv-project-run": {
      "mode": "project",
      "project": "Project_X",
      "pov": "strategic",
      "updated_at": "2026-12-06T19:22:00Z"
    }
  }
}
```

### Switch Commands
- **Enter / Switch Project POV**: `pov focus <project> <strategic|operational|technical>` (or `pov set <strategic|operational|technical>` when already focused on a project).
- **Exit Back to Open Thinking**: `pov open` — sets `mode: "open"` and turns off all POV restrictions immediately.

---

## 3. Rules Implemented in `project` Mode (`strategic` · `operational` · `technical`)

When `mode == "project"`, **every single response** in `strategic`, `operational`, and `technical` obeys its row below **and** ends with a mandatory `Critique` section:

| `pov` | Purpose | Allowed Nouns *(Ceiling)* | Allowed Verbs | Adjectives | Blocked Content | Closing `Critique` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`strategic`** | Whole-project `GRL` truth & direction | **`5` nouns**: `Goal`, `Desire`, `Reality`, `Quarantine`, `Gap` *(+ target names & counts)* | **`6` verbs**: `is`, `has` *(sets)* · `run`, `wait`, `fault`, `halt` *(control)* | **`0`** | `CRUD`, machines, stages, ports, code, **all filenames**, **all adjectives** | **Required on every response** |
| **`operational`** | Moving items across machines & human frontends | Strategic `5` + `Frontend` *(Text, CLI, Web, Mail)*, `Engine`, `Extract`, `Transform`, `Load`, `Sandbox`, `Tunnel`, `Queue`, `Hold`, `Backup`, `Human`, `Worker`, `Homeostasis` | Strategic `6` + **`CRUD` (`create`, `read`, `update`, `delete`)** + **`check`** | **`0` decorative** | **All filenames**, file trees, line numbers, SQL, CLI flags, stack traces | **Required on every response** |
| **`technical`** | Building, testing & debugging code/infra | Files, folders, tables, queries, ports, flags, diffs, tests, timings | Plain CS & engineering verbs | Measurements & types | Marketing filler & academic word-slop | **Required on every response** |

### Core `project` Mode Rules
- **`Quarantine` Ingress**: Every non-destructive outside item enters `Quarantine` first until `Human` promotes verified items into `Reality` (split in `operational` into `Queue` for ready candidates and `Hold` for mistake-products).
- **Side `Goal` vs. `Homeostasis`**: Conditions allowing one more safe step while unmet are separate `Goal`s (`Gap > 0`); stop-the-line safety limits live in `operational` `Homeostasis` and flip `strategic` state to `wait` or `fault`.

---

## 4. Critique Monitoring & Problem Triage Ledger (`Surface -> Group -> Triage`)

### Why Critiques Must Feed a Persistent Problem List
A human operator holds the vision/idea, so underlying structural, operational, and code flaws stay hidden if `strategic` summaries only report one top headline problem. Requiring a **`Critique` at the end of every `strategic`, `operational`, and `technical` response** turns daily execution into a continuous problem sensor.

Every new problem surfaced in a `Critique` is recorded in the project's **`problems.json` / `PROBLEMS.md` ledger** with three triage fields:
1. **Level (`pov`)**: `strategic`, `operational`, or `technical`.
2. **Return Tier (`return_tier`)**:
   - **`extravagant`**: High-leverage fix (unlocks major speed, safety, or gap reduction, or stops a rule-breaking failure).
   - **`moderate`**: Worth fixing in normal course once high-leverage items clear.
   - **`diminishing`**: Low return / nitpick — explicitly parked so execution keeps stepping instead of stalling.
3. **Conjoining Group (`cluster_id` / `conjoins_with`)**: Links multiple surface problems across levels that share **one root cause**, allowing a single fix to resolve several problems at once.

```json
{
  "id": "P-014",
  "pov": "operational",
  "problem": "Per-row database commits slow batch loads and inflate telemetry latency",
  "return_tier": "extravagant",
  "cluster_id": "sqlite-connection-churn",
  "conjoins_with": ["P-011", "P-013"],
  "status": "open"
}
```

---

## 5. Enforcement: Mechanical Script + `policy-checker` AI (`Maker != Checker`)

When `mode == "open"`, enforcement is skipped completely. When `mode == "project"`:

1. **Working Agent (`Implementer`)**: Reads `state.json[conversation_id]` (`project` + `pov`), drafts the response, includes the closing `Critique`, and logs any newly discovered problem to the triage ledger.
2. **Mechanical Gate *(Fast Script)***: Checks valid `state.json`, checks that a `Critique` block exists, and flags raw `.py`/`.sh`/`.db` path strings in `strategic` or `operational` text.
3. **`policy-checker` Agent *(Separate Read-Only AI)***: Parses grammar in context (nouns vs. verbs vs. adjectives, altitude bleed, and whether the closing `Critique` names real problems + return tiers) and returns `{ "pass": true | false, "violations": [...], "rewrite": "..." }` (capped at `1` rewrite pass on a fast lightweight model).

---

## 6. Self-Critiques *(Conditions That Break This Policy)*

1. **Problem-List Flood (`1,000` Untriaged Items)**:
   - Logging every critique without grouping turns the problem list into a new unreadable wall.
   - **Bound**: Group related symptoms under shared `cluster_id`s (`conjoining problems`) and filter the default view to `status == "open"` + `return_tier == "extravagant"`.
2. **Checker Overhead on Simple Project Steps**:
   - Calling a second agent can add latency; keep `policy-checker` read-only on a fast model with a `1`-pass cap, and bypass it completely in `open` mode.
