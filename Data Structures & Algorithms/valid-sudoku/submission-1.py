class Solution:


            

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # array to represent digits 1 - 9 (arr[0] represents the sub-boxes/rows/columns digit 1 is in ) 
        num_positions = [""] * 9
        for row in range(9):
            for col in range(9):
                num = board[row][col]
                if num != '.':
                    num_index = int(num) - 1
                    box_id = "B" + str(row // 3) + str(col // 3)
                    row_id = "R" + str(row)
                    col_id = "C" + str(col)

                    if box_id in num_positions[num_index] or row_id in num_positions[num_index] or col_id in num_positions[num_index]:
                        return False
                    num_positions[num_index] += row_id + col_id + box_id
        return True