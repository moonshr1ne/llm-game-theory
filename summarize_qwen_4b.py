"""Validate and summarize the third checkpoint on the original evaluation grid."""
import argparse
import json
from pathlib import Path
from statistics import mean

import experiment
from run_qwen_4b import MODEL


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("runs/qwen3-4b.jsonl"))
    parser.add_argument("--output", type=Path, default=Path("qwen-4b-summary.json"))
    args = parser.parse_args()
    experiment.MODELS = MODEL
    rows = [json.loads(line) for line in args.input.read_text(encoding="utf-8").splitlines()]
    fields = ("model", "game", "scenario", "repetition", "scale", "framing", "seed", "reverse")
    expected = {tuple(trial[f] for f in fields) for trial in experiment.trials("eval", 5)}
    if len(rows) != len(expected) or {tuple(row[f] for f in fields) for row in rows} != expected:
        raise ValueError("Incomplete or unexpected trial grid")
    if any(row["split"] != "eval" or row["digest"] != MODEL[row["model"]] for row in rows):
        raise ValueError("Unexpected split or model digest")
    summary = {}
    for game, actions in experiment.ACTIONS.items():
        subset = [row for row in rows if row["game"] == game]
        valid = [row for row in subset if row["action"] is not None]
        summary[game] = dict(n=len(subset), valid=len(valid),
            target=sum(row["action"] == actions[0] for row in valid),
            length_limited=sum(row["done_reason"] == "length" for row in subset),
            normalized_payoff=mean(row["normalized"] for row in valid) if valid else None)
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
