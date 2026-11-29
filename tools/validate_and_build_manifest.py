#!/usr/bin/env python3
"""Validate Math World educational JSON files and build/check manifest.json."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
TIMESTAMP = "2026-11-29T09:20:00Z"

CATEGORIES = [
    {
        "id": "counting",
        "ageGroup": "kids",
        "title": "Number Kingdom",
        "description": "Counting, number comparison, sorting, and patterns",
        "order": 1,
    },
    {
        "id": "addition",
        "ageGroup": "kids",
        "title": "Addition Island",
        "description": "Making 10, mental sums, and two-digit addition",
        "order": 2,
    },
    {
        "id": "subtraction",
        "ageGroup": "kids",
        "title": "Subtraction Forest",
        "description": "Subtraction strategies, place value, time, and money",
        "order": 3,
    },
    {
        "id": "multiplication",
        "ageGroup": "kids",
        "title": "Multiplication Mountain",
        "description": "Equal groups, arrays, and times tables",
        "order": 4,
    },
    {
        "id": "division",
        "ageGroup": "kids",
        "title": "Division Village",
        "description": "Equal sharing, inverse facts, and remainders",
        "order": 5,
    },
    {
        "id": "fractions",
        "ageGroup": "kids",
        "title": "Fraction Land",
        "description": "Fractions, decimals, percentages, and ratios",
        "order": 6,
    },
    {
        "id": "shapes",
        "ageGroup": "kids",
        "title": "Shape City",
        "description": "2D shapes, area, perimeter, and early algebra",
        "order": 7,
    },
    {
        "id": "games",
        "ageGroup": "kids",
        "title": "Puzzle Planet & Games",
        "description": "12 interactive math games for Kids",
        "order": 8,
    },
    {
        "id": "arithmetic",
        "ageGroup": "students",
        "title": "Arithmetic & Number Systems",
        "description": "Number systems, fractions, decimals, percentages, ratios",
        "order": 1,
    },
    {
        "id": "algebra",
        "ageGroup": "students",
        "title": "Algebra & Equations",
        "description": "Expressions, linear equations, and quadratic equations",
        "order": 2,
    },
    {
        "id": "geometry",
        "ageGroup": "students",
        "title": "Geometry & Coordinate Plane",
        "description": "Triangles, mensuration, distance, midpoint, and slope",
        "order": 3,
    },
    {
        "id": "trigonometry",
        "ageGroup": "students",
        "title": "Trigonometry",
        "description": "Trig ratios, standard angles, and identities",
        "order": 4,
    },
    {
        "id": "statistics",
        "ageGroup": "students",
        "title": "Statistics",
        "description": "Mean, median, mode, range, and grouped data",
        "order": 5,
    },
    {
        "id": "probability",
        "ageGroup": "students",
        "title": "Probability & Reasoning",
        "description": "Sample spaces, complements, and deductive logic",
        "order": 6,
    },
    {
        "id": "quizzes",
        "ageGroup": "students",
        "title": "Student Assessments",
        "description": "MCQ quizzes, timed tests, mock exams, and daily challenges",
        "order": 7,
    },
    {
        "id": "calculus",
        "ageGroup": "adults",
        "title": "Calculus",
        "description": "Differential and integral calculus",
        "order": 1,
    },
    {
        "id": "linear_algebra",
        "ageGroup": "adults",
        "title": "Linear Algebra & Matrices",
        "description": "Matrices, determinants, dot products, and traces",
        "order": 2,
    },
    {
        "id": "differential_equations",
        "ageGroup": "adults",
        "title": "Differential Equations",
        "description": "First-order IVPs and second-order linear ODEs",
        "order": 3,
    },
    {
        "id": "probability",
        "ageGroup": "adults",
        "title": "Probability Theory",
        "description": "Conditional probability, Bayes, and distributions",
        "order": 4,
    },
    {
        "id": "statistics",
        "ageGroup": "adults",
        "title": "Applied Statistics",
        "description": "Variance, standard deviation, and z-scores",
        "order": 5,
    },
    {
        "id": "advanced_math",
        "ageGroup": "adults",
        "title": "Discrete Math, Logic, Number Theory & Aptitude",
        "description": "Combinatorics, sets, modular arithmetic, and quantitative aptitude",
        "order": 6,
    },
]

CONTENT_ENTRIES = [
    ("kids_number_kingdom", "kids", "counting", "lesson_pack", "Number Kingdom: Counting & Patterns", "kids/counting/number_kingdom.json"),
    ("kids_addition_island", "kids", "addition", "lesson_pack", "Addition Island: Joining & Number Bonds", "kids/addition/addition_island.json"),
    ("kids_subtraction_forest", "kids", "subtraction", "lesson_pack", "Subtraction Forest: Take Away, Time & Money", "kids/subtraction/subtraction_forest.json"),
    ("kids_multiplication_mountain", "kids", "multiplication", "lesson_pack", "Multiplication Mountain: Equal Groups & Tables", "kids/multiplication/multiplication_mountain.json"),
    ("kids_division_village", "kids", "division", "lesson_pack", "Division Village: Equal Sharing & Inverse Facts", "kids/division/division_village.json"),
    ("kids_fraction_land", "kids", "fractions", "lesson_pack", "Fraction Land: Parts, Decimals, Percents & Ratios", "kids/fractions/fraction_land.json"),
    ("kids_shape_city", "kids", "shapes", "lesson_pack", "Shape City: Shapes, Area, Perimeter & Early Algebra", "kids/shapes/shape_city.json"),
    ("kids_games_bank", "kids", "games", "game_pack", "Kids Games & Puzzle Planet Bank", "kids/games/kids_games_bank.json"),
    ("students_arithmetic", "students", "arithmetic", "lesson_pack", "Arithmetic, Number Systems, Fractions, Percentages & Ratios", "students/arithmetic/arithmetic_number_systems.json"),
    ("students_algebra", "students", "algebra", "lesson_pack", "Algebra, Linear Equations & Quadratic Equations", "students/algebra/algebra_equations.json"),
    ("students_geometry", "students", "geometry", "lesson_pack", "Geometry, Mensuration & Coordinate Geometry", "students/geometry/geometry_mensuration.json"),
    ("students_trigonometry", "students", "trigonometry", "lesson_pack", "Trigonometry Foundations", "students/trigonometry/trigonometry_foundations.json"),
    ("students_statistics", "students", "statistics", "lesson_pack", "Statistics: Central Tendency & Dispersion", "students/statistics/statistics_core.json"),
    ("students_probability", "students", "probability", "lesson_pack", "Probability & Logical Reasoning", "students/probability/probability_logical_reasoning.json"),
    ("students_quizzes", "students", "quizzes", "quiz_pack", "Student Quizzes, Timed Tests & Mock Examinations", "students/quizzes/students_quizzes_bank.json"),
    ("adults_calculus", "adults", "calculus", "lesson_pack", "Calculus: Differential & Integral Calculus", "adults/calculus/calculus_diff_int.json"),
    ("adults_linear_algebra", "adults", "linear_algebra", "lesson_pack", "Linear Algebra & Matrices", "adults/linear_algebra/linear_algebra_matrices.json"),
    ("adults_differential_equations", "adults", "differential_equations", "lesson_pack", "Ordinary Differential Equations", "adults/differential_equations/differential_equations.json"),
    ("adults_probability", "adults", "probability", "lesson_pack", "Probability Theory & Bayes' Theorem", "adults/probability/probability_distributions.json"),
    ("adults_statistics", "adults", "statistics", "lesson_pack", "Applied Statistics & Inference", "adults/statistics/statistical_inference.json"),
    ("adults_advanced_math", "adults", "advanced_math", "lesson_pack", "Discrete Math, Logic, Number Theory, Set Theory & Aptitude", "adults/advanced_math/advanced_foundations.json"),
    ("games_mental_math", "students", "mental_math", "game_pack", "Mental Math Speed Drills", "games/mental_math/mental_math_drills.json"),
    ("games_number_puzzles", "students", "number_puzzles", "game_pack", "Number Puzzles & Sequences", "games/number_puzzles/number_puzzles_bank.json"),
    ("games_brain_training", "adults", "brain_training", "game_pack", "Quantitative Brain Training", "games/brain_training/brain_training_bank.json"),
    ("formulas_arithmetic", "adults", "formulas_arithmetic", "formula_pack", "Arithmetic & Financial Formulas", "formulas/arithmetic/arithmetic_formulas.json"),
    ("formulas_algebra", "adults", "formulas_algebra", "formula_pack", "Algebraic Identities & Equations", "formulas/algebra/algebra_formulas.json"),
    ("formulas_geometry", "adults", "formulas_geometry", "formula_pack", "Geometry & Mensuration Formulas", "formulas/geometry/geometry_formulas.json"),
    ("formulas_trigonometry", "adults", "formulas_trigonometry", "formula_pack", "Trigonometric Identities", "formulas/trigonometry/trigonometry_formulas.json"),
    ("formulas_calculus", "adults", "formulas_calculus", "formula_pack", "Differential & Integral Calculus Formulas", "formulas/calculus/calculus_formulas.json"),
    ("aptitude_reasoning", "adults", "aptitude_reasoning", "aptitude_pack", "Logical & Analytical Reasoning", "aptitude/reasoning/logical_reasoning.json"),
    ("aptitude_competitive_exams", "adults", "aptitude_competitive", "aptitude_pack", "Competitive Quantitative Aptitude", "aptitude/competitive_exams/competitive_quant.json"),
    ("lang_en", "all", "languages", "language_pack", "English Language Pack", "languages/en/en.json"),
    ("lang_hi", "all", "languages", "language_pack", "Hindi Language Pack", "languages/hi/hi.json"),
    ("lang_gu", "all", "languages", "language_pack", "Gujarati Language Pack", "languages/gu/gu.json"),
]


def sha256_lf(path: Path) -> str:
    raw = path.read_text(encoding="utf-8")
    normalized = raw.replace("\r\n", "\n")
    if normalized != raw:
        path.write_text(normalized, encoding="utf-8", newline="\n")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def validate_question(q: dict[str, Any], ctx: str, seen_ids: set[str]) -> None:
    qid = q.get("id")
    if not isinstance(qid, str) or not qid.strip():
        raise ValueError(f"{ctx}: question missing non-empty id")
    if qid in seen_ids:
        raise ValueError(f"{ctx}: duplicate question id {qid}")
    seen_ids.add(qid)

    for req in ("prompt", "correctAnswer", "explanation"):
        val = q.get(req)
        if not isinstance(val, str) or not val.strip():
            raise ValueError(f"{ctx} ({qid}): missing non-empty '{req}'")

    if q.get("type", "mcq") == "mcq":
        options = q.get("options")
        idx = q.get("correctIndex")
        if not isinstance(options, list) or len(options) < 2:
            raise ValueError(f"{ctx} ({qid}): MCQ options must have >= 2 items")
        if len(set(options)) != len(options):
            raise ValueError(f"{ctx} ({qid}): duplicate MCQ options: {options}")
        if not isinstance(idx, int) or idx < 0 or idx >= len(options):
            raise ValueError(f"{ctx} ({qid}): invalid correctIndex {idx}")
        if options[idx] != q["correctAnswer"]:
            raise ValueError(
                f"{ctx} ({qid}): options[{idx}]={options[idx]!r} != correctAnswer={q['correctAnswer']!r}"
            )


def validate_pack(pack_type: str, data: dict[str, Any], rel_path: str) -> None:
    seen_ids: set[str] = set()
    if pack_type == "lesson_pack":
        lessons = data.get("lessons")
        if not isinstance(lessons, list) or not lessons:
            raise ValueError(f"{rel_path}: lessons must be a non-empty list")
        for lesson in lessons:
            sections = lesson.get("sections")
            questions = lesson.get("practiceQuestions")
            if not isinstance(sections, list) or not sections:
                raise ValueError(f"{rel_path}: lesson {lesson.get('id')} has no sections")
            if not isinstance(questions, list) or not questions:
                raise ValueError(f"{rel_path}: lesson {lesson.get('id')} has no questions")
            for q in questions:
                validate_question(q, f"{rel_path}:{lesson.get('id')}", seen_ids)
    elif pack_type in ("quiz_pack", "aptitude_pack"):
        quizzes = data.get("quizzes")
        if not isinstance(quizzes, list) or not quizzes:
            raise ValueError(f"{rel_path}: quizzes must be a non-empty list")
        for quiz in quizzes:
            questions = quiz.get("questions")
            if not isinstance(questions, list) or not questions:
                raise ValueError(f"{rel_path}: quiz {quiz.get('id')} has no questions")
            for q in questions:
                validate_question(q, f"{rel_path}:{quiz.get('id')}", seen_ids)
    elif pack_type == "game_pack":
        games = data.get("games")
        if not isinstance(games, list) or not games:
            raise ValueError(f"{rel_path}: games must be a non-empty list")
        for game in games:
            levels = game.get("levels")
            if not isinstance(levels, list) or not levels:
                raise ValueError(f"{rel_path}: game {game.get('gameId')} has no levels")
            for level in levels:
                questions = level.get("questions")
                if not isinstance(questions, list) or not questions:
                    raise ValueError(f"{rel_path}: game {game.get('gameId')} level has no questions")
                for q in questions:
                    validate_question(q, f"{rel_path}:{game.get('gameId')}", seen_ids)
    elif pack_type == "formula_pack":
        formulas = data.get("formulas")
        if not isinstance(formulas, list) or not formulas:
            raise ValueError(f"{rel_path}: formulas must be a non-empty list")
    elif pack_type == "language_pack":
        translations = data.get("translations")
        if not isinstance(translations, dict) or not translations:
            raise ValueError(f"{rel_path}: translations must be a non-empty object")


def build_manifest_dict() -> dict[str, Any]:
    items = []
    for entry_id, age_group, category, pack_type, title, rel_path in CONTENT_ENTRIES:
        full_path = ROOT / rel_path
        if not full_path.is_file():
            raise FileNotFoundError(f"Missing content file: {rel_path}")
        digest = sha256_lf(full_path)
        data = json.loads(full_path.read_text(encoding="utf-8"))
        validate_pack(pack_type, data, rel_path)
        items.append(
            {
                "id": entry_id,
                "ageGroup": age_group,
                "category": category,
                "type": pack_type,
                "title": title,
                "path": rel_path,
                "version": data.get("version", "1.0.0"),
                "sha256": digest,
                "minAppVersion": "1.0.0",
                "lastUpdatedUtc": TIMESTAMP,
            }
        )

    return {
        "contentVersion": "1.0.0",
        "schemaVersion": "1.0.0",
        "lastUpdatedUtc": TIMESTAMP,
        "compatibility": {
            "minAppVersion": "1.0.0",
            "maxAppVersion": "2.0.0",
        },
        "supportedLanguages": ["en", "hi", "gu"],
        "ageGroups": ["kids", "students", "adults"],
        "categories": CATEGORIES,
        "items": items,
    }


def check_manifest() -> int:
    manifest_path = ROOT / "manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError("manifest.json does not exist")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    items = manifest.get("items", [])
    if len(items) != len(CONTENT_ENTRIES):
        raise ValueError(f"Expected {len(CONTENT_ENTRIES)} manifest items, found {len(items)}")
    for item in items:
        rel_path = item["path"]
        full_path = ROOT / rel_path
        data = json.loads(full_path.read_text(encoding="utf-8"))
        validate_pack(item["type"], data, rel_path)
        actual_sha = sha256_lf(full_path)
        if actual_sha != item["sha256"]:
            raise ValueError(f"SHA-256 mismatch for {rel_path}: {actual_sha} != {item['sha256']}")

    for schema_file in (ROOT / "schemas").glob("*.json"):
        json.loads(schema_file.read_text(encoding="utf-8"))

    print(f"Validated {len(items)} content packs, 6 JSON schemas, and all SHA-256 checksums successfully.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-manifest", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    if args.write_manifest:
        manifest = build_manifest_dict()
        manifest_path = ROOT / "manifest.json"
        manifest_path.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        print(f"Wrote {manifest_path} with {len(manifest['items'])} verified entries.")

    if args.check or not args.write_manifest:
        return check_manifest()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
