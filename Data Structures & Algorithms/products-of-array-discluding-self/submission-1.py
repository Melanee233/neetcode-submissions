class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if nums.count(0) > 1:
            return [0] * len(nums)

        total_prod = 1
        for i in nums:
            if i != 0:
                total_prod *= i
        res = []
        if nums.count(0) == 1:
            for i in nums:
                if i == 0:
                    res.append(total_prod)
                else:
                    res.append(0)
        else:
            for i in nums:
                res.append(int(total_prod / i))

        return res