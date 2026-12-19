"""Maximum Requests in a Window | Salesforce interview study notes.

PROBLEM
Given timestamps (not necessarily sorted) and a positive windowSize, return
the maximum number of requests in any half-open time window [start, start+windowSize).
A request exactly at start+windowSize is EXCLUDED, matching bisect_left.
Duplicate timestamps represent separate requests.

Constraints:
    1 <= len(timestamp) <= 2 * 10**5
    1 <= timestamp[i] <= 10**9
    1 <= windowSize <= 10**9

Example:
    timestamp = [1, 2, 3, 5, 6, 8], windowSize = 4
    Window [1, 5) includes [1, 2, 3], not timestamp 5.
    Maximum count = 3.

APPROACH 1: SORT + BINARY SEARCH

For each sorted index i, start a window at timestamp[i].
    target = timestamp[i] + windowSize
    result_index = bisect_left(timestamp, target)
    count = result_index - i

SYNTAX TO REMEMBER:
    from bisect import bisect_left
    bisect_left(arr, target)
        Returns the FIRST insertion index whose value is >= target.
        If target is absent, still returns its insertion index.
        If all elements are smaller, returns len(arr).
        arr must already be sorted.
    bisect_right(arr, target)
        Returns the FIRST index whose value is > target.
        Includes equal timestamps when counting the right boundary.
    count = result_index - i
        NO +1, since result_index is EXCLUSIVE.
    sorted(timestamp)
        Returns a sorted copy, does not mutate the input.
    timestamp.sort()
        Sorts in place and returns None. Do not assign its result.

    Example: arr = [1,2,3,5,6,8], target = 5
        bisect_left(arr, 5)  = 3  -> count = 3 - 0 = 3
        bisect_right(arr, 5) = 4  -> would wrongly include 5 for this problem.

Runtime:
    Sorting: O(n log n)
    Loop: n iterations, each bisect_left O(log n)
    Other operations per iteration: O(1)
    Total: O(n log n) + O(n log n) = O(n log n).
    Auxiliary space: O(n) for the sorted copy and sorting workspace.
    With already-sorted input (skip sorting): O(n log n) time, O(1) extra space.

APPROACH 2: SORT + SLIDING WINDOW (RECOMMENDED)

Maintain an inclusive index window [left, right] in the sorted array.
Expand with right. While the timestamp span violates the window condition,
increment left. After shrinking, update the maximum VALID window length.

MY ORIGINAL MISTAKES TO REVIEW:
    Incorrect:
        for right in range(len(timestamp)):
            count = 0
            while timestamp[left] + windowSize < timestamp[right]:
                count += 1
            left = right
            max_count = max(max_count, count)

    1. count += 1 inside while does not change either pointer. If the
       condition is true, it never becomes false: infinite loop / TLE.
       FIX: left += 1 inside the while loop.
    2. left = right resets the window each iteration and discards valid
       earlier timestamps. FIX: only move left when the window is invalid.
    3. count = 0 does not represent the number of valid requests.
       FIX: count = right - left + 1 after shrinking, because both
       left and right are inclusive indexes.
    4. The original comparison uses <. Equality must also invalidate a
       half-open window. FIX:
           while timestamp[left] + windowSize <= timestamp[right]:
       Equivalent:
           while timestamp[right] - timestamp[left] >= windowSize:
       Use > instead of >= only if the specification includes the endpoint.
    5. Update max_count AFTER the while loop, not during shrinking.

Trace: [1,2,3,5,6,8], windowSize = 4.
    right  timestamp[right]  left after shrink   valid values   count
      0            1                0                [1]          1
      1            2                0                [1,2]        2
      2            3                0                [1,2,3]      3
      3            5                1                [2,3,5]      3
      4            6                2                [3,5,6]      3
      5            8                3                [5,6,8]      3

Why the nested while loop is O(n), NOT O(n**2):
    right moves forward exactly n times.
    left never moves backward or resets and advances at most n-1 times.
    Total successful pointer movements <= 2*n-1.
    There is also at most one final false while check per right iteration.
    Hence the window processing is O(n) amortized, not O(n**2).

Runtime:
    Sorting: O(n log n)
    Window processing: O(n)
    Total: O(n log n) + O(n) = O(n log n).
    Auxiliary space: O(n) with sorted(timestamp).
    Already sorted (skip sorting): O(n) time, O(1) extra space.

MAXIMUM INPUT AND 1-SECOND TIME LIMIT:
    n = 200,000
    log2(n) ~= 17.61
    One binary search: at most 18 comparisons.
    All binary searches: <= 200,000 * 18 = 3,600,000 comparisons.
    Sorting: n * log2(n) ~= 3,522,000 (growth-scale estimate, not
        an exact comparison count).
    Sliding window: <= 399,999 successful pointer movements;
        extra loop checks and arithmetic are not included in that count.
    Both algorithms are normally feasible at this input size.
    A one-second limit cannot be guaranteed from Big-O alone.
    Python's bisect and sorted run in optimized C in CPython, while
    the sliding window loop runs in Python. Benchmark to compare actual time.

INTERVIEW TAKEAWAY:
    Both have the same overall O(n log n) time due to sorting, but sliding
    window has an O(n) scan instead of O(n log n) repeated binary searches.
    Prefer sliding window, especially if the timestamps are already sorted.
"""

from bisect import bisect_left
from typing import List


class BinarySearchSolution:
    """Sort and bisect: O(n log n) time, O(n) auxiliary space."""

    def maxRequestInWindow(self, timestamp: List[int], windowSize: int) -> int:
        timestamp = sorted(timestamp)
        max_request = 0

        for i in range(len(timestamp)):
            target = timestamp[i] + windowSize
            result_index = bisect_left(timestamp, target)
            count = result_index - i  # Exclusive right boundary.
            max_request = max(max_request, count)

        return max_request


class Solution:
    """Recommended sliding window: O(n log n) time, O(n) auxiliary space."""

    def maxRequestInWindow(self, timestamp: List[int], windowSize: int) -> int:
        timestamp = sorted(timestamp)
        left = 0
        max_count = 0

        for right in range(len(timestamp)):
            # Shrink until timestamp[right] is INSIDE the half-open window.
            while timestamp[left] + windowSize <= timestamp[right]:
                left += 1

            count = right - left + 1  # Both indexes are inclusive.
            max_count = max(max_count, count)

        return max_count


if __name__ == "__main__":
    tests = [
        ([1, 2, 3, 5, 6, 8], 4, 3),
        ([1, 5], 4, 1),  # Exact endpoint is excluded.
        ([5, 1, 3, 2], 4, 3),  # Unsorted input.
        ([2, 2, 2, 3], 1, 3),  # Duplicate timestamps.
        ([7], 1, 1),  # Single request.
        ([1, 10, 100, 1000], 1, 1),  # Shrink past distant timestamps.
        ([4, 1, 3, 2], 10, 4),  # All requests fit.
        ([10**9, 1], 10**9, 2),  # Large timestamp/window values.
        ([1] * 200_000, 1, 200_000),  # Maximum input size.
    ]

    for timestamps, window_size, expected in tests:
        original = timestamps.copy()
        for solver in (BinarySearchSolution(), Solution()):
            result = solver.maxRequestInWindow(timestamps, window_size)
            assert result == expected, (type(solver).__name__, result, expected)
            assert timestamps == original, "Input should not be modified."

    print(f"All {len(tests)} tests passed for both solutions.")
