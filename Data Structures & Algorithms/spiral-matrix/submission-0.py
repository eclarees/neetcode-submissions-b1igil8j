class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        row, col = len(matrix), len(matrix[0])
        res = [] 

        def dfs(row, col, r , c, dr, dc):
            ## Base
            if row==0 or col==0:
                return 

            for i in range(col):
                r += dr 
                c += dc 
                res.append(matrix[r][c])
            
            # rotate the rectangle, reduce row by 1
            dfs(col,row-1,r,c,dc,-dr)
        dfs(row,col,0,-1,0,1)
        return res


