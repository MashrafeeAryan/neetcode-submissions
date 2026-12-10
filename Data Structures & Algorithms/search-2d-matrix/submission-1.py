class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """ 
        We can try to apply the binary search to this since it is alrady sorted
        M idea is we can first find a mid col mid row.
        if matrix[row][col] < target:
        I am stuck:
        I can't figujre out how to discard or move from the hald that does not ahve target.
        If we remove a col, we revmoe a bunch of posisble numebs that can be targethe
        """

        # Binary search to find mid row
        # bianry search to find target in that row

        top, bottom = 0, len(matrix)-1

        while top<= bottom:
            midRow = (top+bottom)//2

            if target > matrix[midRow][-1]:
                top = midRow+1
            elif target < matrix[midRow][0]:
                bottom = midRow-1
            else: # if target is inside this row
                left, right = 0, len(matrix[0])-1
                while left<= right:
                    mid = (left+right)//2
                    if target > matrix[midRow][mid]:
                        left = mid +1
                    elif target < matrix[midRow][mid]:
                        right = mid-1
                    else:
                        return True
                return False
        return False
            # mid gives mid row
