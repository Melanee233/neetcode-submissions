class Solution:
    def maxArea(self, heights: List[int]) -> int:
        lp, rp, max_size = 0, len(heights)-1, 0
        while lp < rp:
            dist = rp-lp
            heig = min(heights[lp],heights[rp])
            if max_size < dist*heig:
                max_size = dist*heig
            if heights[lp] < heights[rp]:
                lp += 1
            else:
                rp -= 1

        return max_size