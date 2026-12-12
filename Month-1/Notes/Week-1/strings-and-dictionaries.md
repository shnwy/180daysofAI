# Strings and Dictionaries

# Exercise 1

Explaining Exercise 1 code and how it works (AI Explanation)

## The Problem
Return `True` if the input string is a valid US zip code (exactly 5 digits), and `False` otherwise.

A valid zip code must:
- Have a length of exactly 5
- Contain only digits (0–9)

## How String Methods Work
- `len(string)` → number of characters
- `string.isdigit()` → `True` if every character is a digit

## Step-by-Step Code Breakdown

### 1. Check both conditions in one line
```python
return len(zip_code) == 5 and zip_code.isdigit()
```

Both parts must be true (`and`).

**Examples:**

| zip_code | len == 5 | isdigit() | Result |
|----------|----------|-----------|--------|
| "12345"  | True     | True      | True   |
| "00000"  | True     | True      | True   |
| "1234"   | False    | True      | False  |
| "1234x"  | True     | False     | False  |
| ""       | False    | False     | False  |
| "abcde"  | True     | False     | False  |

This is a clean one-line solution because the expression itself evaluates to a boolean.

---

# Exercise 2

Explaining Exercise 2 code and how it works (AI Explanation)

## The Problem
Given a list of documents (strings) and a keyword, return a list of the **indices** of the documents that contain that keyword.

Matching is case-insensitive, and punctuation (periods and commas) at the end of words is ignored.

Example:
```python
doc_list = ["The Learn Python Challenge Casino.", "They bought a car", "Casinoville"]
word_search(doc_list, 'casino')
# → [0]
```

## How Normalization Works
We clean each word so that `"Casino."` and `"casino"` are treated as the same.

## Step-by-Step Code Breakdown

### 1. Prepare an empty list for matching indices
```python
indices = []
```

### 2. Loop through documents with their indices
```python
for i, doc in enumerate(doc_list):
```
`enumerate` gives both the index (`i`) and the document string (`doc`).

### 3. Split the document into words
```python
tokens = doc.split()
```
Example for `"The Learn Python Challenge Casino."`:
`["The", "Learn", "Python", "Challenge", "Casino."]`

### 4. Normalize each word
```python
normalized = [token.rstrip('.,').lower() for token in tokens]
```
- `rstrip('.,')` removes trailing periods and commas
- `.lower()` makes everything lowercase

After normalization:
`["the", "learn", "python", "challenge", "casino"]`

### 5. Check if the keyword is present
```python
if keyword.lower() in normalized:
    indices.append(i)
```
If `"casino"` is in the cleaned list → add the index `i` to the results.

### 6. Return all matching indices
```python
return indices
```

**Full example walkthrough:**

| i | Document                          | Normalized words (relevant) | Matches "casino"? |
|---|-----------------------------------|-----------------------------|-------------------|
| 0 | The Learn Python Challenge Casino.| casino                      | Yes → add 0       |
| 1 | They bought a car                 | —                           | No                |
| 2 | Casinoville                       | casinoville                 | No                |

Result: `[0]`

---

# Exercise 3

Explaining Exercise 3 code and how it works (AI Explanation)

## The Problem
Given a list of documents and a list of keywords, return a **dictionary** where:
- Each key is a keyword
- Each value is the list of document indices that contain that keyword

Example:
```python
doc_list = ["The Learn Python Challenge Casino.", "They bought a car and a casino", "Casinoville"]
keywords = ['casino', 'they']
# → {'casino': [0, 1], 'they': [1]}
```

## How Dictionaries Are Built
We create an empty dictionary and fill it by calling the previous `word_search` function for each keyword.

## Step-by-Step Code Breakdown

### 1. Create an empty dictionary
```python
keyword_to_indices = {}
```

### 2. Loop over every keyword
```python
for keyword in keywords:
```

### 3. Store the search results for that keyword
```python
keyword_to_indices[keyword] = word_search(documents, keyword)
```
This reuses the function from Exercise 2.

**Example walkthrough** with the documents and keywords above:

| Keyword  | word_search(...) result | Stored in dict      |
|----------|-------------------------|---------------------|
| "casino" | [0, 1]                  | 'casino': [0, 1]    |
| "they"   | [1]                     | 'they': [1]         |

### 4. Return the completed dictionary
```python
return keyword_to_indices
```

Final result:
```python
{'casino': [0, 1], 'they': [1]}
```