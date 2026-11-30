Meta-Architecture
=================

Purpose
-------
Holds the six-layer rules, limited-verb policy, compliance checker, and
barebones scaffolds for Collection Engine, collection_IE, and Ama (SE).

Layout
------
- DESIGN.txt & ARCHITECTURE.txt: Six-layer map for any Gap == 0 product.
- policies/AGENTS.md: Standing rules for layers, words, mail, and safety.
- policies/WORD_BUDGET.md: Allowed verbs, adjectives, and T/S format.
- policies/MISSION_TEMPLATE.json: Barebones 0444 policy for collection_IE.
- frameworks/: Six-stage build loop and 4-step new-product playbook.
- templates/: Barebones ARCHITECTURE.txt maps for CE, collection_IE, and SE.
- scripts/: Compliance checker and one-command new-product scaffolder.
- tests/: Unit tests for the checker and scaffolder.

Commands
--------
  ./scripts/audit_engine_compliance.py --repo . --require-compartment-arch
  ./scripts/scaffold_new_collection.py --name my_collection --out /tmp/demo
  python3 -m unittest discover -s tests -t . -v
