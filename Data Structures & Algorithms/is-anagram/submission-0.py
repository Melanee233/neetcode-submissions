class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        s_dict = {}
        t_dict = {}

        for i in s:
            if s_dict.get(int(ord(i))) == None:
                s_dict[ord(i)] = 1
            else:
                s_dict[ord(i)] += 1

        for i in t:
            if t_dict.get(int(ord(i))) == None:
                t_dict[ord(i)] = 1
            else:
                t_dict[ord(i)] += 1

        return t_dict == s_dict
        