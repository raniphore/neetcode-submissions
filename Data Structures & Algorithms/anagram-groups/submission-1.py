class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_dict = {}
        for s in strs:
            ana = "".join(sorted(s))
            if ana not in ana_dict:
                ana_dict[ana] = [s]
            else:
                ana_dict[ana].append(s)
        return list(ana_dict.values())