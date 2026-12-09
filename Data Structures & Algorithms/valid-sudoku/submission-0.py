class Solution:


            

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # array to represent digits 1 - 9 (arr[0] represents the sub-boxes/rows/columns digit 1 is in ) 
        def findBox(r, c):
            if r < 3: 
                if c < 3:
                    return "B1"
                if c < 6:
                    return "B2"
                else: 
                    return "B3"
            if r < 6: 
                if c < 3:
                    return "B4"
                if c < 6:
                    return "B5"
                else: 
                    return "B6"
            else:
                if c < 3:
                    return "B7"
                if c < 6:
                    return "B8"
                else: 
                    return "B9"
            return None
        num_positions = [""] * 9

        for row in range(9):
            for col in range(9):
                num = board[row][col]
                if num != '.':
                    num_index = int(num) - 1
                    box_id = findBox(row, col)
                    row_id = "R" + str(row)
                    col_id = "C" + str(col)

                    if box_id in num_positions[num_index] or row_id in num_positions[num_index] or col_id in num_positions[num_index]:
                        return False
                    num_positions[num_index] += row_id + col_id + box_id
        return True