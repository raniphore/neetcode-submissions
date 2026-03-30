class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        arr = []
        
        for i in range(len(nums)):
            prod_flag = False
            total_product = 1
            for j in range(len(nums)):
                if i != j:
                    total_product *= nums[j]
                print(total_product)
            arr.append(total_product)
        return arr