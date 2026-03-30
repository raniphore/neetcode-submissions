class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        arr = []
        
        for i in range(len(nums)):
            prod_flag = False
            total_product = 1
            for j in range(len(nums)):
                if i != j:
                    prod_flag = True
                    total_product *= nums[j]
                print(total_product)
            if prod_flag:
                arr.append(total_product)
            else:
                arr.append(0)
        return arr