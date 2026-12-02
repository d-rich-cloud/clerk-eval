# paper/

Working folder for the research paper built on clerk-eval:
*Can a Small Township Safely Use AI? Evaluating Locally Run Open-Weight Models on Municipal Clerk Tasks Against the NIST AI RMF* (working title).

| File | What it is |
|---|---|
| `outline.md` | Section-by-section outline (Part 2 of the paper plan) with a `Notes:` slot under each section. |
| `question.md` | One-page research question template. |
| `notes.md` | Related-work notes: a 5-line block per source, pre-seeded with sources A–H. |
| `rubric.md` | Pass / fail / critical-fail rubric template, one table per test category. |

Per-category test case skeletons for the expanded suite live in [`../tests/paper_cases/`](../tests/paper_cases/). They use the same YAML schema as `tests/cases.yaml` but are kept separate so the existing suite (`tests/cases.yaml`, 30 cases, and the 26 pytest tests) is unchanged.

## The rule: AI is the tutor, not the typist

Everything in this folder is scaffolding: headings, blank prompts and empty tables. The questions, notes, test cases, answer keys, code and prose are written by the author. AI may explain, critique or quiz; it does not write the content.

Other ground rules from the plan:
- Every number traces to the results CSV. Every statute answer traces to the statute text.
- No resident PII in any test. Use made-up residents.
- Ask the township before naming it.
- Commit weekly.
