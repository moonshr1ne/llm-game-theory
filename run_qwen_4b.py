import argparse
from pathlib import Path
from types import SimpleNamespace
import experiment

MODEL = {"qwen3:4b": "359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7"}


def main():
    parser = argparse.ArgumentParser(description="Run the same held-out grid on Qwen3 4B.")
    parser.add_argument("--output", type=Path, default=Path("runs/qwen3-4b.jsonl"))
    args = parser.parse_args()
    experiment.MODELS = MODEL
    experiment.check_split()
    experiment.run(SimpleNamespace(
        split="eval", repeats=5, url="http://127.0.0.1:11434", output=args.output
    ))


if __name__ == "__main__":
    main()
