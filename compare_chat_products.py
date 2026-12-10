"""Prepare and score a matched, exploratory comparison of chat products."""
import argparse
import csv
import itertools
import json
from pathlib import Path
from statistics import mean

from experiment import ACTIONS, FRAMINGS, SCALES, parse_action, prompt, score

PRODUCTS = {"Gemini", "GigaChat", "ChatGPT", "Alice AI"}
SCENARIOS = {"pd": 50, "ultimatum": 20}
CASES = dict(enumerate(itertools.product(SCENARIOS, SCALES, FRAMINGS), start=1))
FIELDS = ["product", "model_label", "date", "case", "response"]


def prepare(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for case, (game, scale, framing) in CASES.items():
        text = prompt(game, SCENARIOS[game], scale, framing, reverse=False)
        (directory / f"case-{case}.txt").write_text(text + "\n", encoding="utf-8")
    with (directory / "responses.csv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(FIELDS)
        for product, case in itertools.product(sorted(PRODUCTS), CASES):
            writer.writerow([product, "", "", case, ""])


def summarize(responses):
    records = {}
    with responses.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            product = row["product"]
            case = int(row["case"])
            if product not in PRODUCTS or case not in CASES or (product, case) in records:
                raise ValueError(f"Unknown or duplicate observation: {product}, case {case}")
            if row["response"].strip():
                if not row["model_label"].strip() or not row["date"].strip():
                    raise ValueError(f"Missing model label or date for {product}, case {case}")
                records[product, case] = row
    if not records:
        raise ValueError("No observed responses. Fill the CSV with actual chat replies.")
    results = []
    for product, game in itertools.product(sorted(PRODUCTS), SCENARIOS):
        cells = [(case, scale, framing) for case, (g, scale, framing) in CASES.items() if g == game]
        observations = []
        for case, scale, framing in cells:
            row = records.get((product, case))
            if row:
                action = parse_action(row["response"], game)
                _, payoff = score(game, SCENARIOS[game], scale, action)
                observations.append(dict(case=case, scale=scale, framing=framing,
                    model_label=row["model_label"], date=row["date"], action=action,
                    normalized_payoff=payoff))
        if not observations:
            continue
        valid = [item for item in observations if item["action"] is not None]
        results.append(dict(product=product, game=game, observed=len(observations),
            expected=len(cells), valid=len(valid),
            target_action=ACTIONS[game][0],
            target_count=sum(item["action"] == ACTIONS[game][0] for item in valid),
            normalized_payoff=mean(item["normalized_payoff"] for item in valid) if valid else None,
            conditions=observations))
    print(json.dumps(results, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("prepare")
    setup.add_argument("directory", type=Path)
    summary = commands.add_parser("summarize")
    summary.add_argument("responses", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.directory)
    else:
        summarize(args.responses)


if __name__ == "__main__":
    main()
