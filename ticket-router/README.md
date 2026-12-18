# Support ticket router

Type a customer message to see which support team should receive it. This small text-classification baseline runs offline with Python 3.8+ and the standard library.

From this folder, try:

```sh
python3 router.py "I was charged twice"
python3 router.py "download invoice reset password"
python3 -m unittest -v
```

The first ticket goes to Billing and prints the closest example. The second goes to Human review because it resembles tickets for two teams.

The router removes common words and compares each remaining set of words with nine labeled examples using binary cosine similarity. It takes the best score per team. Scores below 0.45 or within 0.15 of the runner-up trigger review. These are illustrative thresholds. The six synthetic checks cover all three teams, an unfamiliar topic, a mixed request, and empty input.

Try “I paid double” to see the limitation: it expresses a billing problem using words missing from the examples. On a real inbox, evaluate routing accuracy and the proportion sent for human review on separately labeled tickets before choosing thresholds.
