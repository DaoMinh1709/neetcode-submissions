class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = []
        L = [-1] * len(heights)
        R = [len(heights)] * len(heights)
        for i in range(len(heights)):
            while st and heights[i] < heights[st[-1]]:
                R[st[-1]] = i
                st.pop()
            st.append(i)
        st.clear()
        for i in range(len(heights) - 1, -1, -1):
            while st and heights[i] < heights[st[-1]]:
                L[st[-1]] = i
                st.pop()
            st.append(i)
        res = 0
        for i in range(len(heights)):
            res = max(res, (R[i] - L[i] - 1) * heights[i])
        return res
