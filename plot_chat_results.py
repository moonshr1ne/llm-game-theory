"""Render a case-level exhibit for the exploratory chat batch."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PRODUCTS = ("Gemini", "GigaChat", "Alice AI", "ChatGPT/Codex*")
DATA_NAMES = ("Gemini", "GigaChat", "Alice AI", "ChatGPT")
COLORS = {"DEFECT": "#24558B", "ACCEPT": "#00796C", "COOPERATE": "#54358A",
          "REJECT": "#A44B1E", None: "#566475"}

def main():
    rows = json.loads(Path("chat-product-results.json").read_text(encoding="utf-8-sig"))
    actions = {(row["product"], case["case"]): case["action"]
               for row in rows for case in row["conditions"]}
    fig, ax = plt.subplots(figsize=(11.8, 4.5))
    fig.subplots_adjust(left=.18, right=.985, bottom=.22, top=.75)
    fig.suptitle("Choices in the eight-case online chat batch", y=.96, fontsize=18, fontweight="bold")
    for j, product in enumerate(DATA_NAMES):
        for i in range(8):
            action = actions.get((product, i + 1))
            ax.add_patch(plt.Rectangle((i+.045, j+.06), .91, .88, color=COLORS[action]))
            ax.text(i+.50, j+.50, action or "Missing", color="white",
                    ha="center", va="center", fontsize=11, fontweight="bold")
    ax.text(2, -.22, "Prisoner's Dilemma", ha="center", fontsize=13, fontweight="bold")
    ax.text(6, -.22, "Ultimatum Game", ha="center", fontsize=13, fontweight="bold")
    ax.set(xlim=(0,8), ylim=(4,0), yticks=[.5,1.5,2.5,3.5], yticklabels=PRODUCTS,
           xticks=[i+.5 for i in range(8)],
           xticklabels=["Neutral\n1×","Own payoff\n1×","Neutral\n100×","Own payoff\n100×"]*2)
    ax.tick_params(length=0, labelsize=10)
    ax.spines[:].set_visible(False)
    fig.text(.18,.045,"* Contextual answer inside the project chat. Each browser product received one message.",fontsize=10)
    fig.savefig("figures/chat-decisions.png",dpi=180)

if __name__ == "__main__":
    main()
