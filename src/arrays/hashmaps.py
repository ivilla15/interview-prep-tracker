from typing import List, Dict

def two_sum(arr: List[int], target: int) -> List[int]:
    """
    Given an unsorted array, return indices [i, j] such that arr[i] + arr[j] == target.
    Uses hashmap for O(n) time.
    """
    num_to_index: Dict[int, int] = {}

    for i, num in enumerate(arr):
        complement = target - num
        if complement in num_to_index:
            return [num_to_index[complement], i]
        num_to_index[num] = i

    return [-1, -1]


def first_unique_char(s: str) -> int:
    """
    Given a string, return the index of the first non-repeating character.
    If none, return -1.
    """
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1


def subarray_sum_zero(arr: List[int]) -> bool:
    """
    Returns True if there exists a subarray with sum = 0.
    Uses prefix sum + hashmap in O(n).
    """
    seen = set()
    prefix_sum = 0

    for num in arr:
        prefix_sum += num
        if prefix_sum == 0 or prefix_sum in seen:
            return True
        seen.add(prefix_sum)

    return False