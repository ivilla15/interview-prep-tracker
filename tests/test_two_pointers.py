import pytest
from src.arrays.two_pointers import (
    pair_with_target_sum,
    remove_duplicates,
    make_squares,
)

def test_pair_with_target_sum():
    assert pair_with_target_sum([2, 3, 4, 6, 8], 10) == [0, 4]
    assert pair_with_target_sum([1, 2, 3, 4, 6], 6) == [1, 3]
    assert pair_with_target_sum([1, 2, 3, 4, 6], 20) == [-1, -1]

def test_remove_duplicates():
    arr1 = [2, 3, 3, 3, 6, 9, 9]
    k1 = remove_duplicates(arr1)
    assert k1 == 4
    assert arr1[:k1] == [2, 3, 6, 9]

    arr2 = [2, 2, 2, 11]
    k2 = remove_duplicates(arr2)
    assert k2 == 2
    assert arr2[:k2] == [2, 11]

    arr3 = []
    k3 = remove_duplicates(arr3)
    assert k3 == 0

def test_make_squares():
    assert make_squares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert make_squares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    assert make_squares([]) == []