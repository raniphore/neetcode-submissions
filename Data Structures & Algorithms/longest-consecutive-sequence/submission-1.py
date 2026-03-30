class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        for i in nums:
            s = set()
            while i in nums:
                s.add(i)
                i = i+1
            max_length = max(max_length, len(s))
        
                
        return max_length
        