# Answer regression checker

When changing an AI assistant, compare its old and new answers on the same questions. This offline Python CLI reads a CSV with one question, expected answer, baseline output and candidate output per row. The bundled example uses hand-written outputs.

From this folder, run with Python 3.8 or later:

```sh
python3 compare.py example.csv
python3 -m unittest -v
```

Both versions score 3/4. The candidate fixes the multiplication question but loses a previously correct planet answer. Looking only at accuracy would hide both changes.

To try your own evaluation, copy the CSV and replace the example rows. Use a unique question per row. Blank predictions count as incorrect. The scorer ignores case and differences in whitespace. Exact matching works for short canonical answers. For free-form answers, equivalent phrasings can produce false regressions.
