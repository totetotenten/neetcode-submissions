class Solution:
    def isValid(self, s: str) -> bool:
        d = {"]":"[", "}":"{", ")":"("}
        lst = []
        for char in s:
            if char in d:
                if not lst:
                    return False
                bra = lst.pop()
                if bra != d[char]:
                    return False
            else:
                lst.append(char)
        if lst:
            return False
        else:
            return True
            
        