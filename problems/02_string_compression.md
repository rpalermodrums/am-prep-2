# 02. Compress a String

**Difficulty:** Easy-Medium

## Prompt

Given a string `s` consisting of lowercase ASCII letters, perform basic
run-length compression:

- Replace each run of consecutive identical characters with the character
  followed by the length of that run.
- A run of length 1 is still written as the character followed by `"1"`.
- If the compressed string is **not strictly shorter** than the original,
  return the original string.

## Function Signature

```python
def compress(s: str) -> str:
```

## Examples

### Example 1

```python
s = "aabcccccaaa"
```

Expected output:

```python
"a2b1c5a3"
```

### Example 2

```python
s = "abcdef"
```

Expected output:

```python
"abcdef"
```

(The compressed form `"a1b1c1d1e1f1"` is longer, so return the original.)

### Example 3

```python
s = "aabb"
```

Expected output:

```python
"aabb"
```

(The compressed form `"a2b2"` is the same length, so return the original.)

### Example 4

```python
s = ""
```

Expected output:

```python
""
```

## Constraints

- `0 <= len(s) <= 100_000`
- `s` contains only lowercase ASCII letters (`'a'`-`'z'`).
