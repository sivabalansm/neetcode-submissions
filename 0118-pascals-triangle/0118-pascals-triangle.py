class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = []

        for i in range(1, numRows + 1):
            row = [0] * i
            row[-1] = 1
            row[0] = 1
            for c in range(i):
                if row[c] == 0:
                    prev_row = res[-1]
                    print(prev_row)
                    row[c] = prev_row[c - 1] + prev_row[c]
            
            res.append(row)
        return res
