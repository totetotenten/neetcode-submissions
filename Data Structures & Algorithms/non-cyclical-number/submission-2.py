class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        cur = n
        while cur > 1:
            if cur in seen:
                return False
            num = cur
            digs = []
            next_num = 0
            while num > 0:
                digs.append(num%10)
                num = num // 10
            for dig in digs:
                next_num += dig**2
            seen.add(cur)
            cur = next_num
        return True

        