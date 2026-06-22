#!/usr/bin/env python3
"""
Reference scorer for the AI-Native Cost Architecture Self-Assessment.

This script is intentionally simple and is provided for validation and prototyping.
It does not collect or transmit data.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def calculate_scores(responses):
    dimensions = load_json(ROOT / "assessment" / "dimensions.json")["dimensions"]
    raw = sum(int(responses.get(d["id"], 0)) for d in dimensions)
    weighted = sum((int(responses.get(d["id"], 0)) / 3) * float(d["weight"]) for d in dimensions) * 100
    return raw, round(weighted, 2)

def tier_for_score(weighted):
    tiers = load_json(ROOT / "assessment" / "scoring-rules.json")["tiers"]
    for tier in tiers:
        if tier["min_inclusive"] <= weighted <= tier["max_inclusive"]:
            return tier["label"]
    return "Unknown"

if __name__ == "__main__":
    example = load_json(ROOT / "examples" / "example-startup-assessment.json")
    raw, weighted = calculate_scores(example["responses"])
    print(json.dumps({
        "raw_score": raw,
        "weighted_score": weighted,
        "tier": tier_for_score(weighted)
    }, indent=2))
