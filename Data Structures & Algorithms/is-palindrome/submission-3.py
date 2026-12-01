class Solution:
    def isPalindrome(self, s: str) -> bool:
        lp = 0
        rp = len(s)-1

        while lp < rp:
            if ord(s[lp]) < 48 or 57 < ord(s[lp]) < 65 or 122 < ord(s[lp]) < 97:
                lp += 1
                continue
            if ord(s[rp]) < 48 or 57 < ord(s[rp]) < 65 or 122 < ord(s[rp]) < 97:
                rp -= 1
                continue

            # print(f"{s[lp]}, {lp}")
            # print(f"{s[rp]}, {rp}")
            if s[lp].lower() != s[rp].lower():
                return False
            lp += 1
            rp -= 1
        return True