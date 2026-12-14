class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        d, g = 0, len(matrix) - 1
        while d + 1 < g :
            center1 = (g + d)//2
            if matrix[center1][-1] < target :
                d = center1
            elif matrix[center1][-1] > target :
                g = center1 
            else : 
                return True 
        if d == 0 and matrix[0][-1] >= target:
            r, l, pos = 0, len(matrix[0]) - 1, 0
        elif g == len(matrix) and matrix[g][0] <= target :
            r, l, pos = 0, len(matrix[g]) - 1, g
        else : 
            r, l, pos = 0, len(matrix[g]) - 1, g
        if matrix[pos][r] == target or matrix[pos][l] == target:
            return True
        while r + 1 < l :
            center2 = (r + l)//2
            if matrix[pos][center2] < target :
                r = center2
            elif matrix[pos][center2] > target :
                l = center2 
            else : 
                return True
        return False
