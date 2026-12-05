# results/

Real runs (30 cases x 3 runs each, via Ollama on a local Mac, default settings). Each `results_<model>.md` / `.csv` is the raw run re-scored with the v0.1.2 scorer (`--rescore`). Each `REVIEW_<model>.md` holds the hand-review notes.

These files use the fictional name Example Township. Saved model text was edited only to replace the original township name with that placeholder (and "permit on [township]" with "permit in Example Township"), and to replace one model-invented phone number in the llama3.2 FL-01 response with `(555) 010-0143`. Pass/fail scores were not changed.

- `raw_mistral_2026-11-29T134823Z.json`: **real run**, Mistral 7B (`mistral`). `results_mistral.*`, `REVIEW_mistral.md`.
- `raw_llama3.2_2026-11-29T140357Z.json`: **real run**, Llama 3.2 3B (`llama3.2`), standing in for llama3.1:8b. `results_llama3.2.*`, `REVIEW_llama3.2.md`.
- `raw_mistral-nemo_2026-11-29T140503Z.json`: **real run**, Mistral-Nemo 12B (`mistral-nemo`). `results_mistral-nemo.*`, `REVIEW_mistral-nemo.md`.
- `COMPARISON.md`: 3-model comparison (scorer and hand counts, failure patterns, caveats).
- `raw_mock-dry-run_*.json`, `results_mock-dry-run.*`: **MOCK / SAMPLE ONLY**, made with `--dry-run`. These are canned responses (six deliberately bad) that show the format and say nothing about any model.
