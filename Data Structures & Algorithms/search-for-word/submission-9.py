class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.res = False
        ROWS = len(board)
        COLS = len(board[0])

        self.start_row = 0
        self.start_col = 0
        
        def dfs(row, col, i, visited):
            if i == len(word):
                self.res = True
                return
                

            cur, up, down, right, left = "", "", "", "", ""
            if (row, col) not in visited:
                cur = board[row][col]
            if row > 0 and (row - 1, col) not in visited:
                up = board[row - 1][col]
            if row < ROWS - 1 and (row + 1, col) not in visited:
                down = board[row + 1][col]
            if col < COLS - 1 and (row, col + 1) not in visited:
                right = board[row][col + 1]
            if col > 0 and (row, col - 1) not in visited:
                left = board[row][col - 1]
            

            target = word[i]
            if cur == target:
                visited.append((row, col))
                dfs(row, col, i + 1, visited)
                visited.pop()
            if up == target:
                visited.append((row - 1, col))
                dfs(row - 1, col, i + 1, visited)
                visited.pop()
            if down == target:
                visited.append((row + 1, col))
                dfs(row + 1, col, i + 1, visited)
                visited.pop()
            if right == target:
                visited.append((row, col + 1))
                dfs(row, col + 1, i + 1, visited)
                visited.pop()
            if left == target:
                visited.append((row, col - 1))
                dfs(row, col - 1, i + 1, visited)
                visited.pop()
            
            self.start_col += 1
            if self.start_col >= COLS - 1:
                self.start_row += 1
                self.start_col = 0
            if self.start_row < ROWS:
                dfs(self.start_row, self.start_col, 0, [])
            
        dfs(self.start_row, self.start_col, 0, [])
        return self.res