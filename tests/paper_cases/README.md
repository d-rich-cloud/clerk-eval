# tests/paper_cases/

Empty per-category skeletons for the expanded paper suite (target ~100 cases across 10 categories).
Same YAML schema as `tests/cases.yaml`. Kept separate so `tests/cases.yaml` and the existing pytest suite are untouched.
Pytest does not collect `.yaml` files, so these have no effect on `pytest` until you wire them in.

Every answer key must cite a source document. No real resident PII.
