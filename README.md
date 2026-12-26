# AI engineering portfolio

Small, reproducible experiments in applied AI engineering.

| Project | Engineering question |
| --- | --- |
| [Retrieval evaluation](retrieval-eval/) | Can two search systems have the same hit rate while ranking the right document differently? |
| [Train/evaluation split audit](split-audit/) | Which evaluation records also appear in training data after text normalization? |
| [Support ticket router](ticket-router/) | When should an inbox assign a team or ask a person to review a message? |
| [SMS spam filter](spam-filter/) | How can word counts help classify a message and explain the prediction? |
| [Movie recommender](movie-recommender/) | Which movie shares the most genres with a favorite, and why? |
| [Answer regression checker](answer-regression/) | Which answers changed when the overall accuracy stayed the same? |
| [Café order forecast](cafe-forecast/) | How well do yesterday and last week predict demand for tomorrow? |
| [Model selector](model-selector/) | Which model meets accuracy and latency requirements at the lowest cost? |
| [Support topic drift monitor](topic-drift/) | How much has the mix of incoming questions changed? |
| [Probability calibration check](confidence-calibration/) | How often do high-probability predictions come true? |
| [Context budget checker](context-budget/) | Which evidence survives the model input budget? |
| [Inference batch padding](batch-padding/) | How much padding does ordering by token length save? |
| [Transcript error audit](transcript-audit/) | Which words changed in a speech transcript? |
| [Inference cache replay](cache-replay/) | How many model calls does each cache size save? |
| [Label agreement audit](label-agreement/) | Which training labels do reviewers disagree on? |
| [Streaming response timing](stream-replay/) | Which assistant starts sooner, and which finishes sooner? |

## Standalone projects

[Label Review Desk](https://github.com/reva572/label-review-desk) turns uncertain classifier predictions into a persistent review queue and exports corrected labels.
