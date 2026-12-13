# Lists

[Python solutions](../../Exercises/Week-1/lists.py) · [Exercise index](../../Exercises/) · [Month 1](../../)

## Exercise 5 — Who arrived fashionably late?

A guest qualifies if at least half the guests arrived before them and someone arrived after them.

```python
arrivals = ["Adela", "Fleda", "Owen", "May", "Mona", "Gilbert", "Ford"]
assert fashionably_late(arrivals, "Mona")
assert not fashionably_late(arrivals, "Ford")
```

Python counts from zero, so `arrivals.index(name)` tells us how many people arrived earlier. With seven guests, the cutoff is `7 / 2 = 3.5`. The first qualifying index is 4.

| Guest | Index | Qualifies? |
| --- | --- | --- |
| May | 3 | No, only three guests arrived earlier. |
| Mona | 4 | Yes |
| Gilbert | 5 | Yes |
| Ford | 6 | No, Ford arrived last. |

The check `order != len(arrivals) - 1` excludes the last guest. For an even-sized group, the `>=` comparison includes anyone who arrived exactly halfway through.

*AI-assisted study notes.*
