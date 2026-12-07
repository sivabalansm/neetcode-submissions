class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        def bt(op, cl, curr):
            nonlocal res
            if op == cl == n:
                res.append("".join(curr))
                return

            if op < n:
                curr.append("(")
                bt(op + 1, cl, curr)
                curr.pop()

            if op > cl:
                curr.append(")")
                bt(op, cl + 1, curr)
                curr.pop()
        bt(0, 0, [])
        return res
                

