# Four AI Systems Verification Lab

A **learning scaffold** based on the supplied assignment screenshots. It is not the original course implementation and does **not** claim to meet the course's 30 + 30 + 35 + 33 test counts. Replace example logic with the supplied course files when available.

## Requirements
Python 3.13 recommended; `pip install -r requirements.txt`.

## Run
```bash
python -m pytest -v
python -m claims_intake.run --all
python -m retail_context.run --all
python -m ecommerce_team_config
python -m shift_monitor.warm
python -m shift_monitor run-shift --shift C --since 2026-04-01T00:00:00Z --recorded-response fixtures/recorded_responses/shift_C_2026-04-30.json
```

Output is written to `runs/` and `data/`. These are local demonstration artifacts, not actual assignment evidence. Copy real terminal logs and artifacts to `evidence/system1` through `evidence/system4` after running the genuine course implementation.

## Submission caution
The screenshots reference original course modules, fixtures, tests and `reflection-brief-template.md` that were not supplied. This repository contains independent examples with matching CLI entry points, not substitutes for the originals. Never claim the screenshot's pass counts or expected outcomes unless independently verified.

## Upload to GitHub
Extract ZIP; copy contents into your `network-automation-lab` repository; commit and push using your authenticated GitHub workflow. No credentials are needed in this package.
