class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        dicti = {}
        for i in nums:
            if dicti.get(i) == None:
                dicti[i] = 1
            else: 
                return True
        return False
        