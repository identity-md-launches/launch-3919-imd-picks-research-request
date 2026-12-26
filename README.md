# IMD PICKS statistics handoff

Stage 1 research for the 14 supplied UFC, NHL, NFL and NBA fixtures, before price-based review.

- [Report](specialist-stats.md): evidence, statuses, uncertainty, two scenario probabilities and distinct candidates for each event.
- [Inputs](research/inputs.json): selected factual data and provenance URLs; no prices or credentials.
- [Calculations](research/model.py) and [outputs](research/probabilities.json): reproducible sensitivity estimates, not calibrated predictions.

Run offline with Python 3: `python3 research/model.py`. It prints JSON without network access or third-party packages. To compare with the saved output: `python3 research/model.py > /tmp/imd-probabilities.json` and compare the two JSON files. Run integrity/math checks with `python3 research/check.py` from any directory. No build step or installed dependencies.

All deliverables live outside `artifacts/`, following the assignment's final output instruction. No betting verdict, verified executable odds, independent reviewer or multi-agent participation is claimed. Acquisition cutoff: 2026-12-26T18:55:19Z; exact source times and unresolved conflicts appear in the report. Recheck official availability and settlement before any subsequent price review.
