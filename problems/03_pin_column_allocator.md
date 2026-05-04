# 03. Pin Column Allocator

**Difficulty:** Medium

## Prompt

A feed page has `k` vertical columns. Each column starts with total height `0`.

You are given a list `posts`, where `posts[i]` is the height of the `i`-th post.
Process posts from left to right. For each post, place it into the column with the
smallest current total height. If multiple columns have the same smallest height,
choose the column with the smallest index.

Return a list `assignments`, where `assignments[i]` is the column index chosen for
`posts[i]`.

Column indices are zero-based.

## Function Signature

```python
def allocate_pins(k: int, posts: list[int]) -> list[int]:
```

## Examples

### Example 1

```python
k = 3
posts = [5, 3, 4, 2, 6, 1]
```

Expected output:

```python
[0, 1, 2, 1, 2, 0]
```

### Example 2

```python
k = 2
posts = [2, 3, 1, 5]
```

Expected output:

```python
[0, 1, 0, 0]
```

### Example 3

```python
k = 1
posts = [4, 2, 7]
```

Expected output:

```python
[0, 0, 0]
```

## Constraints

- `1 <= k <= 100_000`
- `0 <= len(posts) <= 100_000`
- `1 <= posts[i] <= 100_000`

## Invalid Input

If `k <= 0`, raise `ValueError`.
