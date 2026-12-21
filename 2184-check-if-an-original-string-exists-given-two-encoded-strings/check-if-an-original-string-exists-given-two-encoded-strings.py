from functools import cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            # Base case: both strings are fully consumed
            if i == n and j == m:
                return diff == 0

            # Move 1: digits in s1 -> add value to diff
            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                return False

            # Move 2: digits in s2 -> subtract value from diff
            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                return False

            # Move 3: s1 is behind (diff < 0) -> consume a letter from s1
            if diff < 0:
                return i < n and dfs(i + 1, j, diff + 1)

            # Move 4: s2 is behind (diff > 0) -> consume a letter from s2
            if diff > 0:
                return j < m and dfs(i, j + 1, diff - 1)

            # Move 5: both are level (diff == 0) -> letters must match
            if i < n and j < m and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)