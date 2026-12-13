# Loops and List Comprehensions

[Python solutions](../../Exercises/Week-1/loops-and-comprehensions.py) · [Exercise index](../../Exercises/) · [Month 1](../../)

## Exercise 1 — Find a multiple of seven

Returning inside the loop after the first failed check would miss later matches. The list comprehension checks every number, then `any()` returns `True` if at least one check passed.

```python
assert has_lucky_number([3, 14, 8])  # any([False, True, False])
assert not has_lucky_number([])
```

## Exercise 2 — Compare each value with a threshold

Append one Boolean per item and return the list after the loop. A value equal to the threshold fails the strict `>` comparison.

```python
assert elementwise_greater_than([1, 2, 3, 4], 2) == [False, False, True, True]
```

## Exercise 3 — Spot consecutive repeats

Compare each meal with the next one. The loop stops at the second-to-last index so `meals[i + 1]` stays in bounds. Return `True` on the first match and `False` only after checking every pair.

```python
assert menu_is_boring(["pizza", "pasta", "pasta"])
assert not menu_is_boring(["pizza", "pasta", "pizza"])
```

## Exercise 4 — Estimate the average net payout

Each play costs one unit. Subtract that cost from each payout, then divide the total by the number of plays.

```python
payouts = [0, 1.5, 0]
net = [amount - 1 for amount in payouts]
assert sum(net) / len(net) == -0.5
```

This example uses fixed payouts. The exercise calls Kaggle’s `play_slot_machine()` helper, so results vary. The helper is absent from the local file, and the calculation requires at least one play.

*AI-assisted study notes.*
