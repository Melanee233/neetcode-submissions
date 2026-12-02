class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []
        nums.sort()

        for lp in range(len(nums)):
            k = lp + 1
            rp = len(nums)-1
            looking = 0-nums[lp]

            while k < rp:
                if nums[k] + nums[rp] > looking:
                    rp -= 1
                elif nums[k] + nums[rp] < looking:
                    k += 1
                else:
                    if res.count([nums[lp], nums[k], nums[rp]]) == 0:
                        res.append([nums[lp], nums[k], nums[rp]])
                    k += 1
        print(res)
        return res