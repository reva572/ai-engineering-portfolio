# Movie recommender

Pick a favorite from six fictional movies. The program suggests up to three others and shows which genres explain each match.

Run from this directory with Python 3.8 or later.

```sh
python3 recommend.py "Moon Signal"
python3 recommend.py "Sunday Kitchen"
python3 recommend.py --help
python3 -m unittest -v
```

For Moon Signal, Silent Orbit ranks first at 67% genre overlap. Both titles have space and mystery tags. Moon Signal also has adventure, giving two shared genres out of three distinct genres. Red Dunes also shares two genres, but adds survival, so its score is 2/4 or 50%.

This content-based baseline uses Jaccard similarity, ranks ties alphabetically and excludes the chosen title. The percentage measures tag overlap. Predicting how much a viewer will enjoy a film would require preference data. Sunday Kitchen has no matching genres in this catalog, so the tool returns an empty result with an explanation.
