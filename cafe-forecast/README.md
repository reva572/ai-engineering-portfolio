# Café order forecast

How many orders should a café prepare for tomorrow? Compare two guesses using a synthetic history of three weeks with busier weekends.

From this directory run:

```sh
python3 forecast.py orders.csv
python3 -m unittest -v
```

The first method copies yesterday’s orders. The second copies orders from the same weekday last week. For each of the final 14 days, the program makes both guesses using only earlier observations. It reports the average absolute difference between each guess and the actual order count, so errors in opposite directions cannot cancel out.

For the next Monday the methods predict 81 and 44 orders respectively. Inspect the Sunday-to-Monday drops in the CSV to see why the methods disagree. These invented observations illustrate a weekly pattern. Holidays or changing demand could make last week's number misleading.

To try your own history, supply a CSV with date and orders columns, one nonnegative integer count per consecutive calendar date, and at least eight days.
