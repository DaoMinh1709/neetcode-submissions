class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for cur in tokens:
            match cur:
                case "+":
                    st.append(st.pop() + st.pop())
                case "-":
                    st.append(- st.pop() + st.pop())
                case "*":
                    st.append(st.pop() * st.pop())
                case "/":
                    val = int(st[-2] / st[-1])
                    st.pop()
                    st.pop()
                    st.append(val)
                case _:
                    st.append(int(cur))
        return st.pop()