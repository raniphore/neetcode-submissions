class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = float('-inf')
        for i in range(len(heights)-1):
            for j in range(i+1, len(heights)):
                rect_height = min(heights[i], heights[j])
                rect_length = j - i
                area = rect_height * rect_length
                if area > max_area:
                    max_area = area
        return max_area
