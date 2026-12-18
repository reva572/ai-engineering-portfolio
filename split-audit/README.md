# Train/evaluation split audit

A model can score well by memorizing examples that also appear in its evaluation set. This dependency-free Python CLI flags shared text and reports the original line numbers for review.

Run in this directory with Python 3.8 or later.

```sh
python3 audit.py train.jsonl evaluation.jsonl
python3 -m unittest
```

Supply two UTF-8 JSON Lines files with a string named `text` on each record. The tool normalizes Unicode compatibility forms, case and whitespace before comparing text. It indexes training text in memory and reads the evaluation file one row at a time.

In the synthetic example, 2 of 4 evaluation records overlap. Evaluation line 1 matches training line 1 despite case and spacing differences. Evaluation line 3 exactly repeats training line 2. The CLI prints a JSON report and exits with status 1 for overlap, 0 for a clean split, or 2 for an input error.

Paraphrases can still cross the split undetected. Case folding can also merge distinct examples in case-sensitive domains such as code. Review flagged pairs before changing your dataset.
