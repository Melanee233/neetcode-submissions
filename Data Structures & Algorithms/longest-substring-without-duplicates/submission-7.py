class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        max_sub, lp = 0, 0
        sub_set = set()

        for rp in range(len(s)):
            while s[rp] in sub_set:
                sub_set.remove(s[lp])
                lp += 1

            sub_set.add(s[rp])
            max_sub = max(max_sub, len(sub_set))
        return max_sub
