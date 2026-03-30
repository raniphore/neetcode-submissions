class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        boundary_index = -1

        while l <= r:
            mid = (l + r) // 2

            feasible = (nums[mid] <= nums[-1])
            if feasible:
                boundary_index = mid
                r = mid - 1
            else:
                l = mid + 1
        return nums[boundary_index]
