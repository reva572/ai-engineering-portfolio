# SMS spam filter

Type a message and see which category its words support. The program learns word frequencies from 12 invented messages, six spam and six personal. Runs offline with Python 3.10 or newer.

From this folder run:

```sh
python3 filter_sms.py "Free cash reward!"
python3 filter_sms.py "Lunch at noon?"
python3 filter_sms.py "Free for lunch?"
python3 -m unittest -v
```

The first two examples return Spam and Personal respectively. Try the third to see what happens when an ordinary invitation includes a word common in the spam examples. The output lists recognized words ranked by the strength of their individual evidence in either direction.

The model uses multinomial Naive Bayes with equal class priors and add-one smoothing. Unknown words are ignored. A message with no recognized words returns Unknown. Three synthetic checks cover spam, personal and unseen vocabulary. These checks demonstrate behavior on a tiny English dataset. Measuring real accuracy would require a separate representative collection of labeled messages.
