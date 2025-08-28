from typing import List

def pair_with_target_sum(arr: List[int], target: int) -> List[int]:
    """
    Given a *sorted* array and a target, return indices [i, j] such that
    arr[i] + arr[j] == target. If none, return [-1, -1].

    Time: O(n)   Space: O(1)
    """
    left, right = 0, len(arr) - 1

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return [-1, -1]


def remove_duplicates(arr: List[int]) -> int:
    """
    Remove duplicates from a *sorted* array in-place.
    Returns the new length k, such that arr[:k] contains unique values.

    Time: O(n)   Space: O(1)
    """
    if not arr:
        return 0

    next_non_duplicate = 1
    for i in range(1, len(arr)):
        if arr[i] != arr[next_non_duplicate - 1]:
            arr[next_non_duplicate] = arr[i]
            next_non_duplicate += 1

    return next_non_duplicate


def make_squares(arr: List[int]) -> List[int]:
    """
    Given a sorted array that may include negatives, return a new array
    of the squares in non-decreasing order.

    Time: O(n)   Space: O(n)
    """
    n = len(arr)
    result = [0] * n
    left, right = 0, n - 1
    highest_square_index = n - 1

    while left <= right:
        left_sq, right_sq = arr[left] ** 2, arr[right] ** 2
        if left_sq > right_sq:
            result[highest_square_index] = left_sq
            left += 1
        else:
            result[highest_square_index] = right_sq
            right -= 1
        highest_square_index -= 1

    return result


if __name__ == "__main__":
    # Quick demo
    print("pair_with_target_sum:")
    print(pair_with_target_sum([2, 3, 4, 6, 8], 10))  # [0, 4]
    print(pair_with_target_sum([1, 2, 3, 4, 6], 6))   # [1, 3]
    print(pair_with_target_sum([1, 2, 3, 4, 6], 20))  # [-1, -1]

    print("\nremove_duplicates:")
    arr1 = [2, 3, 3, 3, 6, 9, 9]
    k1 = remove_duplicates(arr1)
    print(k1, arr1[:k1])  # 4 [2, 3, 6, 9]

    arr2 = [2, 2, 2, 11]
    k2 = remove_duplicates(arr2)
    print(k2, arr2[:k2])  # 2 [2, 11]

    print("\nmake_squares:")
    print(make_squares([-4, -1, 0, 3, 10]))  # [0, 1, 9, 16, 100]
    print(make_squares([-7, -3, 2, 3, 11]))  # [4, 9, 9, 49, 121]