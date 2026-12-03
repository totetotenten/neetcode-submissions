class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res = []
        n = len(digits)
        prev = 1
        for i in range(n):
            sum_cur = digits[n-1-i] + prev
            cur, prev = sum_cur%10, sum_cur//10
            res.append(cur)
        if prev:
            res.append(prev)
        res.reverse()
        return(res)
        