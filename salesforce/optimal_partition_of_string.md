# [2405. Optimal Partition of String](https://leetcode.com/problems/optimal-partition-of-string/)

Split a nonempty lowercase string into the fewest contiguous pieces possible. Each character can appear at most once **within a piece**. For `"abab"`, both pieces in `["ab", "ab"]` are valid.

## What to submit • Greedy

Keep extending the current piece until the next character would repeat. That character starts the next piece.

```python
class Solution:
    def partitionString(self, s: str) -> int:
        count = 1
        seen = set()

        for char in s:
            if char in seen:
                count += 1
                seen.clear()
            seen.add(char)

        return count
```

**Watch the indentation.** Keep `seen.add(char)` outside the condition. For `"aaa"`, the second a starts a new piece. If you forget to record it after clearing the set, the third a slips into the same piece.

**Why greedy works.** Take an optimal partition. Its first piece cannot extend past the longest unique prefix. Extend that piece to the end of this prefix, trimming or removing any later pieces it covers. Every remaining piece is still unique, and the count cannot increase. Repeat on the remaining suffix.

**Time** O(n). Each character is added once and cleared at most once. **Extra space** O(1) for at most 26 letters.

## My original attempt

```python
class Solution:
    def partitionString(self, s: str) -> int:

        n = len(s)
        def is_unique(s):
            return len(s) == len(set(s))
        def dfs(s,path,start):
            if start == n:
                print("finall",len(path[:]))
                return len(path[:])
            for end in range(start,n):
                new_str = s[start:end+1]
                if new_str in path:
                    continue
                if not is_unique(new_str):
                    continue
                path.append(new_str)
                result = dfs(s,path,end+1)

        res = dfs(s,[],0)
        print("res",res)
        return res
```

## What I missed

| Original line or behavior | Fix | Why |
|---|---|---|
| `if new_str in path` | Remove the check | For `"aa"`, the only answer is `["a", "a"]`. The check rejects it. |
| Only the base case returns | Return `min_count` after the loop | A leaf can print a number while the parent falls through and returns `None`. |
| Overwriting `result` | Compare each child with the best so far | Each call needs to return the smallest total among its branches. |
| Append without undoing | Call `path.pop()` after recursion | Sibling branches share the same list. Each must start with the parent's choices. |
| `continue` on a duplicate | Use `break` | Extending `"aba"` can never remove the duplicate. This saves work. |
| `len(path[:])` and printing every leaf | Use `len(path)` and remove debug prints | Reading the length takes constant time. Copying the path takes time proportional to its length. |

## Corrected DFS for practice

`dfs(s, path, start)` returns the smallest **total** number of pieces in a complete partition that begins with the choices already in `path`. That is why the base case returns `len(path)` and the parent does not add 1.

```python
class Solution:
    def partitionString(self, s: str) -> int:
        n = len(s)

        def is_unique(piece):
            return len(piece) == len(set(piece))

        def dfs(s, path, start):
            if start == n:
                return len(path)

            min_count = float("inf")
            for end in range(start, n):
                new_str = s[start:end+1]
                if not is_unique(new_str):
                    break

                path.append(new_str)
                result = dfs(s, path, end+1)
                min_count = min(min_count, result)
                path.pop()

            return min_count

        return dfs(s, [], 0)
```

## DFS diagram • Why do I need min_count?

For `"abc"`, follow the choices downward and read the return values upward.

```mermaid
flowchart TD
    A["Empty path · returns min(2, 2, 1) = 1"] --> B["a · returns min(3, 2) = 2"]
    A --> C["ab · returns 2"]
    A --> D["abc · returns 1"]
    B --> E["a | b · returns 3"]
    B --> F["a | bc · returns 2"]
    E --> G["a | b | c · returns 3"]
    C --> H["ab | c · returns 2"]
    style D fill:#bbf7d0,color:#111
```

| First choice | Child returns | Root's min_count |
|---|---:|---:|
| Before the loop | — | ∞ |
| a | 2 | min(∞, 2) = 2 |
| ab | 2 | min(2, 2) = 2 |
| abc | 1 | min(2, 1) = 1 |

Each call owns its own `min_count`. The branch starting with a compares 3 and 2, so the root receives 2 from that branch. Returning inside the loop would stop after this first choice and miss the answer of 1.

## Time Limit Exceeded • 13 of 62 cases passed

The corrected DFS still tries every valid cut. Even with `"abcabc..."`, every piece of length 1 or 2 is valid. For 40 characters, each of 20 consecutive pairs can independently stay together or split. That alone gives at least 2²⁰ = 1,048,576 partitions.

The diagram also shows repeated work. Both `a | b` and `ab` leave the suffix `"c"`. Their path lengths differ, so caching the current total by `start` alone would be incorrect. To memoize, redefine the return value as the fewest **remaining** pieces. Then the empty suffix costs 0 and each choice costs `1 + dfs(end + 1)`.

| Approach | Time | Extra space |
|---|---|---|
| Corrected DFS | O(2ⁿ) upper bound with fixed alphabet | O(n) |
| Memoized suffix DFS with incremental set | O(26n) | O(n) |
| Greedy | O(n) | O(1) |

Both recursive approaches can reach Python's recursion limit on long inputs. Greedy avoids recursion entirely.

## General DFS interview patterns

First say what one call returns. Then choose the initial value, the base case, and how to combine child answers.

| Goal | Initial value | Successful leaf | Combine |
|---|---|---|---|
| Minimize total pieces | `best = float("inf")` | `return len(path)` | `best = min(best, result)` |
| Maximize total score | `best = float("-inf")` | `return score` | `best = max(best, result)` |
| Count solutions | `count = 0` | `return 1` | `count += result` |
| Find any solution | Default to `False` | `return True` | Return early on the first success |
| Collect all solutions | Shared `answers = []` | `answers.append(path[:])` then return | Explore every valid choice |

**When to copy the path.** Use `len(path)` to read its size. Use `path[:]` to save a snapshot before backtracking changes the list. If you return early after appending a choice, undo that choice first whenever the caller needs the list restored.
