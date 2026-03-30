class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        window = set()
        result = 0
        while r <= len(s)-1:
            while s[r] in window:
                window.remove(s[l])
                l += 1
            window.add(s[r])
            result = max(len(window), result)
            r += 1






            # if s[r] not in window:
            #     window.add(s[r])
            #     result = max(result, r-l+1)
            # else:
            #     while s[r] in window:
            #         window.remove(s[l])
            #         l += 1
            #     window.add(s[r])
            # r += 1
        return result