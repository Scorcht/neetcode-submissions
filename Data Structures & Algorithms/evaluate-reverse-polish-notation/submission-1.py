class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        vals = []
        for i in tokens:
            if (i == "+"):
                vals.append(vals.pop() + vals.pop())
            elif (i == "-"):
                y = vals.pop()
                x = vals.pop()
                vals.append(x-y)
            elif(i == "*"):
                vals.append(vals.pop() * vals.pop())
            elif(i == "/"):
                y = vals.pop()
                x = vals.pop()
                vals.append(int(float(x)/y))
            else:
                vals.append(int(i))
        return vals[0]
