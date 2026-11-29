class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dicti = {}
        for i in range(0,len(nums)):
            diff = target-nums[i]
            if dicti.get(diff) == None:
                dicti[nums[i]] = i
            else:
                return [dicti.setdefault(diff), i]
                #{3, 0}