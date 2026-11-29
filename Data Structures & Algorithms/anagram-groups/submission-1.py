from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)
        for string in strs:
            arr = [0]*26
            for i in string:
                arr[ord(i)-97] += 1
            res[tuple(arr)].append(string)
        return list(res.values())