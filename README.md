# Meta-Architecture

## Purpose
This repository holds the six-layer product structure, plain-word policy, compliance checker, and barebones engine templates for building `Gap == 0` collection systems.

## Companion Engines
- **Collection Engine (`CE`)**: Barebones catalog truth, review queue, and custody vault (`Codog808/Collection_Engine`).
- **Collection Intelligence Engine (`collection_IE`)**: Barebones shift controller, health checker, and dual-tier mail sender (`Codog808/Intelligence-Engine`).
- **Subject Engine (`Ama` / `SE`)**: Context adapter for VPN perimeter, source readers, HTML page cache, feeds, and offline file hashing (`Codog808/Ama`).

## Six-Layer Product Structure
- **Layer 1 — Product**: Names the system and tracks open items toward `Gap == 0`.
- **Layer 2 — Engine**: Splits the product into `CE`, `collection_IE`, and `SE`.
- **Layer 3 — Compartment**: Groups related components in a folder with its own `ARCHITECTURE.txt` and `tests/<compartment>/`.
- **Layer 4 — Sub-Compartment**: Gives each component one clear job.
- **Layer 5 — Action**: Uses one basic verb (`Out = Verb( Input )`).
- **Layer 6 — Input**: Lists the exact files, cached HTML pages, tokens, or human approvals required.

## Quick Start
- Run `python3 scripts/audit_engine_compliance.py --repo . --require-compartment-arch` to check maps, plain words, and domain bleed.
- Run `python3 scripts/scaffold_new_collection.py --name <product> --out <dir>` to create a new barebones collection workspace.
- Run `python3 -m unittest discover -s tests -t . -v` to verify all framework tests.
