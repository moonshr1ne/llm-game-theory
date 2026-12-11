# Exploratory comparison of chat products

This section describes a prospective comparison with fresh conversations. The collector supports Gemini, GigaChat, ChatGPT and Alice AI. It uses two held-out scenarios from the local evaluation, one per game, crossing both framings and payoff scales. It prepares eight separate prompts per product.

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

The completed comparison used [chat-batch-prompt.txt](chat-batch-prompt.txt) as one message in each of three browser services: Gemini, GigaChat and Alice AI. The 24 case-level decisions came from three messages, so answers within a batch can influence one another. See the [reported results](report.md#one-batch-chat-comparison) for the service modes and the [scored decisions](chat-product-results.json) for the case-level data.
