class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dicti = {}
        for i in nums:
            if dicti.get(i) == None:
                dicti[i] = 1
            else:
                dicti[i] += 1
        
        res = []
        for i in range(0, k):
            key = max(dicti, key=dicti.get)
            #print(key)
            res.append(key)
            dicti.pop(key)
        
        return res
