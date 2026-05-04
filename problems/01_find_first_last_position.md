# 01. Find First and Last Position of Element in Sorted Array

**Difficulty:** Medium

## Prompt

Given an integer array `nums` sorted in non-decreasing order and an integer `target`,
return the starting and ending position of `target` in `nums`.

If `target` does not appear in `nums`, return `[-1, -1]`.

Your solution should run in `O(log n)` time.

## Function Signature

```python
def search_range(nums: list[int], target: int) -> list[int]:
```

## Examples

### Example 1

```python
nums = [5, 7, 7, 8, 8, 10]
target = 8
```

Expected output:

```python
[3, 4]
```

### Example 2

```python
nums = [5, 7, 7, 8, 8, 10]
target = 6
```

Expected output:

```python
[-1, -1]
```

### Example 3

```python
nums = []
target = 0
```

Expected output:

```python
[-1, -1]
```

## Constraints

- `0 <= len(nums) <= 100_000`
- `nums` is sorted in non-decreasing order.
- `-10**9 <= nums[i] <= 10**9`
- `-10**9 <= target <= 10**9`
