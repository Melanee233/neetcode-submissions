class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        st = []
        res = [0]*len(temperatures)

        for i,j in enumerate(temperatures):
            while st and st[-1][1] < j:
                st_ind, st_temp = st.pop()
                res[st_ind] = i-st_ind
            st.append((i,j))

        return res