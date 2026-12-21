# Context budget checker

A document assistant needs both the standard return policy and a sale exception to answer the sample question. Check which passages reach the model when retrieval results compete for a limited input budget.

From this folder run:

```sh
python3 budget.py example.json
python3 budget.py example.json --tokens 125
python3 -m unittest -v
```

The checker walks passages in retrieval order, including each whole passage that fits. At 100 tokens the general FAQ takes space needed by the sale exception. Only one of two evidence passages survives. At 125 tokens both survive. Try moving the exception ahead of the FAQ: both required passages then fit in 85 tokens.

The synthetic example uses supplied passage sizes. For a real prompt, measure them with the serving model's tokenizer and reserve room for instructions, formatting and the response. Evidence coverage measures availability; a model may still answer incorrectly.
