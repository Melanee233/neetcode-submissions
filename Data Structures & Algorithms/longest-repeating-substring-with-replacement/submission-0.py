class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        s_set = set(s)
        lp, rp, fin_res = 0, 0, 0
        for let in s_set:
            res, rp, lp = 0, 0, 0
            while rp < len(s):
                if s[rp] == let:
                    res += 1

                while (rp-lp+1)-res > k:
                    if s[lp] == let:
                        res -= 1
                    lp += 1
                fin_res = max(rp-lp+1, fin_res)
                rp += 1

        return fin_res

        