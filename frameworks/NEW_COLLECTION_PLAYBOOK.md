# Six-Stage Build Loop & Four-Step New-Product Playbook

## Six-Stage Build Loop
- **Stage 1 — Split Layers**: Carve the product into engines, compartments, and single-job sub-compartments.
- **Stage 2 — Write Maps**: Write `DESIGN.txt` and root plus compartment `ARCHITECTURE.txt` maps (`<=80` cols, basic verbs, noun inputs).
- **Stage 3 — Check Edge Cases**: Check maps against empty feeds, duplicate files, unmatched items, and cold boot.
- **Stage 4 — Match Code**: Update `src/` so every function matches its `ARCHITECTURE.txt` action and inputs.
- **Stage 5 — Run Tests**: Pass compartment unit tests, E2E tests, and `audit_engine_compliance.py`.
- **Stage 6 — Tag Release**: Commit, tag a barebones or context version, and push to GitHub.

## Four-Step New-Product Playbook
- **Step 1 — Clone Barebones Core**: Clone `Collection_Engine` (`CE`) and `Intelligence-Engine` (`collection_IE`) with zero core code changes.
- **Step 2 — Add Subject Spec**: Create `subjects/<product>/subject.yaml` and `plugin.py` with ID keys, quality tiers, and hash matchers.
- **Step 3 — Lock Policy File**: Copy `policies/MISSION_TEMPLATE.json` to `subjects/<product>/mission_policy.json` (`chmod 0444`) and set `IE_POLICY_PATH`.
- **Step 4 — Point Subject Adapter (`Ama`)**: Point `Auditors`, `Acquisition`, `HTML Cache`, and `Sandbox` at the new product's sources and feeds.
