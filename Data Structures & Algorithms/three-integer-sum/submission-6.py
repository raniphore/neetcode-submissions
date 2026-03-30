class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        triplets = []
        for i in range(len(nums)-1):
            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i-1]:
                continue

            two_sum = 0 - nums[i]
            l = i + 1
            r = len(nums) - 1
            found = False
            # print(l, r)
            while l < r:
                current_sum = nums[l] + nums[r]
                if current_sum < two_sum:
                    l += 1
                elif current_sum > two_sum:
                    r -= 1
                else:
                    # found = True
                    # break
                    if [nums[i], nums[l], nums[r]] not in triplets:
                        triplets.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
            # if found:
            #     if [nums[i], nums[l], nums[r]] not in triplets:
            #         triplets.append([nums[i], nums[l], nums[r]])
            # print(f"triplets --> {triplets}")

        return triplets
        