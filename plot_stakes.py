"""Render percentages by model and condition for the two original checkpoints."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from plot_results import COLORS, GAMES, LABELS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("eval-summary.json"))
    parser.add_argument("--output", type=Path, default=Path("figures/stakes.png"))
    args = parser.parse_args()
    cells = json.loads(args.input.read_text(encoding="utf-8"))["cells"]
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.8), layout="constrained", sharex=True, sharey=True)
    fig.suptitle("How action rates change when points are multiplied by 100", fontsize=17, fontweight="bold")
    for row, (game, (title, action)) in enumerate(GAMES.items()):
        for col, (model, label) in enumerate(LABELS.items()):
            ax = axes[row][col]
            for i, (framing, wording) in enumerate((("neutral", "Neutral"), ("self_interest", "Self-interest"))):
                subset = sorted([c for c in cells if c["model"] == model and c["game"] == game
                                 and c["framing"] == framing], key=lambda c: c["scale"])
                rates = [100*c["action_rate"] if c["action_rate"] is not None else float("nan") for c in subset]
                ax.plot((0, 1), rates, marker=("o", "s")[i], linestyle=("-", "--")[i],
                        color=COLORS[i], linewidth=2.2, markersize=(8, 6)[i],
                        markerfacecolor=("white", COLORS[i])[i], label=wording)
            ax.set(title=f"{title} · {label}", xlim=(-.13, 1.13), ylim=(-4, 105),
                   xticks=(0, 1), xticklabels=("1× points", "100× points"), yticks=(0, 25, 50, 75, 100))
            ax.grid(axis="y", alpha=.2)
            ax.spines[["top", "right"]].set_visible(False)
            if col == 0:
                ax.set_ylabel(action + " among valid replies (%)")
    axes[0][0].legend(loc="upper left")
    args.output.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(args.output, dpi=180)


if __name__ == "__main__":
    main()
