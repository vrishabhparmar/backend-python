class Solution:
    def generate_parenthesis(self, n) -> list[str]:
        res = []
        current = ""
        self.backtracking(res, current, 0, 0, n)
        return res


    def backtracking(self,res,current, openCount, closeCount, maxCount):
        if len(current) == maxCount*2:
            res.append(current)
            return
        
        if openCount < maxCount:
            current += "("
            self.backtracking(res, current, openCount + 1, closeCount, maxCount)
            current = current[:-1]

        if (closeCount < openCount):
            current += ")"
            self.backtracking(res, current, openCount, closeCount + 1, maxCount)
            current = current[:-1]


soln = Solution()
res = soln.generate_parenthesis(3)
print(res)

