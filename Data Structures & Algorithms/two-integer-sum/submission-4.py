class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp = []

        for i, num in enumerate(nums):
            temp.append([num, i])

        sorted_nums = sorted(temp)

        l = 0
        r = len(sorted_nums) - 1

        while l < r:
            sum_ = sorted_nums[l][0] + sorted_nums[r][0]
            if sum_ == target:
                return [min(sorted_nums[l][1], sorted_nums[r][1]),
                max(sorted_nums[l][1], sorted_nums[r][1])]
            elif sum_ < target:
                l += 1
            else:
                r -= 1
            
        return []
        
        