#!/usr/bin/env python3
"""Lokalny pre-filter i scorer ofert pracy na podstawie search-criteria.yaml."""

import argparse
import re
import sys
from pathlib import Path

import yaml

JOB_SEARCH_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CRITERIA = JOB_SEARCH_DIR / "profile" / "search-criteria.yaml"
DEFAULT_MASTER_CV = JOB_SEARCH_DIR / "profile" / "master-cv.md"


def contains_term(text: str, term: str) -> bool:
    escaped = re.escape(term.lower())
    pattern = rf"(?<![a-z0-9]){escaped}(?![a-z0-9])"
    return re.search(pattern, text) is not None


def score_posting(text: str, criteria: dict, cv_text: str = "") -> dict:
    low = text.lower()
    must_have = [k for k in criteria.get("must_have_keywords", []) if contains_term(low, k)]
    must_missing = [k for k in criteria.get("must_have_keywords", []) if not contains_term(low, k)]
    cloud = [k for k in criteria.get("cloud_preferred", []) if contains_term(low, k)]
    bonus = [k for k in criteria.get("bonus_keywords", []) if contains_term(low, k)]
    excluded = [k for k in criteria.get("exclude_keywords", []) if contains_term(low, k)]

    # Weighted heuristic score (0..10)
    mh_total = max(len(criteria.get("must_have_keywords", [])), 1)
    mh_ratio = len(must_have) / mh_total
    cloud_pts = min(len(cloud), 3) * 1.0  # up to 3.0
    bonus_pts = min(len(bonus), 6) * 0.4  # up to 2.4
    base = mh_ratio * 5.0 + cloud_pts + bonus_pts - (len(excluded) * 3.0)
    score = max(0.0, min(10.0, round(base, 1)))

    if excluded and score < 5.0:
        recommendation = "Pomiń"
    elif score >= 6.5 and len(must_have) >= 3:
        recommendation = "Tier 1 (Docelowa)"
    elif score >= 4.0 and len(must_have) >= 2:
        recommendation = "Tier 2 (Rozgrzewka)"
    else:
        recommendation = "Pomiń / Sprawdź ręcznie"

    cv_low = cv_text.lower()
    cv_gaps = []
    if cv_low:
        for kw in must_have + cloud + bonus:
            if not contains_term(cv_low, kw):
                cv_gaps.append(kw)

    return {
        "score": score,
        "recommendation": recommendation,
        "must_have": must_have,
        "must_missing": must_missing,
        "cloud": cloud,
        "bonus": bonus,
        "excluded": excluded,
        "cv_gaps": cv_gaps,
    }


def main():
    parser = argparse.ArgumentParser(description="Oceń ofertę pracy względem search-criteria.yaml.")
    parser.add_argument("--file", "-f", required=True, help="Ścieżka do pliku z treścią ogłoszenia (.md/.txt)")
    parser.add_argument("--criteria", default=str(DEFAULT_CRITERIA), help="Ścieżka do search-criteria.yaml")
    parser.add_argument("--cv", default=str(DEFAULT_MASTER_CV), help="Ścieżka do master-cv.md")
    args = parser.parse_args()

    offer_path = Path(args.file)
    if not offer_path.exists():
        print(f"Błąd: plik nie istnieje: {offer_path}", file=sys.stderr)
        sys.exit(1)

    criteria = yaml.safe_load(Path(args.criteria).read_text(encoding="utf-8"))
    offer_text = offer_path.read_text(encoding="utf-8")
    cv_path = Path(args.cv)
    cv_text = cv_path.read_text(encoding="utf-8") if cv_path.exists() else ""

    res = score_posting(offer_text, criteria, cv_text)

    print(f"=== Analiza oferty: {offer_path.name} ===")
    print(f"Ocena heurystyczna: {res['score']} / 10")
    print(f"Rekomendacja:       {res['recommendation']}")
    print(f"Must-have obecne:   {', '.join(res['must_have']) or '—'}")
    print(f"Must-have brak:     {', '.join(res['must_missing']) or '—'}")
    print(f"Chmura (GCP/Azure): {', '.join(res['cloud']) or '—'}")
    print(f"Bonus stack:        {', '.join(res['bonus']) or '—'}")
    if res["excluded"]:
        print(f"Wykluczenia / RF:   {', '.join(res['excluded'])}")
    if res["cv_gaps"]:
        print(f"Braki w master-cv:  {', '.join(res['cv_gaps'])}")


if __name__ == "__main__":
    main()
