# LeetCode 131 - Palindrome Partitioning

# 1. My original solution
class SolutionOriginal:
    def partition(self, s: str) -> list[list[str]]:
        res = []
        def is_palindrome(s1):
            left,right = 0,len(s1)-1
            while left < right:
                if s1[left] == s1[right]:
                    left += 1
                    right -= 1
                else:
                    return False
            return True

        def dfs(s,path):
            if len(s) == 0:
                res.append(path[:])
            for i in range(1,len(s)+1):
                if is_palindrome(s[:i]):
                    path.append(s[:i])
                    dfs(s[i:],path)
                    path.pop()
        dfs(s,[])
        print("res:",res)
        return res


# 2. Optimization 1: Use indices instead of substrings.
# Avoid slicing s[:i] for checking and s[i:] for recursion.
# Only slice when adding a palindrome to path.
class SolutionIndex:
    def partition(self, s: str) -> list[list[str]]:
        res = []
        n = len(s)

        def is_palindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def dfs(start, path):
            if start == n:
                res.append(path[:])
                return
            for end in range(start, n):
                if is_palindrome(start, end):
                    path.append(s[start:end+1])
                    dfs(end+1, path)
                    path.pop()

        dfs(0, [])
        return res


# Worst-case complexity comparison (space excludes output):
#                         Original       Index-based
# Palindrome check        O(n)           O(n)
# Pass remaining string   O(n)           O(1)
# Total time              O(n * 2^n)     O(n * 2^n)
# Auxiliary space         O(n^2)         O(n)
# Same overall time, fewer allocations. Remove debug print.


# 3. DP + backtracking: worst-case time optimal.
# dp[i][j]: whether s[i:j+1] is a palindrome.
# Fill i backward because dp[i][j] depends on dp[i+1][j-1].
# O(n^2) precomputation, O(1) palindrome lookup.
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        res = []
        dp = [[False] * n for _ in range(n)]

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j-i <= 1 or dp[i+1][j-1]):
                    dp[i][j] = True

        def dfs(start, path):
            if start == n:
                res.append(path[:])
                return
            for end in range(start, n):
                if dp[start][end]:
                    path.append(s[start:end+1])
                    dfs(end+1, path)
                    path.pop()

        dfs(0, [])
        return res


# DP time: O(n^2 + n * 2^n) = O(n * 2^n).
# Auxiliary space: O(n^2). Output space: O(n * 2^n).
# All identical characters: 2^(n-1) partitions.
# Copying all output lists requires Theta(n * 2^n) time.
# DP saves repeated checks, but uses more space than index DFS.
