class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = "".join(ch.lower() for ch in s if ch.isalnum())
        n = len(t)
        l, r = 0, n-1
        while l < r:
            if t[l] != t[r]:
                return False
            l += 1
            r -= 1
        return True

        