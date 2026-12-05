class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        for i in s:
            
            if len(st) > 0 and (ord(i) - ord(st[-1]) == 1 or ord(i) - ord(st[-1]) == 2):
                st.remove(st[-1])
            else:
                st.append(i)
        
        return True if len(st) == 0 else False
