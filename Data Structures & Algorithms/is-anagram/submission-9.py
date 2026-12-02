from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        c, t = Counter(s), Counter(t)
        if c == t:
            return True
        else:
            return False
    

        