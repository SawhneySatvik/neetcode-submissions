class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, h = 0, len(matrix) - 1

        while l <= h:
            m = (l+h)//2
            if matrix[m][0] == target:
                return True
            elif matrix[m][0] < target:
                l = m + 1
            else:
                h = m - 1
        
        if h < 0 :
            return False
        
        low, high = 0, len(matrix[h]) - 1

        while low <= high:
            mid = (low + high) // 2
            if matrix[h][mid] == target:
                return True
            elif matrix[h][mid] > target:
                high = mid - 1
            else:
                low = mid + 1
        
        return False