class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        ans = 0
        for x in nums:
            if (x - 1) not in nums_set:
                y = x + 1
                while y in nums_set:
                    y += 1
                ans = max(ans, y-x)
        return ans

        