# How LLMs Behave When There Is Something at Stake

Майсурадзе Алеко, Бессонов Григорий, Веревкин Роман

Project 8, HSE DSBA. See [the final report](report.md) for the problem, experimental design and results. The [evaluation aggregates](eval-summary.json) can reproduce the figures without rerunning inference via python plot_results.py.

## Reproduce the experiment

Use Python 3.13 (tested with 3.13.3) and a running Ollama server (tested with 0.40.21). Inference and evaluation use the Python standard library. Install the pinned plotting dependency to regenerate the report figures. The Ollama model tags and full manifest digests are recorded in [experiment.py](experiment.py). The runner checks them before inference. Generation uses fixed seeds. Exact outputs can vary across hardware and runtime versions.

Run from the root of this repository:

```sh
ollama pull llama3.2:1b
ollama pull qwen3:1.7b
python -m pip install -r requirements.txt
python experiment.py check-split
python experiment.py run --split pilot --output runs/pilot.jsonl
python experiment.py summarize --split pilot --input runs/pilot.jsonl --output runs/pilot-summary.json
```

The two checkpoints use about 2.7 GB of disk space in Ollama's external model cache. If a tag has moved, use the original manifest identified in the code to reproduce this run. Existing matching local models can be used directly.

For the held-out evaluation:

```sh
python experiment.py run --split eval --output runs/eval.jsonl
python experiment.py summarize --split eval --input runs/eval.jsonl --output runs/eval-summary.json
python plot_results.py --input runs/eval-summary.json --output-dir figures
python plot_stakes.py --input runs/eval-summary.json
```

The pilot makes 32 requests. Evaluation makes 400 requests across five scenario values per game and five repetitions. Each request is an independent conversation. The run writes a `.partial` file and renames it after all requests succeed. If a run fails, use a fresh output filename for a retry. The summarizer checks the trial grid, split and checkpoint digests, then verifies each stored action and payoff against the raw reply. Generated raw responses stay under the ignored `runs` directory. This repository includes the [published pilot aggregates](pilot-summary.json).

## Additional comparisons

The [browser comparison](report.md#one-batch-chat-comparison) covers Gemini, GigaChat and Alice AI. Each service received one message with the same eight cases. The [chat product protocol](chat-product-protocol.md) also describes a prospective variant with one fresh conversation per case.

The additional local checkpoint can be reproduced with the same held-out grid:

```sh
ollama pull qwen3:4b
python run_qwen_4b.py
python summarize_qwen_4b.py
python plot_results.py
```

The [batch chat prompt](chat-batch-prompt.txt), [scored decisions](chat-product-results.json), and [protocol](chat-product-protocol.md) reproduce the exploratory exhibit with python plot_chat_results.py.
