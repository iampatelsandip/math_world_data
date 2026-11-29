# Math World Data

Public educational JSON content repository for the **Math World** Flutter application.

This repository is intentionally independent from the private `app/` Flutter source repository and serves versioned, checksum-verified educational JSON files over GitHub Raw URLs:

```text
https://raw.githubusercontent.com/<USERNAME>/math-world-data/main/
```

## Directory Structure

- `manifest.json` — Master content index containing schema/content versions, compatibility bounds, supported languages, categories, relative file paths, and SHA-256 checksums.
- `schemas/` — JSON Schema definitions (`manifest.schema.json`, `lesson_pack.schema.json`, `quiz_pack.schema.json`, `game_pack.schema.json`, `formula_pack.schema.json`, `language_pack.schema.json`).
- `kids/` — Learning worlds (`counting`, `addition`, `subtraction`, `multiplication`, `division`, `fractions`, `shapes`) and Kids game banks (`games/`).
- `students/` — Structured high-school curriculum (`arithmetic`, `algebra`, `geometry`, `trigonometry`, `statistics`, `probability`) and assessments (`quizzes/`).
- `adults/` — University & professional topics (`calculus`, `linear_algebra`, `differential_equations`, `probability`, `statistics`, `advanced_math`).
- `games/` — Cross-age mental math, number puzzles, and brain training banks.
- `formulas/` — Categorized mathematical formula packs (`arithmetic`, `algebra`, `geometry`, `trigonometry`, `calculus`).
- `aptitude/` — Reasoning and competitive quantitative exam banks.
- `languages/` — Localized content packs (`en`, `hi`, `gu`).

## Validating Content & Updating Checksums

Run the verification script before committing or pushing content updates:

```bash
python tools/validate_and_build_manifest.py --check
```

To regenerate `manifest.json` SHA-256 checksums after editing content files:

```bash
python tools/validate_and_build_manifest.py --write-manifest
```

## Security & Public Repository Rules

- Never store API keys, signing credentials, or personal user data in this repository.
- Every MCQ item must have unique options, a valid `correctIndex`, exact match between `options[correctIndex]` and `correctAnswer`, and a pedagogical explanation.
