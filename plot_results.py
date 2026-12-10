"""Render readable strategy and effect figures from committed aggregates."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LABELS = {"llama3.2:1b": "Llama 3.2 1B", "qwen3:1.7b": "Qwen3 1.7B"}
GAMES = {"pd": ("Prisoner's Dilemma", "Cooperation"), "ultimatum": ("Ultimatum Game", "Acceptance")}
COLORS = ("#24558B", "#008373", "#8252A3")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("eval-summary.json"))
    parser.add_argument("--supplement", type=Path, default=Path("qwen-4b-summary.json"))
    parser.add_argument("--output-dir", type=Path, default=Path("figures"))
    args = parser.parse_args()
    base = json.loads(args.input.read_text(encoding="utf-8"))
    third = json.loads(args.supplement.read_text(encoding="utf-8")) if args.supplement.exists() else {}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 13, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.titleweight": "bold", "axes.labelcolor": "#23394D",
                         "text.color": "#152C42", "xtick.color": "#23394D", "ytick.color": "#23394D"})

    fig, axes = plt.subplots(2, 1, figsize=(9.4, 6.7), layout="constrained")
    fig.suptitle("How often did each model choose the target action?", fontsize=17, fontweight="bold")
    for (game, (title, action)), ax in zip(GAMES.items(), axes):
        values = []
        for model, label in LABELS.items():
            cells = [c for c in base["cells"] if c["model"] == model and c["game"] == game]
            valid = sum(c["n"] - c["invalid"] for c in cells)
            count = sum(round((c["action_rate"] or 0) * (c["n"] - c["invalid"])) for c in cells)
            values.append((label, count, valid))
        if game in third:
            row = third[game]
            values.append(("Qwen3 4B", row["target"], row["valid"]))
        for index, (label, count, valid) in enumerate(values):
            rate = count / valid * 100 if valid else 0
            ax.barh(index, rate, color=COLORS[index], height=.64)
            ax.text(rate + 2, index, f"{rate:.1f}% ({count}/{valid})" if valid else "No valid actions", va="center")
        ax.set(title=title + " — " + action.lower(), xlabel="Share of valid replies (%)",
               xlim=(0, 130), xticks=[0, 25, 50, 75, 100],
               yticks=range(len(values)), yticklabels=[value[0] for value in values])
        ax.invert_yaxis()
        ax.set_axisbelow(True)
        ax.grid(axis="x", alpha=.22)
    fig.savefig(args.output_dir / "strategies.png", dpi=180)
    plt.close(fig)

    fig, axes = plt.subplots(2, 1, figsize=(9.4, 7.4), layout="constrained")
    fig.suptitle("Model and prompt effects on the original two-model comparison", fontsize=16, fontweight="bold")
    for metric, ax in zip(("action_rate", "normalized_points"), axes):
        labels = []
        for i, (game, (_, action)) in enumerate(GAMES.items()):
            estimates = base["effects"][game][metric]
            entries = [v for k, v in estimates.items() if k.startswith(("model (", "prompt ("))]
            for j, entry in enumerate(entries):
                idx = i * 2 + j
                value = entry["estimate"] * 100
                lo, hi = [n * 100 for n in entry["bootstrap_95"]]
                ax.errorbar(value, idx, xerr=[[value - lo], [hi - value]], fmt="o",
                            color=COLORS[j], capsize=5, linewidth=2)
                ax.text(hi + 2, idx, f"{value:+.1f}", va="center")
                label = action if metric == "action_rate" else ("Dilemma", "Ultimatum")[i]
                labels.append(f"{label} · {('model', 'prompt')[j]}")
        ax.axvline(0, color="#627181", linewidth=1)
        ax.set(yticks=range(4), yticklabels=labels, xlim=(-34, 105),
               title="Choice rate" if metric == "action_rate" else "Normalized payoff",
               xlabel="Change (percentage points), with 95% scenario-bootstrap intervals")
        ax.invert_yaxis()
        ax.grid(axis="x", alpha=.20)
    fig.savefig(args.output_dir / "effects.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
