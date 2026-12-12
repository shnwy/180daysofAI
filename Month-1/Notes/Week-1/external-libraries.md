# Working with External Libraries


# Exercise 1:

Explaining Exercise 1 code and how it works (AI Explanation)

## The Problem
You are given a matplotlib graph object that shows the results of 500 slot machine pulls.  
Make the graph nicer by:
- Setting a title
- Making the y-axis start at 0
- Adding a y-axis label
- (Bonus) Formatting the y-axis numbers as dollar amounts (e.g. `$150`)

## How Matplotlib Graph Customization Works
Matplotlib graph objects have methods like `set_title()`, `set_ylim()`, `set_ylabel()`, `get_yticks()`, and `set_yticklabels()` that let you control appearance.

## Step-by-Step Code Breakdown

### 1. Set the title
```python
graph.set_title("Results of 500 slot machine pulls")
```
Adds a clear title at the top of the graph.

### 2. Force the y-axis to start at 0
```python
graph.set_ylim(bottom=0)
```
By default, matplotlib sometimes starts the axis a little below the data. This makes the bottom of the axis exactly 0, which is better for showing balance over time.

### 3. Label the y-axis
```python
graph.set_ylabel("Balance")
```
Adds the word “Balance” on the left side of the graph.

### 4. Bonus: Format y-axis ticks as dollar amounts
```python
ticks = graph.get_yticks()
```
Gets the current numeric values shown on the y-axis (for example: 0, 50, 100, 150, …).

```python
new_labels = ['${}'.format(int(amt)) for amt in ticks]
```
Converts each number into a string that starts with a dollar sign.  
`int(amt)` removes any decimal, then `'${}'.format(...)` builds strings like `"$150"`.

```python
graph.set_yticklabels(new_labels)
```
Replaces the original tick labels with the new dollar-formatted ones.

**Example of the transformation:**

| Original tick | Formatted label |
|---------------|-----------------|
| 0             | $0              |
| 50            | $50             |
| 100           | $100            |
| 150           | $150            |

---

# Exercise 3: 

Explaining Exercise 3 code and how it works (AI Explanation)

## The Problem
Return `True` if `hand_1` beats `hand_2` in blackjack, otherwise `False`.

Rules for a hand to win:
- `hand_1` total must be ≤ 21 (no bust)
- **And** either:
  - `hand_1` total > `hand_2` total, **or**
  - `hand_2` busted (total > 21)

Cards:
- Number cards (`'2'`–`'10'`) = their face value
- Face cards (`'J'`, `'Q'`, `'K'`) = 10
- Ace (`'A'`) = 1 or 11 (choose the value that gets closest to 21 without going over)

## How the Helper Function Calculates a Hand Total

The logic is split into a helper function `hand_total` so the comparison stays clean.

## Step-by-Step Code Breakdown — `hand_total`

### 1. Initialize counters
```python
total = 0
aces = 0
```

### 2. Add non-ace cards
```python
for card in hand:
    if card in ['J', 'Q', 'K']:
        total += 10
    elif card == 'A':
        aces += 1
    else:
        total += int(card)
```
Face cards add 10, number cards add their integer value, and aces are only counted for now.

### 3. Add aces as 1 first (safe minimum)
```python
total += aces
```
This gives the smallest possible total.

### 4. Upgrade aces to 11 when it helps
```python
while total + 10 <= 21 and aces > 0:
    total += 10
    aces -= 1
```
Each time we upgrade an ace from 1 to 11 we add 10 more points, but only if the new total stays ≤ 21.

**Examples of hand totals:**

| Hand              | Total | Explanation                  |
|-------------------|-------|------------------------------|
| `['K', 'A']`      | 21    | 10 + 11                      |
| `['A', 'A', '9']` | 21    | 1 + 1 + 9, then one ace → 11 |
| `['A', 'A', '9', '3']` | 14 | Both aces stay as 1          |
| `['K', 'K', '2']` | 22    | Bust                         |
| `['7', '10']`     | 17    | Normal numbers               |

## Step-by-Step Code Breakdown — `blackjack_hand_greater_than`

### 1. Calculate both totals
```python
total_1 = hand_total(hand_1)
total_2 = hand_total(hand_2)
```

### 2. Apply the winning conditions
```python
return total_1 <= 21 and (total_1 > total_2 or total_2 > 21)
```
- `total_1 <= 21` → hand_1 did not bust
- `total_1 > total_2` → hand_1 has a higher score
- `total_2 > 21` → hand_2 busted

**Examples:**

| hand_1     | hand_2     | total_1 | total_2 | Result | Reason                     |
|------------|------------|---------|---------|--------|----------------------------|
| `['K']`    | `['3', '4']` | 10    | 7       | True   | 10 > 7 and ≤ 21            |
| `['K']`    | `['10']`   | 10      | 10      | False  | Equal                      |
| `['K', 'K', '2']` | `['3']` | 22   | 3       | False  | hand_1 busted              |
| `['A', 'A', '9']` | `['K']` | 21   | 10      | True   | 21 > 10                    |
