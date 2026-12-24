class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = {}
        for i in s:
            counts[i] = counts.get(i, 0) + 1

        for j in t:
            if counts.get(j, 0) == 0:
                return False
            counts[j] -= 1

        return True