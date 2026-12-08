class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for i in tokens:
            if i not in {"+", "-", "*", "/"}:
                st.append(int(i))
            else:
                res = 0
                match i:
                    case "*":
                        res = st[-1]*st[-2]
                    case "/":
                        res = int(st[-2]/st[-1])
                    case "+":
                        res = st[-1]+st[-2]
                    case "-":
                        res = st[-2]-st[-1]
                st.pop()
                st.pop()
                st.append(res)
            # print(st)
            # print(i)
        print(st[-1])
        return st[-1]
