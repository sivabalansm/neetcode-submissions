class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        R = len(board)
        C = len(board[0])

        def dfs(r, c, curr):
            if r < 0 or r >= R or c >= C or c < 0 or board[r][c] != word[curr]:
                return False

            if curr == len(word) - 1:
                return True
            
            ch = board[r][c]
            board[r][c] = "#"

            for dr, dc in dirs:
                if dfs(r + dr, c + dc, curr + 1):
                    return True
            board[r][c] = ch
            return False
        
        for r in range(R):
            for c in range(C):
                if dfs(r, c, 0):
                    return True
        return False
