# Transcript error audit

A voice ordering system transcribes a customer request. Compare its transcript with a human reference and inspect exactly which words changed. Runs offline with Python 3.8+.

From this folder, try both examples:

```sh
python3 audit.py "send three boxes" "send two boxes"
python3 audit.py "send three boxes" "please send three boxes"
python3 -m unittest -v
```

Both outputs have a word error rate of 1/3 (33.3%). The first changes a quantity; the second adds a courtesy word. The edit list shows why the consequences differ even though the scores match.

The tool uses minimum edit distance over whitespace-separated, case-folded words. Each insertion, deletion or replacement costs one. The denominator is the reference word count. Punctuation remains significant. Tied alignments prefer a diagonal step, then deletion, during backtracking. Use short transcripts: the alignment table grows with the product of the two transcript lengths. The tool measures transcription differences, not their impact on the downstream task.
