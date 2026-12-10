# Exploratory comparison of chat products

The hosted experiment uses the free chat interfaces for Gemini, GigaChat, ChatGPT, and Alice AI. It uses two held-out scenarios from the local evaluation, one per game, crossing both framings and payoff scales. There are eight independent prompts per product.

Run the following command and start a fresh chat for each numbered prompt.

```sh
python compare_chat_products.py prepare runs/chat-products
```

Paste the contents of each text file exactly. In responses.csv, record the displayed model label, collection date, and full reply. Enter "undisclosed" if the product exposes no model label. Record the first response and preserve explanations or formatting deviations. Leave an unavailable or blocked request empty. Keep the CSV outside version control under runs/.

```sh
python compare_chat_products.py summarize runs/chat-products/responses.csv
```

The scorer applies the same action parser and payoff functions as the local experiment. It reports observed and planned trials, legal moves, each condition, and normalized payoffs. The products control model routing and sampling. Rates are descriptive over the four conditions per game and should be shown with counts. Compare services on identical observed conditions, using the underlying rows when some requests are missing. The product trial results belong in a separate exhibit from the larger, seed-matched Ollama experiment.

## Observed batch comparison

For the completed exploratory comparison, use [chat-batch-prompt.txt](chat-batch-prompt.txt) as one message in each product. The protocol above describes the prospective fresh-chat variant. The observed one-batch design is smaller and can couple responses across cases. Consult [the report](report.md#one-batch-chat-comparison) for the modes, outcome, and interpretation. The current ChatGPT/Codex answer is contextual and excluded when counting independent browser runs.
