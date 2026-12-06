# Viewpoint Switch & Linguistic Policy Checker (`POV_SWITCH`)

## 1. Purpose

Conversations lose focus when strategic goals, operational flows, and technical file details mix inside the same window. This policy defines **three viewpoint states** (`strategic`, `operational`, `technical`), a **`state.json` switch** per conversation, and a separate **`policy-checker` agent** (`Maker != Checker`) to parse language compliance.

---

## 2. The Three Viewpoint States (`POV`)

| State (`pov`) | Purpose | Allowed Nouns *(Ceiling)* | Allowed Verbs | Adjectives | Blocked Content |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`strategic`** | Whole-system `GRL` truth and direction | **`5` nouns**: `Goal`, `Desire`, `Reality`, `Quarantine`, `Gap` *(+ proper target names & counts)* | **`6` verbs**: `is`, `has` *(sets)* · `run`, `wait`, `fault`, `halt` *(control)* | **`0`** | `CRUD`, machines, stages, folders, ports, code, **all filenames**, **all adjectives** |
| **`operational`** | Moving items safely across machines and human frontends | Strategic `5` + `Frontend` *(Text, CLI, Web, Mail)*, `Engine`, `Extract`, `Transform`, `Load`, `Sandbox`, `Tunnel`, `Queue`, `Hold`, `Backup`, `Human`, `Worker`, `Homeostasis` | Strategic `6` + **`CRUD` (`create`, `read`, `update`, `delete`)** + **`check`** | **`0` decorative** | **All filenames**, file trees, line numbers, SQL queries, CLI flags, stack traces |
| **`technical`** | Building, testing, and debugging code and infrastructure | Files, directories, tables, queries, ports, flags, diffs, tests, timings | Plain computer-science and engineering verbs | Measurements & types | Marketing filler and academic word-slop |

### Core State Rules
- **Mandatory Closing `Critique`**: Every operating response (`operational` — and `strategic` / `technical` plans or actions) must close with a concise **`Critique`** section naming the sharpest condition that could break a rule or the system (or stating diminishing returns so execution keeps stepping); `policy-checker` fails any operating response missing its closing `Critique`.
- **`Quarantine` Ingress**: Every non-destructive outside item enters `Quarantine` first until `Human` promotes verified items into `Reality` (split in `operational` into `Queue` for ready candidates and `Hold` for mistake-products).
- **Side `Goal` vs. `Homeostasis`**: Conditions allowing one more safe step while unmet are separate `Goal`s (`Gap > 0`); stop-the-line safety limits live in `operational` `Homeostasis` and flip `strategic` state to `wait` or `fault`.

---

## 3. Per-Conversation State (`state.json`) & The Switch

Each workspace or agent host keeps a single `state.json` file mapping each `conversation_id` to one active viewpoint (`strategic`, `operational`, or `technical`):

```json
{
  "default_pov": "operational",
  "conversations": {
    "conv-strategic-deck": {
      "pov": "strategic",
      "updated_at": "2026-12-06T19:15:00Z"
    },
    "conv-project-ops": {
      "pov": "operational",
      "updated_at": "2026-12-06T19:15:00Z"
    },
    "conv-engine-bench": {
      "pov": "technical",
      "updated_at": "2026-12-06T19:15:00Z"
    }
  }
}
```

- **Switching State**: A single switch command (`pov set <strategic|operational|technical>`) updates `conversations[<conversation_id>].pov` in `state.json`.
- **Reading State**: Before answering, the working agent reads its `conversation_id` from `state.json` (falling back to `default_pov` when unset) and applies only that viewpoint's rules.

---

## 4. Program Check vs. AI Linguistic Check (`Maker != Checker`)

### Why a Regular Program Alone Cannot Parse Language Rules
- A deterministic script handles **mechanical checks** in milliseconds: valid `state.json` structure, line-width caps (`<= 80` cols), and regex detection of file extensions (`.py`, `.sh`, `.db`) or raw paths.
- A deterministic script **cannot** reliably parse parts of speech or meaning in English — words like `run`, `check`, `hold`, or `open` shift between nouns, verbs, and adjectives depending on context, and tactical details can hide behind plain spelling.

### Two-Agent Execution Flow (`Implementer -> policy-checker`)

```text
  [state.json] ──► 1. Working Agent (Implementer)
                        Drafts reply or doc in active POV
                                   │
                                   ▼
                   2. Mechanical Gate (Fast Script)
                        Checks JSON validity & file-path leaks
                                   │
                                   ▼
                   3. policy-checker Agent (Separate Read-Only AI)
                        Parses nouns, verbs, adjectives & POV bleed
                        Returns: { pass: true | false, violations, rewrite }
```

- **`policy-checker` Input Contract**: Receives **only** `{ "pov": "<strategic|operational|technical>", "text": "<draft>" }` and the rule table in Section 2, with zero access to write tools or conversation history.
- **`policy-checker` Output Contract**:
  ```json
  {
    "pov": "strategic",
    "pass": false,
    "violations": [
      "Adjective used: 'canonical'",
      "CRUD verb used in strategic POV: 'create'",
      "Filename leaked in strategic POV: 'collector.db'",
      "Missing required closing Critique section"
    ],
    "rewrite": "Project_X: Goal is Gap = 0. Desire has 100. Reality has 25. Quarantine has 10. Gap is 75. State is run."
  }
  ```

---

## 5. Self-Critiques *(Preventing New Bottlenecks)*

1. **Checker Latency & Infinite Rewrite Loops**:
   - Running a second agent on every turn can add delay or cause endless back-and-forth edits.
   - **Bound**: Run `policy-checker` on a fast lightweight model, cap rewrites at **`1` pass** (if `pass == false`, accept the checker's `rewrite` or surface violations directly), and skip linguistic noun/verb caps when `pov == "technical"`.
2. **Proper Names vs. Forbidden Nouns**:
   - Project names (`Project_X`, `Project_Y`) and numbers (`14,706`, `2`) are identifiers, not vocabulary violations; `policy-checker` treats proper target identifiers and counts as valid data values.
3. **Human Prompt Freedom**:
   - The `POV` filter governs **agent outputs and repository documents**, never forcing the human operator to speak in restricted grammar when typing or talking.
