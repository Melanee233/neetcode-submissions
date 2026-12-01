class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0

        for num in nums_set:
            if num-1 not in nums_set:
                lengh = 1
                while num + lengh in nums_set:
                    lengh += 1
                if longest < lengh:
                    longest = lengh

        return longest
    
        


