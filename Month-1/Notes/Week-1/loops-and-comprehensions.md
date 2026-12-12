# Loops and List Comprehensions

# Exercise 1

Explaining Exercise 1 code and how it works (AI Explanation)

## The Problem
Return `True` if the given list of numbers contains **at least one number divisible by 7** (a "lucky" number), and `False` otherwise.

**Important note from the exercise**: In the original buggy code, the `return` statement was placed inside the `else` of the loop. Because `return` causes a function to **exit immediately**, the function only ever checked the *first* number and then stopped.

## How `any()` + List Comprehension Works
A list comprehension creates a new list in one line.  
`any()` returns `True` as soon as it finds one `True` value in that list (it stops early, which is efficient).

## Step-by-Step Code Breakdown

### 1. Create a list of True/False values
```python
[num % 7 == 0 for num in nums]
```
For every number in `nums`, check if it is divisible by 7 (`% 7 == 0`).

**Example** with `nums = [1, 3, 14, 5]`:

| Index | Number | `num % 7 == 0` |
|-------|--------|----------------|
| 0     | 1      | False          |
| 1     | 3      | False          |
| 2     | 14     | True           |
| 3     | 5      | False          |

Resulting list: `[False, False, True, False]`

### 2. Check if any value is True
```python
return any([num % 7 == 0 for num in nums])
```
`any([False, False, True, False])` → **True**

If the list was `[1, 2, 3]` → `[False, False, False]` → `any(...)` returns **False**.

This one-line solution is elegant, readable, and avoids the early-return bug.

---

# Exercise 2

Explaining Exercise 2 code and how it works (AI Explanation)

## The Problem
Return a new list of the **same length** as `L`, where each position is:
- `True` if the number at that position is **greater than** `thresh`
- `False` otherwise

Example: `elementwise_greater_than([1, 2, 3, 4], 2)` → `[False, False, True, True]`

## How the Loop Builds the Result
We create an empty list and append one boolean per element.

## Step-by-Step Code Breakdown

### 1. Start with an empty result list
```python
resh = []
```

### 2. Loop through every element and compare
```python
for element in L:
    resh.append(element > thresh)
```

**Example** with `L = [1, 2, 3, 4]` and `thresh = 2`:

| Index | Element | `element > 2` | Appended |
|-------|---------|---------------|----------|
| 0     | 1       | False         | False    |
| 1     | 2       | False         | False    |
| 2     | 3       | True          | True     |
| 3     | 4       | True          | True     |

Final `resh` = `[False, False, True, True]`

### 3. Return the completed list
```python
return resh
```

(You could also write this in one line with a list comprehension: `[element > thresh for element in L]`)

---

# Exercise 3

Explaining Exercise 3 code and how it works (AI Explanation)

## The Problem
Given a list of meals (one per day), return `True` if the **same meal** was served on two consecutive days, and `False` otherwise.

## How We Check Consecutive Days
We look at each pair of neighboring meals using indices.  
We stop early (return `True`) as soon as we find a match.

## Step-by-Step Code Breakdown

### 1. Loop over possible consecutive pairs
```python
for i in range(len(meals) - 1):
```
`range(len(meals) - 1)` gives every index that has a "next" meal.

**Example** with `meals = ["pizza", "pasta", "pasta", "salad"]`:

| i | meals[i] | meals[i+1] | Same? |
|---|----------|------------|-------|
| 0 | pizza    | pasta      | No    |
| 1 | pasta    | pasta      | Yes   |
| 2 | pasta    | salad      | No    |

### 2. Return True immediately if a match is found
```python
if meals[i] == meals[i+1]:
    return True
```
When `i = 1`, we return `True` right away and never check the rest.

### 3. If the loop finishes without finding a match
```python
return False
```
This only happens when no two consecutive meals were the same.

---

# Exercise 4

Explaining Exercise 4 code and how it works (AI Explanation)

## The Problem
Simulate a slot machine `n_runs` times and return the **average net profit** per play.  
Each play costs 1 (so we subtract 1 from the payout returned by `play_slot_machine()`).

This is a Monte Carlo simulation — we run many random trials and take the average.

## How List Comprehension + Average Works
We generate all the net payouts in one line, then compute their mean.

## Step-by-Step Code Breakdown

### 1. Simulate all runs and collect net payouts
```python
payouts = [play_slot_machine() - 1 for i in range(n_runs)]
```
- `play_slot_machine()` returns the amount won on that spin
- We subtract 1 for the cost of the play
- The list comprehension runs this `n_runs` times

**Example** (illustrative random results) for `n_runs = 3`:

| Run | play_slot_machine() | Net (payout - 1) |
|-----|---------------------|------------------|
| 0   | 0                   | -1               |
| 1   | 1.5                 | 0.5              |
| 2   | 0                   | -1               |

`payouts` = `[-1, 0.5, -1]`

### 2. Calculate the average
```python
avg_payout = sum(payouts) / n_runs
```
`sum([-1, 0.5, -1]) / 3` = `-1.5 / 3` = `-0.5`

### 3. Return the average
```python
return avg_payout
```

Because the slot machine is random, calling the function multiple times with the same `n_runs` can give slightly different results (that’s expected).
