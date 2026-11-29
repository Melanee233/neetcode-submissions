class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        res = ""
        for i in strs:
            res += str(len(i))
            res += "#"
            res += i
        return res


    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        res = []
        i = 0
        while i < len(s):
            j = i
            num = ""
            while s[j] != "#":
                num += s[j]
                j += 1
            word_len = int(num)
            res.append(s[j+1:j+1+word_len])
            i = j+1+word_len

        return res


