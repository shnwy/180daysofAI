# Working with External Libraries

[Python solutions](../../Exercises/Week-1/external-libraries.py) · [Exercise index](../../Exercises/) · [Month 1](../../)

## Exercise 1 — Format a Matplotlib chart

`prettify_graph(graph)` updates the existing chart in place. It adds a title, sets the lower y-axis limit to zero, and labels the axis “Balance.”

The function reads the tick positions with `get_yticks()` and builds a dollar label for each one.

```python
ticks = [0, 50, 150]
labels = ['${}'.format(int(amt)) for amt in ticks]
assert labels == ["$0", "$50", "$150"]
```

The exercise applies these labels with `set_yticklabels()`. The conversion to `int` drops fractional amounts, so this works best for whole-dollar ticks.

## Exercise 3 — Compare blackjack hands

`hand_total()` adds number cards at face value and counts each jack, queen, or king as 10. Each ace starts at 1. Counting an ace as 11 adds 10 points, so the function makes that change only if the total stays at or below 21.

| Hand | Starting total | Final total |
| --- | --- | --- |
| Ace, ace, 9 | 11 | 21 |
| Ace, ace, 9, 3 | 14 | 14 |
| King, king, 2 | 22 | 22 (bust) |

The first hand wins if it stays at or below 21 and either beats the second total or the second hand goes over 21. A tie returns `False`.

```python
assert hand_total(["A", "A", "9"]) == 21
assert blackjack_hand_greater_than(["7", "10"], ["K", "K", "2"])
assert not blackjack_hand_greater_than(["K", "Q"], ["10", "10"])
```

*AI-assisted study notes.*
