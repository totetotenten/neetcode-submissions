from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            key = tuple(sorted(Counter(s).items()))
            d.setdefault(key, [])
            d[key].append(s)
        return list(val for val in d.values())
        