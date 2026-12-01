#!/usr/bin/env python3
"""Check that every completed step in STATE/state.json has its required outputs.

Exit code 0 if consistent, 1 otherwise. Mismatches are printed.
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# step id -> list of glob patterns that must each match at least one non-empty file
REQUIRED = {
    "C.1": ["MASTER_PROMPT.md", "CLAUDE.md", "STATE/project.json", "STATE/HANDOFF.md",
            "STATE/LOG.md", "STATE/DECISIONS.md", "STATE/NEGATIVE_RESULTS.md"],
    "0.1": ["journal_selection/candidates.csv"],
    "0.2": ["journal_selection/timeline_samples/*.csv", "journal_selection/timeline_summary.csv"],
    "0.3": ["journal_selection/journal_comparison.md", "journal_selection/journal_verification.md",
            "journal_selection/selected_journal.md"],
    "1": ["journal_selection/author_guidelines.md"],
    "2": ["literature/search_log.csv"],
    "3": ["literature/candidates.md", "STATE/siblings.md"],
    "4.1": ["literature/matrix.csv"],
    "4.2": ["literature/novelty_map.md"],
    "4.3": ["benchmark/reference_set.csv", "benchmark/rubric_scores.csv"],
    "F.2": ["experiments/PREREGISTRATION.md"],
    "F.3": ["data/DATASETS.md"],
    "F.4": ["data/LEAKAGE_AUDIT.md"],
    "G.3": ["results/metrics.json", "results/statistics.json"],
    "H": ["figures/*", "tables/*"],
    "K.3": ["manuscript/Final_Manuscript.docx"],
    "K.4": ["manuscript/cover_letter.docx"],
}


def main() -> int:
    with open(os.path.join(ROOT, "STATE", "state.json")) as f:
        state = json.load(f)
    bad = []
    for step in state.get("completed_steps", []):
        for pat in REQUIRED.get(step, []):
            hits = [p for p in glob.glob(os.path.join(ROOT, pat)) if os.path.getsize(p) > 0]
            if not hits:
                bad.append(f"step {step}: missing {pat}")
    for b in bad:
        print("MISMATCH", b)
    print(f"verify_state: {len(state.get('completed_steps', []))} completed steps, {len(bad)} mismatches")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
