class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = []
        ana = []
        hash_ = {}
        for s in strs:
            ana.append("".join(sorted(s)))
        for index, s in enumerate(ana):
            if s not in hash_:
                hash_[s] = [strs[index]]
            else:
                hash_[s].append(strs[index])
        # print(hash_)
        return list(hash_.values())

        