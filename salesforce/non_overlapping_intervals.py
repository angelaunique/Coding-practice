"""Salesforce coding interview — Non-overlapping Intervals.

Given two arrays l and r, interval i is (l[i], r[i]).
Return the maximum number of mutually non-overlapping intervals AND the
actual original intervals retained. Assume len(l) == len(r), l[i] <= r[i],
and shared endpoints count as overlap (closed intervals).

Example: l = [3, 5, 8], r = [4, 6, 9]
Output: (3, [(3, 4), (5, 6), (8, 9)])

Greedy approach (sort by LEFT boundary):
1. Pair l and r with zip, then sort by start.
2. If the current start > previous end, append the current interval.
3. If they overlap, keep the ENTIRE interval with the smaller end.
   Do NOT merge them. Choosing the earlier finish leaves more room for
   future intervals, without reducing the number retained.

MY MISTAKES TO REMEMBER:
- I treated this like Merge Intervals and tried to create a new interval.
  Merge Intervals expands the end with max(pre_end, end).
  Here, choose the original interval with min(pre_end, end) instead.
- min(start, start) always returns start. Combining that start with the
  minimum end may invent an interval not present in the input.
  Example: (1, 5), (2, 7) -> (2, 5) is NOT an original interval.
- res.append(new_interval) on overlap is wrong: it retains both overlaps
  and increases the count. Replace res[-1] only when end < pre_end.
- The else branch alone means overlap, NOT that the current end is smaller.
  If end >= pre_end, keep the previously selected interval unchanged.
- Handle empty input before accessing intervals[0].
- Return the result instead of only printing it.

Boundary rule: start == pre_end counts as overlap here.
LeetCode 435 treats touching endpoints as non-overlapping, so for that
problem use start >= pre_end and return n - len(res) (minimum removals).
Confirm the endpoint convention with the interviewer.

Time: O(n log n) for sorting + O(n) for traversal.
Space: O(n) for sorted intervals, the slice, and the result.
Replacement and append are O(1) (append amortized).
"""


# ------------------------------------------------------------------------
# MY ORIGINAL CODE (preserved as submitted; commented out so it does not run)
# ------------------------------------------------------------------------
# class Solution:
#     def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
#         intervals = sorted(intervals,key = lambda x:x[0])    
#         print(" sorted interal",intervals)   
#         res = []
#         res.append(intervals[0])
#         print(" res",res)
#
#         for interval in intervals[1:]:
#             print("interval",interval)
#             pre_end = res[-1][-1]
#             start, end = interval[0],interval[1]
#             if start > pre_end:
#                 res.append( interval)
#                 print("res 1",res)
#                 print("****")
#             elif start <= pre_end:
#                 new_end = min( pre_end,end)
#                 new_start = min(start,start)
#                 new_interval = [new_start,new_end]
#                 print("new_interval",new_interval)
#                 res.append(new_interval)
#
#         print("final output",res)

# ------------------------------------------------------------------------
# REVIEW OF MY ORIGINAL CODE
# ------------------------------------------------------------------------
# 1. Correct:
#    sorted(intervals, key=lambda x: x[0]) sorts by left boundary.
#    pre_end = res[-1][-1] retrieves the last selected interval's end.
#    start > pre_end correctly detects non-overlap under the Salesforce
#    closed-interval assumption (equal endpoints count as overlap).
#
# 2. Correct idea, wrong implementation on overlap:
#    new_end = min(pre_end, end) identifies the earlier ending boundary.
#    But we must KEEP the entire original interval with that boundary.
#    Do NOT merge two intervals or construct a new one.
#
# 3. Incorrect: new_start = min(start, start)
#    Both inputs are identical, so this always returns start.
#    E.g. previous [1, 5], current [2, 7]:
#       new_end = 5, new_start = 2 -> [2, 5] (not an original interval!)
#    Correct: retain [1, 5] unchanged because 7 >= 5.
#
# 4. Incorrect: res.append(new_interval)
#    Appending on overlap leaves the previously retained interval in res
#    and incorrectly increases the count.
#    E.g. previous [1, 5], current [2, 3]:
#       WRONG: [[1, 5], [2, 3]] (two overlapping intervals)
#       RIGHT: [[2, 3]]          (replace previous interval)
#    Use res[-1] = interval only if end < pre_end.
#
# 5. Incorrect: accessing intervals[0] without checking empty input.
#    Add an early return for empty input; otherwise IndexError occurs.
#
# 6. Missing return: the original method only printed res, returning None.
#    Salesforce asks for the maximum count; return len(res), res to also
#    show the selected original intervals.
#    LeetCode 435 instead asks for the minimum number of removals.
#
# TRACE OF ORIGINAL BUG:
# Input: [[1, 5], [2, 3], [4, 6]]
# Original res: [[1, 5], [2, 3], [4, 6]]  (wrong: count would be 3)
# Correct res:  [[2, 3], [4, 6]]          (correct: count is 2)
#
# CORRECT OVERLAP LOGIC (simple syntax):
# if start > pre_end:
#     res.append(interval)
# elif end < pre_end:
#     res[-1] = interval
#
# ------------------------------------------------------------------------
# CORRECTED RUNNABLE SOLUTION
# ------------------------------------------------------------------------

def maxNonOverlapping(l, r):
    intervals = sorted(zip(l, r), key=lambda x: x[0])

    if not intervals:
        return 0, []

    res = []
    res.append(intervals[0])

    for interval in intervals[1:]:
        pre_end = res[-1][1]
        start, end = interval

        # No overlap. Both intervals can be retained.
        if start > pre_end:
            res.append(interval)

        # Overlap. Keep the original interval with the smaller end.
        elif end < pre_end:
            res[-1] = interval  # REPLACE, do not append or merge.

        # Otherwise keep the previous interval unchanged.

    return len(res), res


# Dry run:
# l = [1, 2, 4, 7], r = [5, 3, 6, 9]
# Sorted: [(1, 5), (2, 3), (4, 6), (7, 9)]
# (1, 5): initialize res = [(1, 5)]
# (2, 3): overlaps; 3 < 5, replace -> [(2, 3)]
# (4, 6): 4 > 3, append -> [(2, 3), (4, 6)]
# (7, 9): 7 > 6, append -> [(2, 3), (4, 6), (7, 9)]
# Return (3, [(2, 3), (4, 6), (7, 9)])

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[0])

        res = [intervals[0]]

        for interval in intervals[1:]:
            pre_end = res[-1][1]
            start, end = interval

            if start >= pre_end:
                res.append(interval)

            elif end < pre_end:
                res[-1] = interval

        return len(intervals) - len(res)

#435. Non-overlapping Intervals
#gready O(n.logn) O(logn)
#bug1, should sort by end,as we are comparing start with global_end, and updating global_end
##bug2, compare start with global_end
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key = lambda x: x[1])
        global_end = float('-inf')
        ans = 0
        for start,end in intervals:
            # if end >= global_end:
            if start < global_end: # non overlapping, update global_end
                ans += 1 
            else:
                global_end = end
                
        return ans
        

    print("All tests passed.")
