"""LeetCode 89 — Gray Code | Salesforce coding interview study notes.

Problem: Generate 2**n numbers starting at 0, with consecutive values
(including last-to-first) differing in exactly one bit.

Example: n=2 -> [0, 1, 3, 2] -> 00, 01, 11, 10.

SOLUTION 1: Recursive DFS
Time: O(2**n), auxiliary space: O(n) recursion; output O(2**n).

Why TWO DFS calls?
- The first dfs(n-1) generates the first half.
- Line B flips bit n-1 to connect the halves by exactly one bit.
- The second dfs(n-1) generates the second half from the new value.
Each stack frame owns its local n, but all frames share 'num' via nonlocal.

Trace for n=2 (only leaves append results):
  dfs(0) append 00 (0)         res=[0]
  dfs(1) Line B: 00 ^ 01 = 01 num=1
  dfs(0) append 01 (1)         res=[0,1]
  dfs(2) Line B: 01 ^ 10 = 11 num=3
  dfs(0) append 11 (3)         res=[0,1,3]
  dfs(1) Line B: 11 ^ 01 = 10 num=2
  dfs(0) append 10 (2)         res=[0,1,3,2]

XOR masks:
  1 << 0 = 001 (flip bit 0); 1 << 1 = 010 (flip bit 1)
  1 << 2 = 100 (flip bit 2). A 1 in the mask toggles that bit.
  Example: 3 ^ (1 << 0) = 011 ^ 001 = 010 = 2.

SOLUTION 2: Direct bitwise formula (recommended)
  Gray(i) = i ^ (i >> 1)
Time: O(2**n), auxiliary space O(1), output O(2**n).
This is asymptotically optimal: the required output has 2**n entries.
No recursion stack, visited set, or duplicate checks.

Syntax:
  1 << n = 2**n, e.g. 1 << 3 = 8
  i >> 1 shifts right one bit; for nonnegative i it equals i // 2
  ^ means bitwise XOR, returning 1 at positions where bits differ.

Bitwise trace for n=2:
  i    binary i    i >> 1    XOR result   running result
  0       00         00        00 (0)       [0]
  1       01         00        01 (1)       [0,1]
  2       10         01        11 (3)       [0,1,3]
  3       11         01        10 (2)       [0,1,3,2]

Complexities use the normal machine-word assumption for small input n.
"""


class Solution:
    """Recommended solution: O(2**n) time, O(1) auxiliary space."""

    def grayCode(self, n: int) -> list[int]:
        return [i ^ (i >> 1) for i in range(1 << n)]


class RecursiveSolution:
    """DFS: O(2**n) time, O(n) auxiliary recursion stack."""

    def grayCode(self, n: int) -> list[int]:
        res = []
        num = 0

        def dfs(n: int) -> None:
            nonlocal num
            if n == 0:
                res.append(num)
                return

            dfs(n - 1)              # A: first half
            num ^= 1 << (n - 1)     # B: flip the (n-1)th bit
            dfs(n - 1)              # C: second half

        dfs(n)
        return res

# #In Python, 0 ^ (1 << 0) gives 1, represented as 01 using two bits.
# class Solution:
#     def grayCode(self, n: int) -> list[int]:
#         res = []
#         num = 0

#         def dfs(n):
#             nonlocal num

#             if n == 0:
#                 res.append(num)
#                 return

#             dfs(n - 1)

#             shift = 1 << (n - 1)
#             num = num ^ shift

#             dfs(n - 1)

#         dfs(n)
#         return res


class Solution:
    def grayCode(self, n: int) -> list[int]:
        res = []                       # O(1)
        total = 1 << n                 # O(1)
        #1 <<n to 2^2
        print("total:",total)

        for i in range(total):         # O(2^n)
            shifted = i >> 1           # O(1)
            shifted = i >> 1

            num = i ^ shifted          # O(1)
            res.append(num)            # O(1) amortized
        return res                     # O(1)

# O(2^n ) O(1)
# >> is the right shift operator.
# It moves every bit one position to the right and discards the rightmost bit.
# For nonnegative integers, this is equivalent to integer division by 2.
# i	Binary	i >> 1	Decimal
# 0	00	00	0
# 1	01	00	0
# 2	10	01	1
# 3	11	01	1


# Iteration 1: i = 0

#     Original:    00  (0)
#     Right shift: 00  (0 >> 1 = 0)
#                  --
#     XOR result:  00  (0)

#     res = [0]


# Iteration 2: i = 1

#     Original:    01  (1)
#     Right shift: 00  (1 >> 1 = 0)
#                  --
#     XOR result:  01  (1)

#     res = [0, 1]


# Iteration 3: i = 2

#     Original:    10  (2)
#     Right shift: 01  (2 >> 1 = 1)
#                  --
#     XOR result:  11  (3)

#     res = [0, 1, 3]


# Iteration 4: i = 3

#     Original:    11  (3)
#     Right shift: 01  (3 >> 1 = 1)
#                  --
#     XOR result:  10  (2)

#     res = [0, 1, 3, 2]

