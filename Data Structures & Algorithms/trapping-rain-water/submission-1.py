class Solution:
    def trap(self, height: List[int]) -> int:
        # l_bord, index, res = 0, 0, 0
        # while l_bord+1 < len(height) and height[l_bord] <= height[l_bord+1]:
        #     l_bord += 1
        
        # while index < len(height):
        #     r_bord = l_bord+1
        #     curr_size = 0
        #     while r_bord < len(height) and height[r_bord] < height[l_bord]:
        #         curr_size += height[l_bord]-height[r_bord]
        #         r_bord += 1
        #     if r_bord < len(height) and height[r_bord] >= height[l_bord]:
        #         res += curr_size
            
        #     index = r_bord
        #     l_bord = r_bord
        
        # print(res)
        # return res
        l, r = 0, len(height) - 1
        lmax = rmax = res = 0
        while l < r:
            if height[l] < height[r]:
                lmax = max(lmax, height[l])
                res += lmax - height[l]
                l += 1
            else:
                rmax = max(rmax, height[r])
                res += rmax - height[r]
                r -= 1
        return res
        