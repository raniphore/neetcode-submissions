class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for n in nums:
            if n not in d:
                d[n] = 1
            else:
                d[n] += 1
        sorted_k = [k for k, v in sorted(d.items(), key=lambda item: item[1], reverse=True)]
        return sorted_k[:k]