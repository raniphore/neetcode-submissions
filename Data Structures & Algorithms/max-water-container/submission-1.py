class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = float('-inf')
        # for i in range(len(heights)-1):
        #     for j in range(i+1, len(heights)):
        #         rect_height = min(heights[i], heights[j])
        #         rect_length = j - i
        #         area = rect_height * rect_length
        #         if area > max_area:
        #             max_area = area
        # return max_area
        l = 0
        r = len(heights)-1

        while l < r:
            rect_length = r - l
            rect_height = min(heights[l], heights[r])
            area = rect_height * rect_length
            if area > max_area:
                max_area = area
            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
                r -= 1
        return max_area
            

