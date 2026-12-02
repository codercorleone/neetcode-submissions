class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        master_dict = {"rows":[{} for i in range(9)],"cols":[{} for i in range(9)],"boxes":[{} for i in range(9)]}
        for i in range(len(board)):
            for j in range(len(board[i])):
                element = board[i][j]
                if element == ".":
                    continue
                if element in master_dict["rows"][i]:
                    return False
                master_dict["rows"][i][element] = True
                if element in master_dict["cols"][j]:
                    return False
                master_dict["cols"][j][element] = True
                box_idx = (i//3)*3 + (j//3)
                if element in master_dict["boxes"][box_idx]:
                    return False
                master_dict["boxes"][box_idx][element] = True


        return True
