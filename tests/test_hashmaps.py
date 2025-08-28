import pytest
from src.arrays.hashmaps import two_sum, first_unique_char, subarray_sum_zero

def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) in ([0, 1], [1, 0])
    assert two_sum([3, 2, 4], 6) in ([1, 2], [2, 1])
    assert two_sum([1, 2, 3], 7) == [-1, -1]

def test_first_unique_char():
    assert first_unique_char("leetcode") == 0
    assert first_unique_char("loveleetcode") == 2
    assert first_unique_char("aabb") == -1

def test_subarray_sum_zero():
    assert subarray_sum_zero([4, 2, -3, 1, 6]) is True
    assert subarray_sum_zero([4, 2, 0, 1, 6]) is True  # 0 by itself
    assert subarray_sum_zero([-3, 2, 3, 1, 6]) is True  # -3+2+3-2=0
    assert subarray_sum_zero([1, 2, 3]) is False