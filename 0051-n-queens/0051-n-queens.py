class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res = []
        cols = set()
        diag = set()
        neg_diag = set()
        curr = [['.'] * n for i in range(n)]

        def bt(r):
            if r == n:
                res.append(["".join(r) for r in curr])
                return
            
            for c in range(n):
                if c not in cols and r - c not in diag and r + c not in neg_diag:
                    cols.add(c)
                    diag.add(r - c)
                    neg_diag.add(r + c)
                    curr[r][c] = "Q"

                    bt(r + 1)

                    curr[r][c] = "."
                    cols.remove(c)
                    diag.remove(r - c)
                    neg_diag.remove(r + c)
        bt(0)
        return res
