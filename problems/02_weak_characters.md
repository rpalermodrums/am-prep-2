# 02. The Number of Weak Characters in the Game

**Difficulty:** Medium

## Prompt

You are given a list `properties`, where `properties[i] = [attack_i, defense_i]`
describes a character.

A character is considered weak if there exists another character with both:

- strictly greater attack, and
- strictly greater defense.

Return the number of weak characters.

## Function Signature

```python
def number_of_weak_characters(properties: list[list[int]]) -> int:
```

## Examples

### Example 1

```python
properties = [[5, 5], [6, 3], [3, 6]]
```

Expected output:

```python
0
```

### Example 2

```python
properties = [[2, 2], [3, 3]]
```

Expected output:

```python
1
```

### Example 3

```python
properties = [[1, 5], [10, 4], [4, 3]]
```

Expected output:

```python
1
```

## Constraints

- `1 <= len(properties) <= 100_000`
- `properties[i].length == 2`
- `1 <= attack_i, defense_i <= 100_000`
