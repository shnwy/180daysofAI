# Lists Exercise 5

Explaining Exercise 5 code and how it works (AI Explaination)

## The Problem
Return `True` only for guests who arrived after the halfway mark, excluding the very last guest.

## How List Positions Work
In Python, list counting starts at **0**, not 1.

Example with 7 guests:

| Index | 0     | 1     | 2    | 3   | 4    | 5       | 6    |
|-------|-------|-------|------|-----|------|---------|------|
| Guest | Adela | Fleda | Owen | May | Mona | Gilbert | Ford |

A guest's index number equals the number of guests who arrived before them.

## Step-by-Step Code Breakdown

### 1. Find the guest's arrival position
```python
order = arrivals.index(name)
```
The `.index()` method searches the list for `name` and saves their index in the variable `order`. 

Example: `'Mona'` → `order = 4`

### 2. Condition 1 — Arrived after at least half the guests
```python
order >= len(arrivals) / 2
```
`len(arrivals)` = total guests (7)

Halfway mark = `7 / 2` = 3.5

This keeps only guests with index ≥ 3.5 → Mona (4), Gilbert (5), Ford (6)

### 3. Condition 2 — Not the very last guest
```python
order != len(arrivals) - 1
```
- The last item is always at `len(arrivals) - 1` (7 - 1 = 6)
- This removes Ford (index 6)

### 4. Combine both conditions
```python
return order >= len(arrivals) / 2 and order != len(arrivals) - 1
```
Using `and` returns `True` only when **both** conditions are true.  

Final result: only Mona and Gilbert.
