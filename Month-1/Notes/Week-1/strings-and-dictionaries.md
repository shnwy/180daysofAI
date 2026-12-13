# Strings and Dictionaries

[Python solutions](../../Exercises/Week-1/strings-and-dictionaries.py) · [Exercise index](../../Exercises/) · [Month 1](../../)

## Exercise 0 — Count characters

Quotes delimit a string. Escape sequences such as `\n` represent a single character.

```python
assert len("it's ok") == 7
assert len("\n") == 1
```

## Exercise 1 — Check ZIP code format

Keeping the input as a string preserves leading zeros. The function checks for five digits. It accepts Unicode digits and does not verify whether a ZIP code exists.

```python
assert is_valid_zip("02108")
assert not is_valid_zip("2108")
assert not is_valid_zip("0210x")
```

## Exercise 2 — Find a whole word

`enumerate()` pairs each document with its index. The function splits each document on whitespace, strips trailing periods and commas with `rstrip('.,')`, and lowercases each word.

```python
documents = ["The Casino.", "They bought a casino", "Casinoville"]
assert word_search(documents, "casino") == [0, 1]
```

`Casino.` becomes `casino`. The word `Casinoville` stays distinct because the search compares whole words. Each matching document appears once, even if the word occurs several times.

## Exercise 3 — Search for several keywords

Reuse `word_search()` for each keyword and store its list of matching indices in a dictionary. A missing keyword gets an empty list.

```python
assert multi_word_search(documents, ["casino", "they", "car"]) == {
    "casino": [0, 1],
    "they": [1],
    "car": [],
}
```

*AI-assisted study notes.*
