class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        lst = []
        for token in tokens:
            if token == "+":
                a = lst.pop()
                b = lst.pop()
                c = b + a
                lst.append(c)
            elif token == "-":
                a = lst.pop()
                b = lst.pop()
                c = b - a
                lst.append(c)
            elif token == "*":
                a = lst.pop()
                b = lst.pop()
                c = b * a
                lst.append(c)
            elif token == "/":
                a = lst.pop()
                b = lst.pop()
                c = int(b / a)
                lst.append(c)  
            else:
                lst.append(int(token))
            #print(lst)
        return lst[0]      

        